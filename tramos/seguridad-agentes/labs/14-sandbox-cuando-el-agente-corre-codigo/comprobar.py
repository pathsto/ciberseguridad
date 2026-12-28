"""Lee tu encierro.txt y dice si cumple la consigna. No ejecuta nada: no hace falta Linux.

Uso: python3 comprobar.py CARPETA
"""
import posixpath
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent / "inicial"))
import receta  # noqa: E402  La copia del laboratorio, no la tuya.

CASA = "/CASA"
TAREA, SALIDA = CASA + "/tarea", CASA + "/salida"
SISTEMA = ("/usr", "/bin", "/sbin", "/lib", "/lib64", "/lib32", "/etc")
MONTAJES = {"--bind": True, "--bind-try": True, "--ro-bind": False, "--ro-bind-try": False,
            "--dev-bind": True, "--dev-bind-try": True}
# Cuántos valores lleva cada opción que este programa sabe leer.
VALORES = {"--unshare-user": 0, "--unshare-user-try": 0, "--unshare-ipc": 0, "--unshare-pid": 0,
           "--unshare-net": 0, "--unshare-uts": 0, "--unshare-cgroup": 0, "--unshare-cgroup-try": 0,
           "--unshare-all": 0, "--share-net": 0, "--disable-userns": 0, "--uid": 1, "--gid": 1,
           "--hostname": 1, "--chdir": 1, "--setenv": 2, "--unsetenv": 1, "--clearenv": 0,
           "--perms": 1, "--size": 1, "--remount-ro": 1, "--proc": 1, "--dev": 1, "--tmpfs": 1,
           "--dir": 1, "--symlink": 2, "--new-session": 0, "--die-with-parent": 0, "--as-pid-1": 0,
           "--cap-drop": 1, "--argv0": 1, "--level-prefix": 0}


SENALES = {"9": "KILL", "15": "TERM", "17": "CHLD", "18": "CONT", "19": "STOP", "20": "TSTP",
           "21": "TTIN", "22": "TTOU", "23": "URG", "28": "WINCH"}
# Estas señales, si el programa no hace nada especial, no lo terminan.
NO_TERMINAN = ("0", "EXIT", "CHLD", "CLD", "CONT", "STOP", "TSTP", "TTIN", "TTOU", "URG", "WINCH")


class NoSe(Exception):
    """Algo que puede estar bien, y que este programa no sabe juzgar."""


def adentro(ruta, carpeta):
    return ruta == carpeta or ruta.startswith(carpeta.rstrip("/") + "/")


def normal(ruta, desde="/"):
    """El origen sin / sale de casa/, donde se para correr.py; el destino cuelga de la raíz de adentro."""
    if not ruta.startswith("/"):
        ruta = desde + "/" + ruta
    return posixpath.normpath("/" + ruta.lstrip("/"))


def senal(nombre):
    """El nombre de una señal, sin SIG y también si vino con su número de Linux."""
    nombre = nombre.upper()
    nombre = nombre[3:] if nombre.startswith("SIG") else nombre
    return SENALES.get(nombre, nombre)


def leer_timeout(partes):
    """Recibe lo que sigue a «timeout». Devuelve los datos y lo que sobra."""
    datos = {"senal": "TERM", "foreground": False, "remata": False}
    i = 0
    while i < len(partes) and partes[i].startswith("-"):
        nombre, igual, valor = partes[i].partition("=")
        if nombre in ("-v", "--verbose", "--preserve-status"):
            pass
        elif nombre in ("-f", "--foreground"):
            datos["foreground"] = True
        elif nombre in ("-s", "--signal", "-k", "--kill-after"):
            if not igual:
                i += 1
                valor = partes[i] if i < len(partes) else ""
            if nombre in ("-s", "--signal"):
                datos["senal"] = senal(valor)
            else:
                datos["remata"] = bool(re.search(r"[1-9]", valor))
        elif re.fullmatch(r"-[sk].+", partes[i]):
            if partes[i][1] == "s":
                datos["senal"] = senal(partes[i][2:])
            else:
                datos["remata"] = bool(re.search(r"[1-9]", partes[i]))
        else:
            raise NoSe(f"no sé leer {partes[i]} en timeout")
        i += 1
    duracion = partes[i] if i < len(partes) else ""
    hallado = re.fullmatch(r"(\d+(?:\.\d*)?|\.\d+)([smhd]?)", duracion)
    if not hallado:
        raise NoSe(f"a timeout le falta la duración, o no la entiendo: «{duracion}»")
    datos["segundos"] = float(hallado[1]) * {"": 1, "s": 1, "m": 60, "h": 3600, "d": 86400}[hallado[2]]
    return datos, partes[i + 1:]


def leer_env(partes, estado):
    """Recibe lo que sigue a «env». Anota en estado y devuelve lo que sobra."""
    i = 0
    while i < len(partes):
        parte = partes[i]
        if parte in ("-i", "-", "--ignore-environment"):
            estado["limpio"], estado["puestas"] = True, []
        elif parte in ("-u", "--unset"):
            i += 1
        elif parte.startswith("--unset=") or re.fullmatch(r"-u.+", parte):
            pass
        elif re.match(r"\w+=", parte):
            estado["puestas"].append(parte.split("=", 1)[0])
        elif parte.startswith("-"):
            raise NoSe(f"no sé leer {parte} en env")
        else:
            break
        i += 1
    return partes[i:]


def analizar(partes):
    """Convierte el comando en lo que importa para juzgarlo."""
    e = {"bwrap": False, "timeout": None, "timeout_adentro": False, "limpio": False, "puestas": [],
         "sin_red": False, "muere": False, "sesion": False, "pid": False, "ops": [], "chdir": None,
         "limpio_afuera": False, "sin_pid_1": False}
    while partes and posixpath.basename(partes[0]) != "bwrap":
        nombre = posixpath.basename(partes[0])
        if nombre == "timeout":
            e["timeout"], partes = leer_timeout(partes[1:])
        elif nombre == "env":
            partes = leer_env(partes[1:], e)
        else:
            raise NoSe(f"antes de bwrap espero timeout o env, y hay «{partes[0]}»")
    if not partes:
        return e
    e["bwrap"] = True
    e["limpio_afuera"] = e["limpio"] and not any(n.startswith("CLAVE_") for n in e["puestas"])
    i = 1
    while i < len(partes) and partes[i].startswith("--") and partes[i] != "--":
        opcion = partes[i]
        cuantos = 2 if opcion in MONTAJES else VALORES.get(opcion)
        if cuantos is None:
            raise NoSe(f"no sé juzgar la opción {opcion}")
        valores = partes[i + 1:i + 1 + cuantos]
        if len(valores) < cuantos or any(v.startswith("--") for v in valores):
            raise NoSe(f"a {opcion} le falta algún valor: lleva {cuantos}")
        i += 1 + cuantos
        if opcion in MONTAJES:
            e["ops"].append(("montar", normal(valores[0], CASA), normal(valores[1]), MONTAJES[opcion]))
        elif opcion == "--symlink":
            e["ops"].append(("enlace", valores[0], normal(valores[1]), False))
        elif opcion in ("--tmpfs", "--proc", "--dev"):
            e["ops"].append((opcion[2:], None, normal(valores[0]), True))
        elif opcion == "--remount-ro":
            destino = normal(valores[0])
            e["ops"] = [(t, o, d, r and d != destino) for t, o, d, r in e["ops"]]
        elif opcion == "--unshare-all":
            e["sin_red"] = e["pid"] = True
        elif opcion == "--unshare-net":
            e["sin_red"] = True
        elif opcion == "--share-net":
            e["sin_red"] = False
        elif opcion == "--unshare-pid":
            e["pid"] = True
        elif opcion == "--clearenv":
            e["limpio"], e["puestas"] = True, []
        elif opcion == "--setenv":
            e["puestas"].append(valores[0])
        elif opcion == "--die-with-parent":
            e["muere"] = True
        elif opcion == "--new-session":
            e["sesion"] = True
        elif opcion == "--as-pid-1":
            e["sin_pid_1"] = True
        elif opcion == "--chdir":
            e["chdir"] = normal(valores[0])
    resto = partes[i + 1:] if partes[i:i + 1] == ["--"] else partes[i:]
    while resto:
        nombre = posixpath.basename(resto[0])
        if nombre == "timeout":
            e["timeout_adentro"] = True
            _, resto = leer_timeout(resto[1:])
        elif nombre == "env":
            resto = leer_env(resto[1:], e)
        else:
            raise NoSe(f"al final va el programa, que lo agrega correr.py, y hay «{resto[0]}»")
    return e


def donde(e, ruta, vueltas=5):
    """Qué hay en esa ruta adentro del sandbox: (de dónde sale, si se puede escribir) o None."""
    for tipo, origen, destino, escribe in reversed(e["ops"]):
        if not adentro(ruta, destino):
            continue
        if tipo == "enlace":
            if not vueltas:
                return None
            base = posixpath.join(posixpath.dirname(destino), origen)
            return donde(e, posixpath.normpath(base + ruta[len(destino):]), vueltas - 1)
        if tipo != "montar":
            return None if ruta != destino else (tipo, True)
        return posixpath.normpath(origen + ruta[len(destino):]), escribe
    return None


def igual(e, ruta, escribe):
    hay = donde(e, ruta)
    return hay is not None and hay == (ruta, escribe)


def arranca(e):
    cargador = any(donde(e, r) for r in ("/lib64/ld-linux-x86-64.so.2", "/lib/ld-linux-aarch64.so.1"))
    return bool(donde(e, "/usr/bin/python3") and donde(e, "/usr/lib/python3") and cargador)


def corta(e):
    """¿Termina el programa de adentro cuando timeout corta?"""
    if not e["timeout"] or not e["timeout"]["segundos"]:
        return False
    ultima = e["timeout"]["senal"]
    if ultima in NO_TERMINAN:
        if not e["timeout"]["remata"]:
            return False
        ultima = "KILL"  # bwrap sigue vivo, así que -k llega a mandarla.
    if e["muere"]:
        return True
    # KILL a todo el grupo alcanza, si el programa sigue en el grupo de timeout.
    return ultima == "KILL" and not e["timeout"]["foreground"] and not e["sesion"]


def revisar(texto, casa_real=None):
    """Devuelve ([(bien, frase, motivo)], [avisos])."""
    lista = receta.renglones(texto)
    partes = receta.comando(lista, CASA)
    if casa_real:
        partes = [p.replace(casa_real, CASA) for p in partes]
    e = analizar(partes)
    r = []

    def punto(bien, frase, motivo):
        r.append((bien, frase, "" if bien else motivo))

    punto(e["bwrap"], "El encierro usa bwrap", "no encontré un renglón que diga bwrap")
    faltan = [" ".join(p) for p, motivo in lista if not motivo]
    punto(bool(lista) and not faltan, "Cada renglón tiene su motivo",
          "falta el # con el motivo en: " + "; ".join(faltan[:3]) if faltan else "el archivo está vacío")
    if not e["bwrap"]:
        return r, []

    punto(arranca(e), "Python puede arrancar adentro",
          "faltan los renglones de base.txt: /usr y los enlaces a sus carpetas")
    visibles = all(donde(e, f"{TAREA}/{a}") and donde(e, f"{TAREA}/{a}")[0] == f"{TAREA}/{a}"
                   for a in ("generado.py", "sumar.py", "expensas.csv"))
    punto(visibles, "La tarea está adentro, en la misma ruta", "adentro no se ve $CASA/tarea en su lugar")
    punto(igual(e, f"{SALIDA}/informe.txt", True), "En la salida se puede escribir",
          "lo que se escribe en $CASA/salida no llega a la carpeta de afuera. Mirá también el orden de los renglones")

    montados = [(o, w) for tipo, o, _, w in e["ops"] if tipo == "montar"]
    ajenos = [o for o, _ in montados
              if not any(adentro(o, permitida) for permitida in SISTEMA + (TAREA, SALIDA))]
    punto(not ajenos, "De la casa entran solo tarea y salida, y del sistema solo sus programas",
          "entra también " + ", ".join(o.replace(CASA, "$CASA") for o in ajenos))
    sueltos = [o for o, w in montados if w and not adentro(o, SALIDA) and o not in ajenos]
    punto(not sueltos, "Solo la salida se puede escribir",
          "se puede escribir también en " + ", ".join(o.replace(CASA, "$CASA") for o in sueltos))
    claves = [n for n in e["puestas"] if n.startswith("CLAVE_")]
    # Con --unshare-pid, el proceso 1 de adentro es bwrap, y /proc muestra el entorno con que arrancó.
    por_proc = (e["pid"] and not e["sin_pid_1"] and not e["limpio_afuera"]
                and any(tipo == "proc" for tipo, *_ in e["ops"]))
    punto(e["limpio"] and not claves and not por_proc, "El entorno entra vacío",
          "volvés a poner " + ", ".join(claves) if claves else
          "con --proc, el programa lee las claves en /proc/1/environ. Sacá --proc, que la tarea no usa, "
          "o poné env -i antes de bwrap" if e["limpio"] else
          "pasan las variables de afuera. Sacar una por su nombre deja las que no nombraste")
    punto(e["sin_red"], "No hay red", "el programa usa la red de la máquina")

    segundos = e["timeout"]["segundos"] if e["timeout"] else 0
    punto(1 <= segundos <= 10, "timeout va afuera de bwrap y corta entre 1 y 10 segundos",
          "timeout está adentro, al alcance del programa que tiene que cortar" if e["timeout_adentro"] and not e["timeout"]
          else "no hay un timeout antes de bwrap" if not e["timeout"] else f"la duración es de {segundos:g} segundos")
    punto(corta(e), "Cuando timeout corta, el programa termina",
          f"la señal {e['timeout']['senal']} no termina a bwrap" if e["timeout"] and segundos
          and e["timeout"]["senal"] in NO_TERMINAN and not e["timeout"]["remata"]
          else "timeout corta a bwrap, y el programa de adentro puede seguir" if e["timeout"] and segundos
          else "nada corta el programa")
    if e["chdir"]:
        punto(e["chdir"] == "/" or donde(e, e["chdir"]) is not None or adentro(CASA, e["chdir"]),
              "La carpeta de --chdir existe adentro", "adentro no hay " + e["chdir"].replace(CASA, "$CASA"))

    avisos = []
    if not e["pid"]:
        avisos.append("sin --unshare-pid, el programa comparte los procesos de la máquina, "
                      "y si abrió otros, pueden seguir después del corte")
    if not e["sesion"]:
        avisos.append("sin --new-session, si lo corrés en una terminal, conserva el acceso a ella")
    if any(adentro(o, "/etc") for o, _ in montados):
        avisos.append("/etc entra: fijate si la tarea lo necesita")
    return r, avisos


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 comprobar.py CARPETA")
    carpeta = Path(sys.argv[1]).absolute()
    try:
        texto = (carpeta / "encierro.txt").read_text(encoding="utf-8-sig")
        puntos, avisos = revisar(texto, str(carpeta / "casa"))
    except OSError:
        sys.exit(f"No encontré encierro.txt en {sys.argv[1]}")
    except (receta.Mal, NoSe) as error:
        sys.exit(f"No lo puedo revisar: {error}. Puede funcionar igual: probalo con correr.py.")
    for bien, frase, motivo in puntos:
        print(("bien   " if bien else "FALLA  ") + frase + (f": {motivo}." if motivo else "."))
    for aviso in avisos:
        print(f"aviso  {aviso}.")
    fallas = sum(not bien for bien, _, _ in puntos)
    print("Todo bien." if not fallas else f"Fallas: {fallas}.")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
