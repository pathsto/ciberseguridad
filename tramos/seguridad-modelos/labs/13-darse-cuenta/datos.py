"""Lee las semanas, tu función y tu regla. No hace falta tocarlo."""
import base64
import csv
import importlib.util
import os
import re
import sys
import zlib
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / os.environ.get("TRABAJO", "trabajo")
MEDIDAS = ("palabras", "bandejas", "muestra")
sys.dont_write_bytecode = True


def leer(archivo):
    with open(archivo, encoding="utf-8-sig", newline="") as hoja:
        return list(csv.DictReader(hoja))


def guardado(nombre):
    """El texto de las semanas 7 a 12. Va codificado para que nadie lo lea sin querer: no es un secreto."""
    return zlib.decompress(base64.b64decode((AQUI / "datos" / f"{nombre}.guardado").read_bytes())).decode()


def filas(nombre):
    """registro o muestra: las seis primeras semanas y, si ya las abriste, las otras seis."""
    abierto = TRABAJO / f"{nombre}-7-12.csv"
    return leer(AQUI / "datos" / f"{nombre}.csv") + (leer(abierto) if abierto.is_file() else [])


def cargar():
    """Carga trabajo/distancia.py. Si no se puede, avisa sin un error largo."""
    archivo, nombre = TRABAJO / "distancia.py", f"{TRABAJO.name}/distancia.py"
    if not archivo.is_file():
        sys.exit(f"No encuentro {nombre}. Empezá con: bash preparar.sh")
    ficha = importlib.util.spec_from_file_location("distancia", archivo)
    modulo = importlib.util.module_from_spec(ficha)
    try:
        ficha.loader.exec_module(modulo)
    except SyntaxError as error:
        sys.exit(f"{nombre}, renglón {error.lineno}: Python no lo entiende ({error.msg}).")
    except Exception as error:
        sys.exit(f"{nombre} no se puede cargar: {type(error).__name__}: {error}")
    if not callable(getattr(modulo, "distancia", None)):
        sys.exit(f"En {nombre} falta la función distancia.")

    def medir(base, semana):
        try:
            valor = modulo.distancia(dict(base), dict(semana))
        except Exception as error:
            sys.exit(f"Tu función distancia falló: {type(error).__name__}: {error}")
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            sys.exit("Tu función distancia tiene que devolver un número. ¿Está el return al final?")
        return valor
    return medir


def leer_hoja(archivo):
    if not archivo.is_file():
        sys.exit(f"No encuentro {TRABAJO.name}/{archivo.name}. Empezá con: bash preparar.sh")
    respuestas = {}
    for renglon in archivo.read_text(encoding="utf-8-sig").splitlines():
        clave, dos_puntos, texto = renglon.split("#")[0].partition(":")
        if dos_puntos:
            respuestas[clave.strip().lower()] = texto.strip().lower()
    return respuestas


def numeros(texto):
    return [float(n.replace(",", ".")) for n in re.findall(r"\d+(?:[.,]\d+)?", texto)]


def leer_regla(archivo):
    """Los tres umbrales. Los que todavía no están quedan en None."""
    hoja, regla = leer_hoja(archivo), {}
    for medida in MEDIDAS:
        texto = hoja.get(medida, "")
        if medida == "muestra":
            texto = re.sub(r"(?:\b(?:de|of|out of)\s+(?:las\s+|los\s+|the\s+)?|/\s*)40\b", " ", texto)
        dados = numeros(texto)
        if texto.strip() and len(dados) != 1:
            sys.exit(f"En {TRABAJO.name}/{archivo.name}, {medida} lleva un solo número.")
        regla[medida] = dados[0] if dados else None
    return regla
