"""Lee un archivo de servicio de PAM, sigue sus reglas y dice en qué casos no cumple el pedido.

Solo lee el archivo: no corre ningún módulo, no prueba contraseñas y no cambia nada.
Uso: python3 check.py [archivo]     (sin archivo lee /etc/pam.d/practica-pam)
Sale con 0 si todo coincide, con 1 si hay casos para revisar y con 2 si no puede evaluar el archivo.
"""
import re
import sys

PALABRAS = {
    "required": {"success": "ok", "new_authtok_reqd": "ok", "ignore": "ignore", "default": "bad"},
    "requisite": {"success": "ok", "new_authtok_reqd": "ok", "ignore": "ignore", "default": "die"},
    "sufficient": {"success": "done", "new_authtok_reqd": "done", "default": "ignore"},
    "optional": {"success": "ok", "new_authtok_reqd": "ok", "default": "ignore"},
}
ACCIONES = {"ok", "done", "bad", "die", "ignore"}
MODULOS = {"pam_unix.so", "pam_faillock.so", "pam_deny.so", "pam_permit.so"}
SIN_EFECTO = {
    "pam_unix.so": {"nodelay", "debug", "audit", "quiet", "try_first_pass"},
    "pam_faillock.so": {"nodelay", "silent", "audit", "no_log_info", "even_deny_root"},
    "pam_deny.so": set(),
    "pam_permit.so": set(),
}
MINUTO = 60


class NoSe(Exception):
    """El archivo tiene algo que este programa no sabe evaluar."""


class Regla:
    def __init__(self, numero, tipo, acciones, modulo, opciones):
        self.numero, self.tipo, self.acciones = numero, tipo, acciones
        self.modulo, self.opciones = modulo, opciones


def leer_control(texto, numero):
    if not texto.startswith("["):
        if texto.lower() not in PALABRAS:
            raise NoSe(f"línea {numero}: no sé evaluar el control «{texto}»")
        return PALABRAS[texto.lower()]
    acciones = {}
    for par in texto[1:-1].split():
        valor, igual, accion = par.partition("=")
        if not igual or not (accion in ACCIONES or re.fullmatch(r"[1-9][0-9]*", accion)):
            raise NoSe(f"línea {numero}: no sé evaluar «{par}»")
        acciones[valor] = accion
    return acciones


def leer_opciones(modulo, tipo, palabras, numero):
    opciones = {"deny": 3, "unlock_time": 600, "fail_interval": 900, "dir": "/run/faillock"}
    papeles = []
    for palabra in palabras:
        nombre, igual, valor = palabra.partition("=")
        if palabra in SIN_EFECTO[modulo]:
            continue
        if modulo == "pam_faillock.so" and palabra in ("preauth", "authfail", "authsucc"):
            papeles.append(palabra)
        elif modulo == "pam_faillock.so" and nombre in ("deny", "unlock_time", "fail_interval"):
            if nombre == "unlock_time" and valor == "never":
                valor = "0"
            if not re.fullmatch(r"[0-9]{1,5}", valor):
                raise NoSe(f"línea {numero}: «{palabra}» no lleva un número que sepa leer")
            opciones[nombre] = int(valor)
        elif modulo == "pam_faillock.so" and nombre == "dir" and valor.startswith("/"):
            opciones["dir"] = re.sub("^/var/run/", "/run/", valor.rstrip("/"))
        else:
            raise NoSe(f"línea {numero}: no sé evaluar la opción «{palabra}» de {modulo}")
    if modulo == "pam_faillock.so" and tipo == "auth":
        if len(papeles) != 1:
            raise NoSe(f"línea {numero}: a pam_faillock.so le hace falta preauth, authfail o authsucc, uno solo")
        opciones["papel"] = papeles[0]
    return opciones


def leer(texto):
    """Devuelve las reglas auth y account, en orden y con su número de línea."""
    reglas = {"auth": [], "account": []}
    pendiente, comienzo = "", 0
    for numero, renglon in enumerate(texto.splitlines(), 1):
        comienzo = comienzo if pendiente else numero
        renglon = pendiente + renglon.split("#", 1)[0]
        if renglon.endswith("\\"):
            pendiente = renglon[:-1] + " "
            continue
        pendiente = ""
        if not renglon.strip():
            continue
        partes = re.fullmatch(r"\s*(\S+)\s+(\[[^\]]*\]|\S+)(?:\s+(\S+)(.*))?", renglon)
        if renglon.lstrip().startswith("@include") or (partes and partes[2].lower() in ("include", "substack")):
            raise NoSe(f"línea {comienzo}: trae reglas de otro archivo, y acá solo miro este")
        if not partes or not partes[3]:
            raise NoSe(f"línea {comienzo}: le falta algo. Van tipo, control y módulo, en ese orden")
        tipo = partes[1].lower().lstrip("-")
        if tipo in ("password", "session"):
            continue
        if tipo not in reglas:
            raise NoSe(f"línea {comienzo}: no conozco el tipo «{partes[1]}»")
        modulo = partes[3].rsplit("/", 1)[-1]
        if modulo not in MODULOS:
            raise NoSe(f"línea {comienzo}: no sé evaluar el módulo «{partes[3]}»")
        reglas[tipo].append(Regla(comienzo, tipo, leer_control(partes[2], comienzo), modulo,
                                  leer_opciones(modulo, tipo, partes[4].split(), comienzo)))
    return reglas


class Equipo:
    """Lo que el equipo recuerda entre un intento y otro: los fallos anotados."""

    def __init__(self, reglas, vencida=False):
        self.reglas, self.vencida = reglas, vencida
        self.fallos = {}

    def mirar_fallos(self, opciones, ahora):
        """Como check_tally de pam_faillock: devuelve (está bloqueada, se acaba de liberar)."""
        momentos = self.fallos.get(opciones["dir"], [])
        ultimo = max(momentos, default=0)
        cuantos = sum(ultimo - momento < opciones["fail_interval"] for momento in momentos)
        if not opciones["deny"] or cuantos < opciones["deny"]:
            return False, False
        libre = opciones["unlock_time"] and ultimo + opciones["unlock_time"] < ahora
        return not libre, bool(libre)

    def correr(self, regla, bien, ahora):
        """Lo que devuelve el módulo de esa regla."""
        opciones, auth = regla.opciones, regla.tipo == "auth"
        if regla.modulo == "pam_permit.so":
            return "success"
        if regla.modulo == "pam_deny.so":
            return "auth_err"
        if regla.modulo == "pam_unix.so":
            if auth:
                return "success" if bien else "auth_err"
            return "acct_expired" if self.vencida else "success"
        if not auth:
            self.fallos[opciones["dir"]] = []
            return "success"
        bloqueada, liberada = self.mirar_fallos(opciones, ahora)
        if bloqueada:
            return "auth_err"
        if opciones["papel"] == "authsucc":
            self.fallos[opciones["dir"]] = []
        if opciones["papel"] != "authfail":
            return "success"
        anteriores = [] if liberada else self.fallos.get(opciones["dir"], [])
        self.fallos[opciones["dir"]] = [m for m in anteriores if ahora - m < opciones["fail_interval"]] + [ahora]
        return "ignore"

    def seguir(self, tipo, bien, ahora):
        """Recorre las reglas de un tipo como lo hace la biblioteca de PAM."""
        impresion, estado = None, "perm_denied"
        reglas, lugar = self.reglas[tipo], 0
        while lugar < len(reglas):
            regla = reglas[lugar]
            lugar += 1
            dio = self.correr(regla, bien, ahora)
            accion = regla.acciones.get(dio, regla.acciones.get("default", "bad"))
            if accion in ("ok", "done"):
                if impresion is None or (impresion == "bien" and estado == "success"):
                    impresion, estado = "bien", dio
                if impresion == "bien" and accion == "done":
                    break
            elif accion in ("bad", "die"):
                if impresion != "mal":
                    impresion, estado = "mal", "perm_denied" if dio == "ignore" else dio
                if accion == "die":
                    break
            elif accion != "ignore":
                if lugar + int(accion) > len(reglas):
                    impresion, estado = "mal", "perm_denied"
                lugar += int(accion)
        return impresion == "bien" and estado == "success"

    def intento(self, bien, ahora=0):
        """Como «pamtester servicio cuenta authenticate acct_mgmt»."""
        return self.seguir("auth", bien, ahora) and self.seguir("account", bien, ahora)


# Nombre, si la cuenta está vencida, los intentos (minuto, si la contraseña es correcta) y si el último entra.
CASOS = [
    ("la contraseña correcta", False, [(0, True)], True),
    ("una contraseña incorrecta", False, [(0, False)], False),
    ("la correcta, con la cuenta vencida", True, [(0, True)], False),
    ("dos fallos y la correcta", False, [(0, False), (1, False), (2, True)], True),
    ("tres fallos y la correcta al minuto", False, [(0, False), (1, False), (2, False), (3, True)], False),
    ("dos fallos, un ingreso, dos fallos y la correcta", False,
     [(0, False), (1, False), (2, True), (3, False), (4, False), (5, True)], True),
    ("tres fallos y la correcta a los 9 minutos", False, [(0, False), (1, False), (2, False), (11, True)], False),
    ("tres fallos y la correcta a los 11 minutos", False, [(0, False), (1, False), (2, False), (13, True)], True),
    ("tres fallos repartidos en 12 minutos y la correcta", False,
     [(0, False), (6, False), (12, False), (13, True)], False),
    ("dos fallos, otro a los 20 minutos y la correcta", False,
     [(0, False), (1, False), (20, False), (21, True)], True),
]


def ultimo_entra(reglas, vencida, intentos):
    equipo = Equipo(reglas, vencida)
    entra = False
    for minuto, bien in intentos:
        entra = equipo.intento(bien, 1000000 + minuto * MINUTO)
    return entra


def para_revisar(texto):
    """Los nombres de los casos en que el archivo no hace lo pedido."""
    reglas = leer(texto)
    for tipo in reglas:
        if not reglas[tipo]:
            raise NoSe(f"no hay ninguna regla {tipo}. PAM usaría las de /etc/pam.d/other, y acá solo miro este archivo")
    return [nombre for nombre, vencida, intentos, esperado in CASOS
            if ultimo_entra(reglas, vencida, intentos) != esperado]


def main():
    archivo = sys.argv[1] if len(sys.argv) > 1 else "/etc/pam.d/practica-pam"
    try:
        with open(archivo, encoding="utf-8") as abierto:
            mal = para_revisar(abierto.read())
    except (OSError, UnicodeDecodeError) as error:
        print(f"No pude leer {archivo}: {error}")
        return 2
    except NoSe as motivo:
        print(f"No puedo evaluar {archivo}: {motivo}.")
        return 2
    print(f"Leí {archivo}. No corrí ningún módulo: seguí las reglas en papel.")
    for nombre, _, _, esperado in CASOS:
        if nombre in mal:
            print(f"REVISAR  {nombre}: tenía que {'entrar' if esperado else 'quedar afuera'}")
        else:
            print(f"bien     {nombre}: {'entra' if esperado else 'queda afuera'}")
    print(f"\n{len(mal)} para revisar." if mal else "\nTodo coincide.")
    return 1 if mal else 0


if __name__ == "__main__":
    sys.exit(main())
