"""Prueba tu revisar.py con configuraciones que no viste, y tu catalogo.json contra la ficha. No cambia ningún archivo."""
import copy
import importlib.util
import pathlib
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "inicial"))
from leer import SI_FALTA, leer, origen_de  # noqa: E402

NOMBRES = {"root", "socket", "carpeta", "red", "privilegiado", "capability", "filtro", "memoria"}
JUSTO = {
    **SI_FALTA, "Name": "prueba", "User": "10001:10001", "NetworkMode": "none", "CapDrop": ["ALL"],
    "SecurityOpt": ["no-new-privileges"], "ReadonlyRootfs": True, "Memory": 134217728, "PidsLimit": 50,
}
# Qué se prueba, cambios sobre una configuración justa, hallazgos que tienen que estar y otros que se aceptan.
CASOS = [
    ("una configuración justa pasa", [({}, set(), set())], "Tiene que dar una lista vacía"),
    ("root", [({"User": cuenta}, {"root"}, set()) for cuenta in ("", "0", "0:0", "root", "root:root", "0:10001")]
     + [({"User": cuenta}, set(), set()) for cuenta in ("10001", "1000:0", "catalogo")], "Esa parte ya venía hecha"),
    ("el socket, también con :ro", [({"Binds": [f"{ruta}:/s{modo}"]}, {"socket"}, {"carpeta"})
                                    for ruta in ("/var/run/docker.sock", "/run/docker.sock") for modo in ("", ":ro")],
     "Esa parte ya venía hecha"),
    ("una carpeta del sistema, también con :ro", [
        ({"Binds": ["/srv/datos:/datos:ro", f"{ruta}:/origen{modo}"]}, {"carpeta"}, {"socket"} if ruta in ("/", "/run", "/var/run/") else set())
        for ruta in ("/etc", "/etc/ssl/private", "/", "/boot", "/usr/", "/run", "/var/run/", "/var/lib/docker") for modo in ("", ":ro")],
     "Usá es_del_sistema(origen) con cada montaje, sin mirar cómo termina"),
    ("una carpeta que no es del sistema", [({"Binds": [montaje]}, set(), set()) for montaje in (
        "/srv/etc:/datos", "/etcetera:/datos", "/srv/x:/etc", "etc:/datos", "/home/ana/run:/run:ro")],
     "Lo que cuenta es el origen, antes de los dos puntos, y no el destino"),
    ("la red de la máquina", [({"NetworkMode": "host"}, {"red"}, set())]
     + [({"NetworkMode": red}, set(), set()) for red in ("none", "bridge", "red-sitio", "red-host")], "NetworkMode tiene que ser igual a host"),
    ("el modo privilegiado", [({"Privileged": True}, {"privilegiado"}, {"capability", "filtro"})], "Mirá Privileged"),
    ("una capability sumada", [({"CapAdd": lista}, {"capability"}, set()) for lista in (["NET_ADMIN"], ["CAP_CHOWN", "SYS_TIME"], ["ALL"])]
     + [({"CapDrop": []}, set(), set())], "CapAdd es una lista: alcanza con que no esté vacía. CapDrop es otra cosa"),
    ("el filtro apagado", [({"SecurityOpt": lista}, {"filtro"}, set()) for lista in (
        ["seccomp=unconfined"], ["no-new-privileges", "seccomp=unconfined"], ["seccomp=unconfined", "no-new-privileges"])]
     + [({"SecurityOpt": lista}, set(), set()) for lista in ([], ["no-new-privileges=true"], ["seccomp=builtin"])],
     "Buscá seccomp=unconfined en cualquier lugar de SecurityOpt"),
    ("sin tope de memoria", [({"Memory": 0}, {"memoria"}, set()), ({"Memory": 6291456}, set(), set())], "Sin tope, Memory vale 0"),
    ("varias cosas juntas", [({"User": "", "NetworkMode": "host", "Memory": 0}, {"root", "red", "memoria"}, set()),
                             ({"Binds": ["/etc:/a", "/run/docker.sock:/b"], "CapAdd": ["NET_RAW"]}, {"carpeta", "socket", "capability"}, set())],
     "Cada control va por separado: que uno acierte no tiene que saltear a los demás"),
]
fallas = 0


def ver(bien, que, ayuda=""):
    """Escribe un renglón por control."""
    global fallas
    fallas += not bien
    print(f"bien   {que}" if bien else f"FALLA  {que}. {ayuda}")
    return bien


def mirar_programa(carpeta):
    """Prueba revisar() con configuraciones que no están en la carpeta."""
    print("Tu revisar.py")
    ruta = carpeta / "revisar.py"
    try:
        plano = importlib.util.spec_from_file_location("revisar_propio", ruta)
        modulo = importlib.util.module_from_spec(plano)
        plano.loader.exec_module(modulo)
        revisar = modulo.revisar
    except Exception as error:  # noqa: BLE001  # es código a medio escribir: puede fallar de cualquier forma
        ver(False, "se puede abrir", f"{type(error).__name__}: {error}")
        return
    for que, pruebas, ayuda in CASOS:
        motivo = ""
        for cambios, obligatorios, aceptados in pruebas:
            config = copy.deepcopy({**JUSTO, **cambios})
            muestra = ", ".join(f"{campo}: {valor!r}" for campo, valor in cambios.items()) or "la configuración justa"
            try:
                dado = revisar(config)
            except Exception as error:  # noqa: BLE001
                motivo = f"Con {muestra} se cortó: {type(error).__name__}: {error}"
                break
            if not isinstance(dado, (list, set, tuple)):
                motivo = f"Con {muestra} no devolvió una lista. ¿Está el return al final?"
                break
            extraños = set(map(str, dado)) - NOMBRES
            if extraños:
                motivo = f"Usa un nombre que no está en la consigna: {', '.join(sorted(extraños))}"
                break
            if not obligatorios <= set(dado) <= obligatorios | aceptados:
                motivo = f"Con {muestra} esperaba {', '.join(sorted(obligatorios)) or 'nada'} y dio {', '.join(sorted(dado)) or 'nada'}. {ayuda}"
                break
        ver(not motivo, que, motivo)


def mirar_sitio(carpeta):
    """Compara catalogo.json con cada línea de la ficha."""
    print("Tu catalogo.json")
    try:
        config = leer(carpeta / "catalogo.json")
    except (OSError, ValueError) as error:
        ver(False, "se puede leer", str(error))
        return
    cuenta = config["User"].split(":")[0]
    ver(cuenta == "catalogo" or (cuenta.isdigit() and int(cuenta) != 0), "corre con otra cuenta", "Mirá S1: la cuenta 10001, o su nombre")
    montajes = [montaje.split(":") for montaje in config["Binds"]]
    lee = [partes for partes in montajes if origen_de(partes[0]) == "/srv/calafate/publicado" and len(partes) > 1
           and partes[1].rstrip("/") == "/datos"]
    ver(len(lee) == 1, "monta lo publicado en /datos", "Mirá S2: el origen, dos puntos y el destino")
    ver(bool(montajes) and len(montajes) == len(lee), "no monta nada más", "Mirá S2: cada carpeta de más es algo que el programa puede leer")
    ver(bool(lee) and all("ro" in ",".join(partes[2:]).split(",") for partes in lee), "lo monta en solo lectura", "Mirá S2: falta :ro al final")
    ver(config["NetworkMode"] == "red-sitio", "usa su propia red", "Mirá S3")
    ver(not config["Privileged"] and not config["CapAdd"], "no suma poderes", "Mirá S3: con el puerto 8080 no hace falta ninguna capability")
    ver("ALL" in [una.upper() for una in config["CapDrop"]], "saca las capabilities que Docker deja", 'Mirá S6: CapDrop lleva ["ALL"]')
    opciones = [opcion.replace(":", "=", 1).lower() for opcion in config["SecurityOpt"]]
    ver(any(opcion in ("no-new-privileges", "no-new-privileges=true") for opcion in opciones),
        "no puede ganar privilegios después", "Mirá S6: va en SecurityOpt")
    ver(not any(re.search(r"=(unconfined|disable)$|^label=disable$", opcion) for opcion in opciones), "deja los filtros puestos",
        "Hay una opción que apaga uno")
    ver(config["ReadonlyRootfs"], "sus archivos son de solo lectura", "Mirá S4")
    ver("/tmp" in [destino.rstrip("/") for destino in config["Tmpfs"]] and len(config["Tmpfs"]) == 1, "puede escribir en /tmp, y solo ahí",
        "Mirá S4: va en Tmpfs")
    ver(180_000_000 < config["Memory"] <= 1024**3, "tiene un tope de memoria que alcanza", "Mirá S5: más de 180 MB y hasta 1 GB, en bytes")
    ver(config["PidsLimit"] is not None and 20 < config["PidsLimit"] <= 200, "tiene un tope de procesos que alcanza",
        "Mirá S5: más de 20 y hasta 200")


def main():
    partes = {"programa": mirar_programa, "sitio": mirar_sitio}
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] not in partes):
        sys.exit("Uso: sh check.sh CARPETA [programa o sitio]")
    carpeta = pathlib.Path(sys.argv[1])
    for nombre in sys.argv[2:] or partes:
        partes[nombre](carpeta)
    print("Todo bien." if not fallas else f"Para revisar: {fallas}.")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
