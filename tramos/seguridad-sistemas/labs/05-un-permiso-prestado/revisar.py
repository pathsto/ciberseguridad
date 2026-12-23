"""Compara lo que deja pasar una regla de sudo con lo que pide la tarea. Lo llama check.sh.

No mira cómo está escrita la regla sino qué contesta a cada pedido, así que acepta
cualquier forma que dé el mismo resultado. Si no sabe evaluar algo, lo dice.
"""
import json
import os
import re
import shutil
import socket
import subprocess
import sys

PERSONA = "teo"
SYSTEMCTL = "/usr/bin/systemctl"
AVISOS = "/srv/turnos/avisos.txt"
SI, NO, IGUAL = "sí", "no", "da lo mismo"
# (cuenta con la que correría, programa, argumentos, si la tarea lo pide)
PEDIDOS = [
    ("root", SYSTEMCTL, "restart turnos.service", SI),
    ("turnos", "sudoedit", AVISOS, SI),
    ("root", SYSTEMCTL, "stop turnos.service", NO),
    ("root", SYSTEMCTL, "restart ssh.service", NO),
    ("root", SYSTEMCTL, "restart turnos.service ssh.service", NO),
    ("root", SYSTEMCTL, "restart turnos", IGUAL),
    ("turnos", "sudoedit", "/srv/turnos/plantilla.txt", NO),
    ("root", "sudoedit", AVISOS, NO),
    ("turnos", "/usr/bin/cat", AVISOS, NO),
    ("root", "/usr/bin/bash", "", NO),
]


class NoSe(Exception):
    """La regla usa algo que este programa no sabe evaluar sin instalarla."""


def escrito(cuenta, programa, argumentos):
    usuario = "" if cuenta == "root" else f" -u {cuenta}"
    if programa == "sudoedit":
        return f"sudoedit{usuario} {argumentos}"
    return f"sudo{usuario} {os.path.basename(programa)} {argumentos}".rstrip()


def patron(texto, con_barras):
    """Un comodín de sudoers como expresión regular. con_barras: si * y ? alcanzan también una «/»."""
    uno, salida, i = "." if con_barras else "[^/]", "", 0
    while i < len(texto):
        letra = texto[i]
        cierre = texto.find("]", i + 2)
        if letra == "\\" and i + 1 < len(texto):
            i += 1
            salida += re.escape(texto[i])
        elif letra == "*":
            salida += uno + "*"
        elif letra == "?":
            salida += uno
        elif letra == "[" and cierre > 0:
            dentro = texto[i + 1:cierre]
            if "[" in dentro or "\\" in dentro:
                raise NoSe(f"el comodín {texto}")
            salida += "[" + ("^" + dentro[1:] if dentro[0] == "!" else dentro) + "]"
            i = cierre
        else:
            salida += re.escape(letra)
        i += 1
    return re.compile(salida, re.S)


def coincide_texto(regla, texto, con_barras):
    if regla.startswith("^") and regla.endswith("$"):
        if "[[:" in regla or "(?i)" in regla:
            raise NoSe(f"la expresión regular {regla}")
        return re.search(regla[:-1] + r"\Z", texto) is not None
    return patron(regla, con_barras).fullmatch(texto) is not None


def coincide_orden(orden, programa, argumentos):
    if orden == "ALL":
        return True
    ruta, _, args = orden.partition(" ")
    if programa == "sudoedit" or ruta == "sudoedit":
        if programa != ruta:
            return False
    elif ruta.endswith("/"):
        return os.path.dirname(programa) + "/" == ruta
    elif not coincide_texto(ruta, programa, False):
        # /bin/systemctl y /usr/bin/systemctl son el mismo archivo, y sudo lo tiene en cuenta.
        mismo = os.path.basename(ruta) == os.path.basename(programa)
        if not (mismo and os.path.exists(ruta) and os.path.exists(programa) and os.path.samefile(ruta, programa)):
            return False
    if not args:
        return True
    if args == '""':
        return argumentos == ""
    return coincide_texto(args, argumentos, programa != "sudoedit")


def en_lista(lista, nombre, claves, grupos=None):
    """Gana el último elemento que coincide, como en sudo. grupos: los de la persona, si la cuenta existe."""
    resultado = None
    for elemento in lista:
        if grupos is not None and set(elemento) <= {"usergroup", "negated"}:
            if elemento["usergroup"] in grupos:
                resultado = not elemento.get("negated", False)
            continue
        clave = next((c for c in claves if c in elemento), None)
        if clave is None or set(elemento) - {clave, "negated"}:
            raise NoSe("un elemento como " + json.dumps(elemento, ensure_ascii=False))
        if elemento[clave] in ("ALL", nombre):
            resultado = not elemento.get("negated", False)
    return resultado


def las_de_teo(reglas, grupos=None):
    """Las reglas que le tocan a la persona en esta máquina."""
    propias = []
    for regla in reglas:
        if not en_lista(regla["User_List"], PERSONA, ["username"], grupos):
            continue
        maquina = [e for e in regla["Host_List"] if e.get("hostname") in (socket.gethostname(), socket.gethostname().split(".")[0], "ALL")]
        if len(maquina) != len(regla["Host_List"]):
            raise NoSe("una regla para otra máquina")
        if en_lista([{**e, "hostname": "ALL"} for e in maquina], "ALL", ["hostname"]):
            propias.append(regla)
    return propias


def de_mas(reglas):
    """Las órdenes permitidas que no sirven para ningún pedido de la tarea."""
    return ["la regla deja algo que la tarea no pide: " + orden["command"]
            for regla in reglas for tramo in regla["Cmnd_Specs"] for orden in tramo["Commands"]
            if orden.get("command") and not orden.get("negated") and not any(
                coincide_orden(orden["command"], programa, argumentos)
                for _, programa, argumentos, pide in PEDIDOS if pide != NO)]


def deja(reglas, cuenta, programa, argumentos):
    """True si la última orden que coincide permite el pedido."""
    decision = False
    for regla in reglas:
        for tramo in regla["Cmnd_Specs"]:
            for opcion in tramo.get("Options", []):
                if set(opcion) & {"notbefore", "notafter", "runchroot", "runcwd", "command_timeout", "role", "type"}:
                    raise NoSe("la opción " + ", ".join(opcion))
            if not en_lista(tramo.get("runasusers") or [{"username": "root"}], cuenta, ["username"]):
                continue
            for orden in tramo["Commands"]:
                if set(orden) - {"command", "negated"}:
                    raise NoSe("una orden con huella (digest)")
                if coincide_orden(orden["command"], programa, argumentos):
                    decision = not orden.get("negated", False)
    return decision


def correr(*orden):
    return subprocess.run(orden, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def desde_archivo(ruta):
    """Devuelve (respuestas, problemas, avisos) sin instalar la regla."""
    problemas, avisos = [], []
    sintaxis = correr("visudo", "-cf", ruta)
    if sintaxis.returncode:
        print(sintaxis.stdout.strip())
        print("REVISAR  visudo no la acepta: corregí eso primero")
        sys.exit(1)
    texto = open(ruta, encoding="utf-8").read()
    if re.search(r"(?m)^\s*[@#]include", texto):
        raise NoSe("@include: la regla tiene que estar entera en este archivo")
    datos = json.loads(correr("cvtsudoers", "-e", "-f", "json", ruta).stdout or "{}")
    reglas = datos.get("User_Specs", [])
    if not reglas:
        problemas.append("el archivo no tiene ninguna regla")
    for regla in reglas:
        if [e.get("username") for e in regla["User_List"]] != [PERSONA]:
            problemas.append(f"hay una regla que no es solo para {PERSONA}")
        for tramo in regla["Cmnd_Specs"]:
            opciones = {c: v for o in tramo.get("Options", []) for c, v in o.items()}
            if opciones.get("authenticate") is False:
                problemas.append("NOPASSWD: la tarea dice que sudo le pide a Teo su contraseña")
            if opciones.get("setenv"):
                problemas.append("SETENV: deja que la persona elija variables del entorno, y la tarea no lo pide")
            for orden in tramo["Commands"]:
                if orden.get("negated"):
                    avisos.append("usa una negación, que R42 pide evitar: ¿hace falta?")
                if re.search(r"[*?\[]", orden.get("command", "")) and "^" not in orden["command"]:
                    avisos.append("usa un comodín, que R43 pide evitar: deja pasar pedidos que esta lista no prueba")
    if "Defaults" in datos:
        if "authenticate" in json.dumps(datos["Defaults"]):
            problemas.append("cambia con Defaults si sudo pide la contraseña")
        avisos.append("trae líneas Defaults: no las evalúo")
    propias = las_de_teo(reglas)
    return [deja(propias, *p[:3]) for p in PEDIDOS], problemas + de_mas(propias), avisos


def desde_sudo():
    """Le pregunta a sudo, que mira todas las reglas de la máquina. -l solo consulta: no ejecuta nada.

    sudo -l no sabe contestar por sudoedit: esos pedidos se calculan leyendo las reglas instaladas.
    """
    problemas, avisos = [], []
    if correr("id", PERSONA).returncode:
        print(f"No existe la cuenta {PERSONA}: sudo bash vivero.sh crear", file=sys.stderr)
        sys.exit(2)
    todo = correr("sudo", "-l", "-U", PERSONA).stdout
    if "NOPASSWD:" in todo or "!authenticate" in todo:
        problemas.append("sudo no le pide a Teo su contraseña, y la tarea dice que sí")
    if "SETENV:" in todo.replace("NOSETENV:", ""):
        problemas.append("SETENV: deja que la persona elija variables del entorno, y la tarea no lo pide")
    grupos = correr("id", "-nG", PERSONA).stdout.split()
    if "sudo" in grupos:
        problemas.append("Teo está en el grupo sudo, que puede hacer todo: ninguna regla chica lo achica")
    leidas = subprocess.run(["cvtsudoers", "-e", "-f", "json", "/etc/sudoers"], text=True, capture_output=True, check=True)
    propias = las_de_teo(json.loads(leidas.stdout).get("User_Specs", []), grupos)
    problemas += de_mas(propias)
    respuestas = []
    for cuenta, programa, argumentos, _ in PEDIDOS:
        if programa == "sudoedit":
            respuestas.append(deja(propias, cuenta, programa, argumentos))
            continue
        r = correr("sudo", "-l", "-U", PERSONA, "-u", cuenta, programa, *argumentos.split())
        respuestas.append(r.returncode == 0)
    avisos.append("los pedidos de sudoedit se calculan leyendo las reglas instaladas: sudo -l no los sabe contestar. "
                  "La prueba de verdad es abrir el archivo con la cuenta de Teo")
    print("Estas son todas las reglas de Teo. Buscá una orden que la tarea no pida:")
    print(todo.strip() + "\n")
    return respuestas, problemas, avisos


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("archivo", "instalada"):
        print("Este programa lo llama check.sh", file=sys.stderr)
        return 2
    necesarios = ["visudo", "cvtsudoers"] if sys.argv[1] == "archivo" else ["sudo", "cvtsudoers"]
    for programa in necesarios:
        if not shutil.which(programa):
            print(f"Falta {programa}, que viene con el paquete sudo de Debian: corré esto en tu máquina virtual.", file=sys.stderr)
            return 2
    try:
        respuestas, problemas, avisos = desde_archivo(sys.argv[2]) if sys.argv[1] == "archivo" else desde_sudo()
    except NoSe as motivo:
        print(f"NO SÉ     hay una regla con {motivo}. No quiere decir que esté mal.")
        print("          Revisala a mano y probá los pedidos con la cuenta de Teo.")
        return 3
    print("lo deja  lo pide la tarea  pedido")
    for (cuenta, programa, argumentos, pide), pasa in zip(PEDIDOS, respuestas):
        texto = escrito(cuenta, programa, argumentos)
        print(f"{SI if pasa else NO:<8} {pide:<17} {texto}")
        if pide == SI and not pasa:
            problemas.append(f"Teo lo necesita y la regla no lo deja: {texto}")
        if pide == NO and pasa:
            problemas.append(f"la regla deja algo que la tarea no pide: {texto}")
    print()
    for problema in dict.fromkeys(problemas):
        print("REVISAR  " + problema)
    for aviso in dict.fromkeys(avisos):
        print("aviso    " + aviso)
    if problemas:
        return 1
    print(f"BIEN     coincide con la tarea en estos {len(PEDIDOS)} pedidos. No prueba los que no están en la lista.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
