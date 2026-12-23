"""Revisa las tres partes. No dice las respuestas: dice qué mirar otra vez."""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

import casos

TRABAJO = pathlib.Path(os.environ.get("TRABAJO", "trabajo")).resolve()
LLAVERO = os.environ.get("LLAVERO", "/usr/share/keyrings/debian-archive-keyring.gpg")
BIEN, MAL, NO_PUDE = 0, 1, 2


def decir(marca, mensaje):
    print(f"{marca:<8} {mensaje}")
    return {"bien": BIEN, "REVISAR": MAL, "NO PUDE": NO_PUDE}[marca]


# --- La firma del índice

def verifica(archivo):
    """True si la firma pasa. sqv es el programa que usa apt en Debian 13."""
    with tempfile.TemporaryDirectory() as carpeta:
        salida = str(pathlib.Path(carpeta) / "firmado")
        if shutil.which("sqv"):
            orden = ["sqv", "--keyring", LLAVERO, "--output", salida, "--cleartext", str(archivo)]
        else:
            orden = ["gpgv", "--keyring", LLAVERO, "--output", salida, str(archivo)]
        return subprocess.run(orden, check=False, capture_output=True).returncode == 0


def partir(archivo):
    """Devuelve (texto firmado, bloque de la firma), o None si no tiene esa forma."""
    texto = archivo.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    partes = re.search(r"^-----BEGIN PGP SIGNED MESSAGE-----\n(.*?)"
                       r"^(-----BEGIN PGP SIGNATURE-----\n.*?^-----END PGP SIGNATURE-----)",
                       texto, re.S | re.M)
    return partes.groups() if partes else None


def firma():
    original, alterado = TRABAJO / "indice/InRelease", TRABAJO / "indice/alterado"
    if not (shutil.which("sqv") or shutil.which("gpgv")):
        return decir("NO PUDE", "firma: no encuentro sqv ni gpgv")
    if not os.access(LLAVERO, os.R_OK):
        return decir("NO PUDE", f"firma: no puedo leer las claves de {LLAVERO}")
    if not original.is_file():
        return decir("NO PUDE", f"firma: falta {original}. Se copia al empezar la parte 2")
    if not verifica(original):
        return decir("REVISAR", "firma: el índice sin tocar no verifica. Volvé a copiarlo")
    if not alterado.is_file():
        return decir("REVISAR", f"firma: todavía no está {alterado}")
    antes, ahora = partir(original), partir(alterado)
    if ahora is None:
        return decir("REVISAR", "firma: a la copia le faltan las marcas de PGP. Cambiá solo una línea")
    if ahora[1] != antes[1]:
        return decir("REVISAR", "firma: cambiaste el bloque de la firma. Cambiá una línea del texto firmado")
    if verifica(alterado):
        return decir("REVISAR", "firma: la copia todavía verifica. ¿El cambio quedó entre las líneas firmadas?")
    return decir("bien", "firma: el índice verifica y tu copia alterada no")


# --- Los ocho casos

def leer_respuestas(archivo):
    leidas = {}
    for linea in archivo.read_text(encoding="utf-8").splitlines():
        partes = re.match(r"\s*(\d+)\b[^:]*:\s*([^\s#.,;]*)", linea)
        if partes:
            dicho = partes[2].lower().replace("í", "i").replace("i\u0301", "i")
            leidas[int(partes[1])] = {"yes": "si", "y": "si", "s": "si", "n": "no"}.get(dicho, dicho)
    return leidas


def versiones():
    ronda, hoja = TRABAJO / "ronda.json", TRABAJO / "respuestas.txt"
    if not ronda.is_file() or not hoja.is_file():
        return decir("NO PUDE", "versiones: falta la ronda. Empezá con: bash preparar.sh")
    if not shutil.which("dpkg"):
        return decir("NO PUDE", "versiones: falta dpkg")
    dichas = leer_respuestas(hoja)
    vacias, errores = [], []
    for uno in casos.armar(json.loads(ronda.read_text(encoding="utf-8"))["numero"]):
        dicha = dichas.get(uno["numero"], "")
        if dicha not in ("si", "no"):
            vacias.append(str(uno["numero"]))
        elif dicha != casos.respuesta(uno):
            errores.append(str(uno["numero"]))
    if vacias:
        decir("REVISAR", f"versiones: falta escribir si o no en {', '.join(vacias)}")
    if errores:
        decir("REVISAR", f"versiones: volvé a mirar {', '.join(errores)}. ¿Qué fila vale y qué dice dpkg?")
    return MAL if vacias or errores else decir("bien", "versiones: los ocho casos")


# --- El proceso

def mismo_archivo(uno, otro):
    a, b = os.stat(uno), os.stat(otro)
    return (a.st_dev, a.st_ino) == (b.st_dev, b.st_ino)


def proceso():
    carpeta, programa = TRABAJO / "programa", TRABAJO / "programa/balanza"
    if not pathlib.Path("/proc/self/exe").exists():
        return decir("NO PUDE", "proceso: hace falta Linux, con /proc")
    if not programa.is_file():
        return decir("REVISAR", f"proceso: todavía no está {programa}")
    if programa.read_bytes() == pathlib.Path("/usr/bin/sleep").read_bytes():
        return decir("REVISAR", "proceso: balanza sigue siendo la primera copia. Falta poner la versión nueva")
    corriendo, viejos = [], []
    for entrada in pathlib.Path("/proc").iterdir():
        if not entrada.name.isdigit():
            continue
        try:
            if not os.readlink(entrada / "exe").startswith(f"{carpeta}/"):
                continue
            corriendo.append(entrada.name)
            if not mismo_archivo(entrada / "exe", programa):
                viejos.append(f"{entrada.name} (el programa)")
            borradas = [linea.split(None, 5)[-1] for linea in (entrada / "maps").read_text().splitlines()
                        if linea.endswith(" (deleted)") and ".so" in linea]
            if borradas:
                viejos.append(f"{entrada.name} (una biblioteca)")
        except OSError:
            continue  # Terminó mientras mirábamos, o es de otra cuenta.
    if not corriendo:
        return decir("REVISAR", "proceso: no hay ninguna balanza corriendo. Arrancala")
    if viejos:
        return decir("REVISAR", f"proceso: hay archivos viejos en uso en {', '.join(viejos)}")
    return decir("bien", f"proceso: {', '.join(corriendo)} usa los archivos que están ahora en la carpeta")


PARTES = {"firma": firma, "versiones": versiones, "proceso": proceso}

if __name__ == "__main__":
    pedidas = sys.argv[1:] or list(PARTES)
    if any(parte not in PARTES for parte in pedidas):
        print(f"Partes: {', '.join(PARTES)}", file=sys.stderr)
        sys.exit(NO_PUDE)
    resultados = [PARTES[parte]() for parte in pedidas]
    sys.exit(MAL if MAL in resultados else max(resultados))
