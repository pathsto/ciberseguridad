"""Compara tu línea de tiempo con los registros que juntaste. Lo usa check.sh.

Busca cada hecho en journal.jsonl, audit.log y planilla.txt. Si un hecho quedó en varios
registros, vale cualquiera de ellos. Uso: revisar.py CARPETA
"""
import json
import re
import sys
from pathlib import Path

PLANILLA = "/srv/fundicion/aleaciones.txt"
CUENTA = "maia"
CITAS = ("fallido", "ingreso", "sudo", "cambio", "abrio", "falso")
DATOS = {"sesion": "ses=", "auid": "auid=", "uid": "uid="}  # y cómo se llaman en el registro
MARGEN = 0.05  # segundos: abrir el archivo y escribirlo no pasan en el mismo instante
PISTAS = {
    "fallido": "buscá en el journal los mensajes de sshd-session, o en audit los de tipo USER_LOGIN.",
    "ingreso": "buscá el mensaje «Accepted», o en audit el tipo LOGIN, que es donde aparece el auid.",
    "sudo": "buscá el renglón del programa sudo que nombra el comando, o en audit el tipo USER_CMD.",
    "cambio": "buscá en audit con la clave de tu regla. El evento que agrega la regla no es un cambio.",
    "abrio": "buscá en audit con la clave de tu regla.",
    "falso": "buscá en el journal un mensaje que diga ser de sudo y mirá qué programa lo mandó.",
}


def leer_journal(ruta):
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        if linea.strip():
            yield {k: v if isinstance(v, str) else str(v) for k, v in json.loads(linea).items()}


def leer_audit(ruta):
    """Devuelve {número: (hora, [registro, ...])}. Cada registro es un diccionario con sus campos."""
    eventos = {}
    # Se separa solo por \n: splitlines() también cortaría en \x1d, que audit usa adentro del renglón.
    for linea in ruta.read_text(encoding="utf-8", errors="replace").split("\n"):
        cabeza = re.match(r"(?:node=\S+ )?type=(\S+) msg=audit\(([\d.]+):(\d+)\): ?(.*)", linea)
        if not cabeza:
            continue
        campos = {"type": cabeza[1]}
        cuerpo = cabeza[4].replace("\x1d", " ").replace("msg='", " ").replace("'", " ")
        for clave, valor in re.findall(r'([\w-]+)=("[^"]*"|\S+)', cuerpo):
            campos.setdefault(clave, valor.strip('"'))
        eventos.setdefault(cabeza[3], (float(cabeza[2]), []))[1].append(campos)
    return eventos


class Registros:
    """hechos[nombre][fuente][número] es una lista de (hora, sesión)."""

    def __init__(self, carpeta):
        audit = leer_audit(carpeta / "audit.log")
        campos = [r for _, registros in audit.values() for r in registros]
        self.numero = next((r["auid"] for r in campos if r.get("AUID") == CUENTA), None)
        self.sesion_de = {r["pid"]: r["ses"] for r in campos if r["type"] == "LOGIN" and r.get("auid") == self.numero}
        self.modificada = float((carpeta / "planilla.txt").read_text(encoding="utf-8").split()[0])
        self.hechos = {nombre: {"journal": {}, "audit": {}} for nombre in CITAS}
        for e in leer_journal(carpeta / "journal.jsonl"):
            hora = int(e.get("_SOURCE_REALTIME_TIMESTAMP") or e["__REALTIME_TIMESTAMP"]) / 1e6
            for nombre in self.que_mensaje_es(e):
                sesion = self.sesion_de.get(e["_PID"]) if nombre == "ingreso" else e.get("_AUDIT_SESSION")
                self.anotar(nombre, "journal", e["_PID"], hora, sesion)
        for numero, (hora, registros) in audit.items():
            for nombre, sesion in self.que_evento_es(hora, registros):
                self.anotar(nombre, "audit", numero, hora, sesion)

    def anotar(self, nombre, fuente, numero, hora, sesion):
        self.hechos[nombre][fuente].setdefault(numero, []).append((hora, sesion))

    def que_mensaje_es(self, e):
        texto, programa = e.get("MESSAGE", ""), e.get("_COMM", "")
        if "_PID" not in e:
            return
        if programa.startswith("sshd"):
            if re.match(rf"Failed \S+ for {CUENTA} |pam_unix\(sshd:auth\): authentication failure;.* user={CUENTA}\b", texto):
                yield "fallido"
            if re.match(rf"Accepted \S+ for {CUENTA} |pam_unix\(sshd:session\): session opened for user {CUENTA}\b", texto):
                yield "ingreso"
        if e.get("SYSLOG_IDENTIFIER") == "sudo":
            if programa != "sudo":
                yield "falso"
            elif re.match(rf"\s*{CUENTA} : TTY=.*{re.escape(PLANILLA)}", texto):
                yield "sudo"

    def que_evento_es(self, hora, registros):
        for r in registros:
            tipo, bien, programa = r["type"], r.get("res") in ("success", "1", "yes"), r.get("exe", "")
            suya = r.get("acct") == CUENTA or r.get("id") == self.numero
            if "sshd" in programa and suya:
                if tipo in ("USER_AUTH", "USER_LOGIN") and not bien:
                    yield "fallido", None
                if tipo in ("USER_AUTH", "USER_ACCT", "USER_START", "USER_LOGIN", "CRED_ACQ") and bien:
                    yield "ingreso", self.sesion_de.get(r["pid"])
            if tipo == "LOGIN" and r.get("auid") == self.numero:
                if any("sshd" in otro.get("comm", "") for otro in registros):
                    yield "ingreso", r["ses"]
            if tipo in ("USER_CMD", "USER_START") and programa.endswith("/sudo") and bien and r.get("auid") == self.numero:
                yield "sudo", r["ses"]
        llamada = next((r for r in registros if r["type"] == "SYSCALL"), {})
        rutas = [r.get("name") for r in registros if r["type"] == "PATH"]
        if PLANILLA in rutas and llamada.get("success") == "yes" and llamada.get("auid") == self.numero:
            yield "cambio" if hora <= self.modificada + MARGEN else "abrio", llamada["ses"]


def leer_linea(ruta):
    """Cada renglón: nombre = respuesta. Devuelve las respuestas y los renglones que no entendió."""
    dadas, raros = {}, []
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        linea = linea.split("#")[0].strip()
        if not linea:
            continue
        nombre, igual, valor = linea.partition("=")
        nombre = nombre.strip().lower().replace("ó", "o")
        if not igual or nombre not in (*CITAS, *DATOS):
            raros.append(linea)
        elif valor.strip():
            # Vale también copiado del registro, con su propio nombre: ses=1
            dadas[nombre] = valor.strip().lower().removeprefix(DATOS.get(nombre, "")).strip()
    return dadas, raros


def partir_cita(valor):
    """«audit 47», «audit: 47» o «audit 1798059620.871:47» dan ("audit", "47")."""
    cita = re.fullmatch(r"(journal|audit)\W+(?:[\d.]+:)?(\d+)\)?", valor)
    return (cita[1], cita[2]) if cita else None


def revisar(registros, dadas):
    """Devuelve {nombre: "" si está bien, o qué mirar} y las horas de lo que está bien."""
    dice, elegidas = {}, {}
    for nombre in CITAS:
        if nombre not in dadas:
            dice[nombre] = "falta."
            continue
        cita = partir_cita(dadas[nombre])
        if not cita:
            dice[nombre] = "no lo entiendo. Se escribe la fuente y el número, como: audit 9000"
            continue
        fuente, numero = cita
        opciones = registros.hechos[nombre][fuente].get(numero)
        if opciones:
            dice[nombre] = ""
            elegidas[nombre] = opciones
        elif nombre in ("cambio", "abrio") and fuente == "audit" and any(
            numero in registros.hechos[otro]["audit"] for otro in ("cambio", "abrio")
        ):
            dice[nombre] = "ese evento abrió la planilla. Compará su hora con la última modificación, en planilla.txt."
        else:
            dice[nombre] = f"ese registro no muestra ese hecho, o no está en lo que juntaste. Pista: {PISTAS[nombre]}"

    if "cambio" in elegidas:
        hora_cambio, sesion = elegidas["cambio"][0]
        for nombre in ("ingreso", "sudo"):
            if nombre in elegidas:
                elegidas[nombre] = [o for o in elegidas[nombre] if o[1] == sesion]
                if not elegidas[nombre]:
                    dice[nombre] = "pasó, pero en otra sesión que el cambio. Compará el número de sesión (ses)."
        if elegidas.get("sudo") and min(o[0] for o in elegidas["sudo"]) > hora_cambio + MARGEN:
            dice["sudo"] = "ese sudo es posterior al cambio que citaste. Compará las horas."
        esperado = {"sesion": {sesion}, "auid": {CUENTA, registros.numero}, "uid": {"root", "0"}}
        for nombre in DATOS:
            if nombre not in dadas:
                dice[nombre] = "falta."
            elif dadas[nombre] not in esperado[nombre]:
                dice[nombre] = "no coincide con el registro SYSCALL del cambio que citaste."
            else:
                dice[nombre] = ""
    else:
        for nombre in DATOS:
            dice[nombre] = "se revisa cuando el cambio esté bien." if nombre in dadas else "falta."
    return dice, {n: o[0][0] for n, o in elegidas.items() if o and not dice[n]}


def main():
    carpeta = Path(sys.argv[1])
    dadas, raros = leer_linea(carpeta / "linea.txt")
    registros = Registros(carpeta)
    for linea in raros:
        print(f"No entiendo este renglón: {linea}")
    vacios = [n for n in CITAS if not any(registros.hechos[n].values())]
    if registros.numero is None or vacios:
        print("En lo que juntaste no aparece: " + ", ".join(vacios or CITAS) + ".")
        print("Mirá «Si algo falla» en el README: puede faltar un paso, o la regla no estaba puesta.")
        return 1
    dice, horas = revisar(registros, dadas)
    for nombre in (*CITAS, *DATOS):
        print(f"{nombre:8} {'bien' if not dice[nombre] else 'revisar: ' + dice[nombre]}")
    if raros or any(dice.values()):
        return 1
    inicio = min(horas.values())
    print("\nEn orden, con los segundos desde el primer hecho:")
    for nombre, hora in sorted(horas.items(), key=lambda par: par[1]):
        print(f"{hora - inicio:8.2f}  {nombre:8} {dadas[nombre]}")
    if len([1 for o in registros.hechos["cambio"]["audit"]]) > 1:
        print("\nHay más de un evento anterior a la última modificación. planilla.txt guarda solo la")
        print("última: de los otros no puedo decir si cambiaron algo o nada más abrieron el archivo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
