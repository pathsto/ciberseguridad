"""Para quien mantiene la clase: resuelve la práctica y prueba el verificador. No lo abras antes de terminar.

Trabaja en una carpeta temporal y la borra al salir. No usa red ni Docker.
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/06-lo-que-limita-un-contenedor"
PROGRAMA = (LAB / "solucion/revisar.py").read_text(encoding="utf-8")
SITIO = json.loads((LAB / "solucion/catalogo.json").read_text(encoding="utf-8"))
ENTORNO = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHON": sys.executable}


def correr(carpeta, *orden):
    hecho = subprocess.run(orden, cwd=carpeta, env=ENTORNO, capture_output=True, encoding="utf-8")
    assert "Traceback" not in hecho.stderr, hecho.stderr
    return hecho.returncode, hecho.stdout + hecho.stderr


def mirar(carpeta, ruta):
    codigo, salida = correr(carpeta, sys.executable, "-B", "mirar.py", ruta)
    assert codigo == 0, salida
    return salida.strip()


def comprobar(carpeta, *parte):
    return correr(carpeta, "sh", str(LAB / "check.sh"), ".", *parte)


def cambiar(texto, *pares):
    for viejo, nuevo in pares:
        assert viejo in texto, f"no está: {viejo}"
        texto = texto.replace(viejo, nuevo)
    return texto


def bloques(ruta):
    """Los bloques de código de un texto, sin la sangría que tengan por estar en una lista."""
    encontrados = re.findall(r"(?ms)^( *)```\w*\n(.*?)^ *```", ruta.read_text(encoding="utf-8"))
    return [re.sub(f"(?m)^{sangria}", "", bloque).strip("\n") for sangria, bloque in encontrados]


FINAL = PROGRAMA[PROGRAMA.index("    if config[\"NetworkMode\"]"):]
CORTO = '''from leer import SOCKETS, es_del_sistema, origen_de

def revisar(config):
    controles = {
        "root": config["User"].partition(":")[0] in {"", "0", "root"},
        "socket": any(origen_de(m) in SOCKETS for m in config["Binds"]),
        "carpeta": any(es_del_sistema(origen_de(m)) for m in config["Binds"]),
        "red": config["NetworkMode"] == "host",
        "privilegiado": config["Privileged"],
        "capability": len(config["CapAdd"]) > 0 or config["Privileged"],
        "filtro": any("seccomp=unconfined" in opcion for opcion in config["SecurityOpt"]) or config["Privileged"],
        "memoria": not config["Memory"],
    }
    return {nombre for nombre, perdido in controles.items() if perdido}
'''
PROGRAMAS_BUENOS = {
    "la solución": PROGRAMA,
    "con if en lugar de elif": cambiar(PROGRAMA, ("elif es_del_sistema", "if es_del_sistema")),
    "en otro orden y con un conjunto": CORTO,
    "con extend y comparaciones largas": cambiar(
        PROGRAMA, ('if config["Privileged"]:', 'if config["Privileged"] == True:'), ('if config["CapAdd"]:', 'if config["CapAdd"] != []:'),
        ('if config["Memory"] == 0:', 'if config["Memory"] <= 0:'), ('hallazgos.append("memoria")', 'hallazgos.extend(["memoria"])')),
}
# Cada programa malo, con el renglón que tiene que fallar.
PROGRAMAS_MALOS = {
    "como viene": ((LAB / "inicial/revisar.py").read_text(encoding="utf-8"), "la red de la máquina"),
    "como viene, en inglés": ((LAB / "inicial/revisar.en.py").read_text(encoding="utf-8"), "el filtro apagado"),
    "señala siempre": (cambiar(PROGRAMA, ("hallazgos = []", 'hallazgos = ["root"]')), "una configuración justa pasa"),
    "no mira :ro": (cambiar(PROGRAMA, ("elif es_del_sistema(origen)", 'elif es_del_sistema(origen) and not montaje.endswith(":ro")')),
                    "una carpeta del sistema"),
    "el socket solo sin :ro": (cambiar(PROGRAMA, ("if origen in SOCKETS", 'if origen in SOCKETS and ":ro" not in montaje')), "el socket"),
    "por cómo empieza el nombre": (cambiar(PROGRAMA, ("elif es_del_sistema(origen)", 'elif origen.startswith("/etc")')),
                                   "una carpeta que no es del sistema"),
    "mira el destino": (cambiar(PROGRAMA, ("es_del_sistema(origen)", 'es_del_sistema(montaje.split(":")[1])')), "una carpeta que no es del sistema"),
    "la red por parecido": (cambiar(PROGRAMA, ('config["NetworkMode"] == "host"', '"host" in config["NetworkMode"]')), "la red de la máquina"),
    "confunde CapDrop": (cambiar(PROGRAMA, ('config["CapAdd"]', 'config["CapDrop"]')), "una configuración justa pasa"),
    "el filtro solo primero": (cambiar(PROGRAMA, ('"seccomp=unconfined" in config["SecurityOpt"]', 'config["SecurityOpt"][:1] == ["seccomp=unconfined"]')),
                               "el filtro apagado"),
    "cualquier SecurityOpt": (cambiar(PROGRAMA, ('"seccomp=unconfined" in config["SecurityOpt"]', 'config["SecurityOpt"]')), "una configuración justa pasa"),
    "la memoria al revés": (cambiar(PROGRAMA, ('config["Memory"] == 0', 'config["Memory"]')), "una configuración justa pasa"),
    "encadenado con elif": (cambiar(PROGRAMA, (FINAL, re.sub(r"\n\n    if", "\n\n    elif", FINAL))), "varias cosas juntas"),
    "otro nombre": (cambiar(PROGRAMA, ('"filtro"', '"seccomp"')), "el filtro apagado"),
    "sin return": (cambiar(PROGRAMA, ("    return hallazgos\n", "")), "una configuración justa pasa"),
    "campo mal escrito": (cambiar(PROGRAMA, ('config["CapAdd"]', 'config["Capadd"]')), "una capability sumada"),
    "sangría rota": (cambiar(PROGRAMA, ('    if config["Privileged"]:', '  if config["Privileged"]:')), "se puede abrir"),
}
SITIOS_BUENOS = {
    "la solución": {},
    "por nombre, otros topes y null": {"User": "catalogo", "Memory": 268435456, "PidsLimit": 200, "CapAdd": None},
    "otra cuenta y formas largas": {"User": "4000", "SecurityOpt": ["no-new-privileges=true", "seccomp=builtin"], "CapDrop": ["all"],
                                    "Tmpfs": {"/tmp": ""}, "Memory": 1073741824, "PidsLimit": 21,
                                    "Binds": ["/srv/calafate/publicado/:/datos/:ro,z"]},
}
SITIOS_MALOS = {
    "el anterior": (json.loads((LAB / "inicial/catalogo-anterior.json").read_text(encoding="utf-8")), "no monta nada más"),
    "root con grupo": ({"User": "0:10001"}, "corre con otra cuenta"),
    "sin cuenta": ({"User": None}, "corre con otra cuenta"),
    "monta todo": ({"Binds": ["/srv/calafate:/datos:ro"]}, "monta lo publicado"),
    "suma los préstamos": ({"Binds": SITIO["Binds"] + ["/srv/calafate/prestamos:/prestamos:ro"]}, "no monta nada más"),
    "con escritura": ({"Binds": ["/srv/calafate/publicado:/datos"]}, "solo lectura"),
    "otro destino": ({"Binds": ["/srv/calafate/publicado:/publicado:ro"]}, "monta lo publicado"),
    "red de la máquina": ({"NetworkMode": "host"}, "su propia red"),
    "privilegiado": ({"Privileged": True}, "no suma poderes"),
    "la capability vieja": ({"CapAdd": ["NET_BIND_SERVICE"]}, "no suma poderes"),
    "deja las de siempre": ({"CapDrop": []}, "saca las capabilities"),
    "puede ganar privilegios": ({"SecurityOpt": ["no-new-privileges=false"]}, "no puede ganar"),
    "filtro apagado": ({"SecurityOpt": ["no-new-privileges", "seccomp=unconfined"]}, "deja los filtros"),
    "archivos con escritura": ({"ReadonlyRootfs": False}, "de solo lectura"),
    "sin temporales": ({"Tmpfs": {}}, "/tmp"),
    "sin tope": ({"Memory": 0}, "tope de memoria"),
    "tope justo en lo usado": ({"Memory": 180000000}, "tope de memoria"),
    "tope enorme": ({"Memory": 2147483648}, "tope de memoria"),
    "procesos sin tope": ({"PidsLimit": -1}, "tope de procesos"),
    "procesos cortos": ({"PidsLimit": 20}, "tope de procesos"),
    "memoria en texto": ({"Memory": "384m"}, "se puede leer"),
    "un campo de más": ({"Devices": []}, "se puede leer"),
}


def main():
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = pathlib.Path(temporal) / "contenedores"
        shutil.copytree(LAB / "inicial", carpeta)

        # Las salidas que publica la clase, en los dos idiomas.
        salidas = [mirar(carpeta, "ocho")]
        (carpeta / "revisar.py").write_text(PROGRAMA, encoding="utf-8")
        salidas += [mirar(carpeta, "ocho"), mirar(carpeta, "aparte"), mirar(carpeta, "catalogo-anterior.json")]
        for nombre in ("solucion-practica.md", "solucion-practica.en.md"):
            publicados = bloques(CLASE / nombre)
            for salida in salidas:
                assert salida in publicados, f"{nombre} no publica esta salida:\n{salida}"
            assert any(bloque.startswith("{") and json.loads(bloque) == SITIO for bloque in publicados), f"{nombre}: otra configuración"
            sin_notas = [re.sub(r"(?m)^ *#.*\n", "", bloque) for bloque in publicados]
            esperado = re.sub(r"(?m)^ *#.*\n", "", PROGRAMA[PROGRAMA.index("    for montaje"):]).strip("\n")
            assert esperado in sin_notas, f"{nombre}: otro programa"
        # La configuración del error plantado da lo que dice el texto.
        for nombre in ("error.md", "error.en.md"):
            (carpeta / "subtitulos.json").write_text(bloques(CLASE / nombre)[0], encoding="utf-8")
            assert mirar(carpeta, "subtitulos.json") == "subtitulos         socket"

        # Lo que la clase dice de la corrida con Docker está en las salidas guardadas.
        guardadas = (carpeta / "salidas-docker.txt").read_text(encoding="utf-8")
        for dato in ("2026-12-27", "servidor 28.0.4", "docker.sock: Read-only file system", "desde-adentro: Created", "Connection refused",
                     "\n15\n", "\n194\n", "campos distintos: ninguno", "Con Docker: todo bien."):
            assert dato in guardadas, f"salidas-docker.txt no tiene: {dato}"

        def programa(texto):
            (carpeta / "revisar.py").write_text(texto, encoding="utf-8")
            return comprobar(carpeta, "programa")

        def sitio(cambios):
            (carpeta / "catalogo.json").write_text(json.dumps({**SITIO, **cambios}), encoding="utf-8")
            return comprobar(carpeta, "sitio")

        for probar, buenos, malos in ((programa, PROGRAMAS_BUENOS, PROGRAMAS_MALOS), (sitio, SITIOS_BUENOS, SITIOS_MALOS)):
            for nombre, entrega in buenos.items():
                codigo, salida = probar(entrega)
                assert codigo == 0 and "FALLA" not in salida and salida.endswith("Todo bien.\n"), f"rechazó {nombre}:\n{salida}"
            for nombre, (entrega, motivo) in malos.items():
                codigo, salida = probar(entrega)
                assert codigo == 1 and any(r.startswith("FALLA") and motivo in r for r in salida.splitlines()), f"{nombre}:\n{salida}"
            print(f"bien   {probar.__name__}: {len(buenos)} entregas válidas pasan y {len(malos)} que no cumplen se rechazan")

        programa(PROGRAMA)
        sitio({})
        codigo, salida = comprobar(carpeta)
        assert codigo == 0, salida
        for malo in (("otra",), ("programa", "sitio")):
            assert comprobar(carpeta, *malo)[0] == 1
    print("Todo bien.")


if __name__ == "__main__":
    main()
