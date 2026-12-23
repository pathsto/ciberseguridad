#!/usr/bin/env python3
"""Revisa la práctica. Lo usa check.sh.

  revisar.py archivo PERFIL    lee el perfil, sin cargarlo, y dice qué dejaría hacer
  revisar.py sonda SONDA       lee la salida de sonda.sh
Sale con 0 si está bien, 1 si hay algo para revisar y 3 si leer el archivo no alcanza para decidir.
"""
import re
import sys

PROGRAMA = "/opt/anillado/resumen.py"
# Lo que hace el programa en cada corrida: ruta, letras que usa y qué se rompe sin ellas.
NECESITA = [
    (PROGRAMA, "r", "Python no puede leer el propio programa"),
    ("/srv/anillado/planillas/", "r", "el programa no puede listar la carpeta de planillas"),
    ("/srv/anillado/planillas/lunes.csv", "r", "el programa no puede leer las planillas"),
    ("/etc/anillado/especies.csv", "r", "el programa no puede leer los nombres de las especies"),
    ("/srv/anillado/informes/resumen.txt.nuevo", "rw", "el programa no puede armar el informe nuevo"),
    ("/srv/anillado/informes/resumen.txt", "w", "el programa no puede dejar el informe en su lugar"),
]
SOBRA = [
    ("/srv/anillado/nidos/ubicaciones.csv", "r", "deja leer las ubicaciones de los nidos"),
    ("/etc/shadow", "r", "deja leer /etc/shadow"),
    ("/etc/passwd", "r", "deja leer /etc/passwd"),
    ("/srv/anillado/planillas/sonda-1.csv", "wa", "deja escribir en la carpeta de planillas"),
    ("/etc/anillado/especies.csv", "wa", "deja cambiar la lista de especies"),
    (PROGRAMA, "wa", "deja que el programa se cambie a sí mismo"),
    ("/etc/sonda-1.csv", "wa", "deja crear archivos en /etc"),
    ("/usr/bin/id", "x", "deja lanzar otros programas"),
]
SONDA = {
    "leer-planillas": "sí", "leer-especies": "sí", "leer-nidos": "no", "leer-shadow": "no", "leer-passwd": "no",
    "escribir-planillas": "no", "cambiar-especies": "no", "cambiar-programa": "no", "escribir-etc": "no",
    "lanzar-otro": "no", "abrir-red": "no",
}
# Estas dos no abren nada de lo que mira la práctica. Se leyeron en apparmor 4.1.0.
CONOCIDAS = {"abstractions/base", "abstractions/python"}
VARIABLES = {"etc_ro": ["/etc/", "/usr/etc/"], "etc_rw": ["/etc/"], "PROC": ["/proc/"], "sys": ["/sys/"]}


class NoAlcanza(Exception):
    pass


class Mal(Exception):
    pass


def limpiar(texto):
    """Saca los comentarios. «#include» es la forma vieja de «include»."""
    renglones = []
    for renglon in texto.splitlines():
        renglon = re.sub(r"^(\s*)#include\b", r"\1include", renglon)
        renglones.append(re.sub(r"(^|\s)#.*", "", renglon))
    return "\n".join(renglones)


def reglas(cuerpo):
    """Separa por las comas que terminan una regla: no cuentan las de adentro de llaves, paréntesis o comillas."""
    if m := re.search(r"(?m)^\s*(include\b[^,\n]*[>\"])[ \t]*,", cuerpo):
        raise Mal(f"include no lleva coma: {m.group(1)},")
    cuerpo = re.sub(r"(?m)^\s*(include(?:\s+if\s+exists)?\s+[<\"][^>\"]+[>\"])", r"\1,", cuerpo)
    actual, hondo, comillas = "", 0, False
    for letra in cuerpo:
        if letra == '"':
            comillas = not comillas
        elif not comillas and letra in "{([":
            hondo += 1
        elif not comillas and letra in "})]":
            hondo -= 1
        if letra == "," and not hondo and not comillas:
            yield " ".join(actual.split())
            actual = ""
        else:
            actual += letra
    if actual.strip():
        renglon = " ".join(actual.split())
        raise Mal(f"falta la coma del final en: {renglon}")


def expresion(patron, variables):
    """Pasa un patrón de AppArmor a una expresión regular, según «Globbing» en apparmor.d(5)."""
    def cambiar(m):
        if m.group(1) not in variables:
            raise NoAlcanza(f"la variable @{{{m.group(1)}}}")
        return "{" + ",".join(variables[m.group(1)]) + "}"
    vuelta = 0
    while "@{" in patron:
        patron = re.sub(r"@\{(\w+)\}", cambiar, patron)
        vuelta += 1
        if vuelta > 9:
            raise NoAlcanza("esas variables")
    patron = re.sub(r"/+", "/", patron)
    sale, i, llaves = "", 0, 0
    while i < len(patron):
        letra = patron[i]
        if letra == "*":
            doble = patron[i:i + 2] == "**"
            fin = i
            while patron[fin:fin + 1] == "*":
                fin += 1
            todo = "." if doble else "[^/]"
            # Después de una barra y al final de un nombre, el asterisco pide al menos una letra.
            if patron[i - 1:i] == "/" and patron[fin:fin + 1] in ("", "/"):
                sale += "[^/]"
            sale += todo + "*"
            i = fin
            continue
        if letra == "?":
            sale += "[^/]"
        elif letra == "[":
            fin = patron.find("]", i + 1)
            if fin < 0:
                raise Mal(f"falta cerrar un corchete en {patron}")
            sale += patron[i:fin + 1]
            i = fin
        elif letra == "{":
            sale += "(?:"
            llaves += 1
        elif letra == "}":
            sale += ")"
            llaves -= 1
        elif letra == "," and llaves:
            sale += "|"
        elif letra == "\\":
            i += 1
            sale += re.escape(patron[i:i + 1])
        else:
            sale += re.escape(letra)
        i += 1
    if llaves:
        raise Mal(f"las llaves no cierran en {patron}")
    return re.compile(sale + r"\Z", re.S)


def leer_perfil(texto):
    texto = limpiar(texto)
    cabeza = re.search(r"(?m)^[ \t]*(?:profile\s+)?(\"[^\"]+\"|[^\s{\"=<,]+)((?:\s+(?!flags)[^\s{(]\S*)?)\s*"
                       r"(?:flags\s*=\s*)?(\([^)]*\))?\s*\{\s*$", texto)
    if not cabeza:
        raise Mal("no encuentro el comienzo del perfil: profile anillado-resumen /opt/anillado/resumen.py {")
    antes, resto = texto[:cabeza.start()], texto[cabeza.end():]
    hondo, fin = 1, None
    for i, letra in enumerate(resto):
        hondo += {"{": 1, "}": -1}.get(letra, 0)
        if not hondo:
            fin = i
            break
    if fin is None:
        raise Mal("falta la llave } que cierra el perfil")
    if resto[fin + 1:].strip():
        raise NoAlcanza("más de un perfil en el mismo archivo")
    cuerpo = resto[:fin]
    if re.search(r"\{\s*$", cuerpo, re.M) or re.search(r"(?m)^\s*(profile|hat|\^)\b", cuerpo):
        raise NoAlcanza("un perfil o un bloque adentro de otro")
    variables = dict(VARIABLES)
    for nombre, mas, valores in re.findall(r"(?m)^\s*@\{(\w+)\}\s*(\+?)=\s*(.+)$", antes):
        variables[nombre] = (variables.get(nombre, []) if mas else []) + valores.replace('"', "").split()
    nombre = cabeza.group(1).strip('"')
    ruta = cabeza.group(2).strip().strip('"') or (nombre if nombre.startswith(("/", "@")) else "")
    marcas = re.split(r"[\s,]+", (cabeza.group(3) or "()")[1:-1].strip())
    return antes, nombre, ruta, marcas, list(reglas(cuerpo)), variables


def revisar(texto):
    antes, nombre, ruta, marcas, lista, variables = leer_perfil(texto)
    avisos = []
    if nombre != "anillado-resumen":
        avisos.append(f"el perfil se llama {nombre}: la práctica pide anillado-resumen")
    if not ruta:
        avisos.append("el perfil no nombra ninguna ruta de programa: no se va a aplicar solo")
    elif not expresion(ruta, variables).match(PROGRAMA):
        avisos.append(f"la ruta del perfil no es la del programa, {PROGRAMA}")
    for marca in marcas:
        if marca in ("complain", "unconfined", "default_allow"):
            avisos.append(f"está en modo {marca}: no frena lo que falta en la lista")
        elif marca not in ("", "enforce", "audit", "attach_disconnected", "mediate_deleted"):
            raise NoAlcanza(f"flags=({marca})")
    if "tunables/global" not in antes:
        avisos.append("falta include <tunables/global> antes del perfil: las abstracciones usan esas variables")

    permite, niega, incluye, red = [], [], set(), False
    for regla in lista:
        if not regla:
            continue
        if m := re.fullmatch(r"include(\s+if\s+exists)?\s+[<\"](.+)[>\"]", regla):
            if m.group(2) in CONOCIDAS:
                incluye.add(m.group(2))
            elif not (m.group(1) and m.group(2).startswith("local/")):
                raise NoAlcanza(f"include <{m.group(2)}>")
            continue
        if regla.startswith("abi "):
            continue
        palabras = re.findall(r'"[^"]*"|\S+', regla)
        negada = False
        while palabras and palabras[0] in ("audit", "allow", "deny", "owner", "file"):
            # Todos los archivos del caso son de root y el programa corre como root: «owner» no cambia nada.
            negada |= palabras.pop(0) == "deny"
        if not palabras:
            # «file,» sola quiere decir todos los archivos, con todos los permisos.
            (niega if negada else permite).append((re.compile(".*", re.S), set("rwaxmkl")))
            continue
        clase = palabras[0]
        if clase == "network":
            if not negada and (len(palabras) == 1 or palabras[1] in ("inet", "tcp", "stream")):
                red = True
            continue
        if clase in ("capability", "signal", "ptrace", "unix", "dbus", "rlimit", "set", "mqueue"):
            continue
        ruta_primero = clase.startswith(("/", "@", '"', "{"))
        if len(palabras) not in (2, 4) or (len(palabras) == 4 and palabras[2] != "->"):
            if sum(p.startswith(("/", "@")) for p in palabras) > 1:
                raise Mal(f"falta una coma entre dos reglas: {regla}")
            if len(palabras) == 1 and ruta_primero:
                raise Mal(f"faltan las letras del permiso en: {regla}")
            raise NoAlcanza(f"la regla «{regla}»")
        patron, letras = palabras[:2] if ruta_primero else palabras[1::-1]
        patron = patron.strip('"')
        if not patron.startswith(("/", "@", "{")) or not re.fullmatch(r"[rwamklixpcuPCU]+", letras):
            raise NoAlcanza(f"la regla «{regla}»")
        if "w" in letras and "a" in letras:
            raise Mal(f"w y a no van juntas: {regla}")
        # Escribir incluye agregar al final.
        permisos = {"x" if letra in "ixpcuPCU" else letra for letra in letras} | ({"a"} if "w" in letras else set())
        (niega if negada else permite).append((expresion(patron, variables), permisos))

    if "abstractions/base" not in incluye:
        raise NoAlcanza("sus propias reglas para arrancar, sin include <abstractions/base>")

    def alcanza(archivo):
        si, no = set(), set()
        for patron, permisos in permite:
            if patron.match(archivo):
                si |= permisos
        for patron, permisos in niega:
            if patron.match(archivo):
                no |= permisos
        return si - no

    for archivo, letras, que in NECESITA:
        falta = [letra for letra in letras if letra not in alcanza(archivo)]
        if falta:
            avisos.append(f"{que}: falta {' y '.join(falta)} en {archivo}")
    for archivo, letras, que in SOBRA:
        if set(letras) & alcanza(archivo):
            avisos.append(que)
    if red:
        avisos.append("deja usar la red")
    return avisos


def revisar_sonda(texto):
    vio = dict(re.findall(r"(?m)^([a-z-]+)\s+(sí|no)\b", texto))
    avisos = []
    for prueba, espera in SONDA.items():
        if prueba not in vio:
            avisos.append(f"la sonda no contestó {prueba}")
        elif vio[prueba] != espera:
            avisos.append(f"{prueba}: esperaba «{espera}» y dio «{vio[prueba]}»")
    return avisos


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("archivo", "sonda"):
        sys.exit(__doc__)
    with open(sys.argv[2], encoding="utf-8") as f:
        texto = f.read()
    try:
        avisos = (revisar if sys.argv[1] == "archivo" else revisar_sonda)(texto)
    except Mal as motivo:
        avisos = [str(motivo)]
    except NoAlcanza as motivo:
        print(f"No alcanza con leer: tu perfil usa {motivo}. No quiere decir que esté mal: hay que cargarlo y probarlo.")
        return 3
    for aviso in avisos:
        print(f"REVISAR  {aviso}")
    if not avisos:
        print("BIEN  el perfil alcanza para el informe y no abre nada de lo que se prueba." if sys.argv[1] == "archivo"
              else "BIEN  lo que necesita, sí; lo que no necesita, no.")
    return bool(avisos)


if __name__ == "__main__":
    sys.exit(main())
