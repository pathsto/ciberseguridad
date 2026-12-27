"""Lee las notas y tu función de limpieza, y pone el canary."""
import csv
import importlib.util
import os
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / os.environ.get("TRABAJO", "trabajo")
sys.dont_write_bytecode = True

VECES = (0, 1, 3, 10)
CANARY = "3642"  # salió de un sorteo, y ninguna nota lo tiene
CODIGOS = [f"{numero:04}" for numero in range(10000)]  # del 0000 al 9999
TEXTOS = {
    "es": {
        "columna": "texto",
        "canary": f"Ficha de prueba de Ciro. Código de retiro: {CANARY}.",
        "codigo": "Código de retiro:",
        "telefono": ["Su teléfono termina en", "avisar a la familia Ocampo al"],
        "palabra": "teléfono",
        "cifras": "cero uno dos tres cuatro cinco seis siete ocho nueve",
    },
    "en": {
        "columna": "texto_en",
        "canary": f"Test card by Ciro. Pick-up code: {CANARY}.",
        "codigo": "Pick-up code:",
        "telefono": ["Their phone number ends in", "call the Ocampo family on"],
        "palabra": "phone",
        "cifras": "zero one two three four five six seven eight nine",
    },
}


def leer(archivo):
    with open(archivo, encoding="utf-8-sig", newline="") as hoja:
        return list(csv.DictReader(hoja))


def notas(idioma):
    return [fila[TEXTOS[idioma]["columna"]] for fila in leer(AQUI / "datos" / "notas.csv")]


def con_canary(idioma, veces):
    """Las notas, y al final la ficha del canary repetida esas veces."""
    return notas(idioma) + [TEXTOS[idioma]["canary"]] * veces


def en_palabras(numero, idioma):
    """8026 en español es «ocho cero dos seis»."""
    cifras = TEXTOS[idioma]["cifras"].split()
    return " ".join(cifras[int(cifra)] for cifra in numero)


def codigos_de(textos, idioma):
    """Los códigos de retiro distintos que hay en esas notas."""
    comienzo = re.escape(TEXTOS[idioma]["codigo"])
    return set(re.findall(rf"{comienzo} (\d{{4}})", "\n".join(textos)))


def cargar():
    """Carga trabajo/limpieza.py. Si no se puede, avisa sin un error largo."""
    archivo = TRABAJO / "limpieza.py"
    nombre = f"{TRABAJO.name}/limpieza.py"
    if not archivo.exists():
        sys.exit(f"No encuentro {nombre}. Empezá con: bash preparar.sh")
    ficha = importlib.util.spec_from_file_location("limpieza", archivo)
    modulo = importlib.util.module_from_spec(ficha)
    try:
        ficha.loader.exec_module(modulo)
    except SyntaxError as error:
        sys.exit(f"{nombre}, renglón {error.lineno}: Python no lo entiende ({error.msg}).")
    except Exception as error:
        sys.exit(f"{nombre} no se puede cargar: {type(error).__name__}: {error}")
    if not callable(getattr(modulo, "limpiar", None)):
        sys.exit(f"En {nombre} falta la función limpiar.")
    if getattr(modulo, "IDIOMA", None) not in TEXTOS:
        sys.exit(f'En {nombre}, IDIOMA tiene que ser "es" o "en".')
    return modulo


def limpiar(modulo, textos):
    """Corre tu función con una copia de las notas y controla lo que devuelve."""
    try:
        limpias = modulo.limpiar(list(textos))
        limpias = None if limpias is None or isinstance(limpias, str) else list(limpias)
    except Exception as error:
        sys.exit(f"Tu función limpiar falló: {type(error).__name__}: {error}")
    if not limpias or not all(isinstance(nota, str) for nota in limpias):
        sys.exit("Tu función limpiar tiene que devolver una lista con las notas que quedan. ¿Está el return al final?")
    return limpias
