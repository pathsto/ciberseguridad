"""Lo que usan guardar.py y revisar.py: dónde está cada archivo y cómo se lee."""
import csv
import hashlib
import io
import json
import re
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
RASTROS = ["conexion", "proceso", "programa", "nota", "registro"]
COLUMNAS_TABLA = ["rastro", "donde_vive", "sobrevive", "motivo", "quedo"]
COLUMNAS = ["orden", "hora", "archivo", "sha256", "salida", "comando"]
CUADERNO = "cuaderno.json"
SI, NO = {"si", "s", "yes", "y"}, {"no", "n"}


class Aviso(Exception):
    """Algo que quien estudia puede arreglar: se muestra sin el detalle del programa."""


def idioma():
    archivo = TRABAJO / "idioma.txt"
    return "en" if archivo.is_file() and archivo.read_text(encoding="utf-8").strip() == "en" else "es"


def t(es, en):
    return en if idioma() == "en" else es


def simple(texto):
    """Sin acentos, sin mayúsculas y con los espacios de a uno."""
    sin = unicodedata.normalize("NFD", texto.lower())
    return " ".join("".join(c for c in sin if unicodedata.category(c) != "Mn").split())


def si_no(valor):
    """True, False o None si no es ninguna de las dos."""
    palabra = simple(valor).strip(" .,;")
    return True if palabra in SI else False if palabra in NO else None


def leer_tabla(ruta):
    """{rastro: fila}. Acepta coma o punto y coma, que es lo que guardan algunas planillas."""
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro {ruta.relative_to(AQUI).as_posix()}. Si no lo hiciste, corré: python3 guardar.py preparar",
                      f"I can't find {ruta.relative_to(AQUI).as_posix()}. If you haven't done it, run: python3 guardar.py preparar en"))
    try:
        texto = ruta.read_text(encoding="utf-8-sig").strip()
    except UnicodeDecodeError:
        raise Aviso(t("tabla.csv no está guardada en UTF-8. Volvé a guardarla con esa opción.", "tabla.csv is not saved as UTF-8. Save it again with that option."))
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or [simple(c) for c in filas[0]] != COLUMNAS_TABLA:
        raise Aviso(t("El primer renglón de tabla.csv tiene que ser: ", "The first line of tabla.csv has to be: ") + ",".join(COLUMNAS_TABLA))
    tabla = {}
    for fila in filas[1:]:
        nombre = simple(fila[0])
        if nombre not in RASTROS:
            raise Aviso(t(f"No conozco el rastro «{fila[0]}». Son: ", f"I don't know the trace “{fila[0]}”. They are: ") + ", ".join(RASTROS))
        if len(fila) != len(COLUMNAS_TABLA):
            raise Aviso(t(f"El renglón de «{nombre}» tiene {len(fila)} columnas y tienen que ser 5. Un texto con comas va entre comillas dobles.",
                          f"The line for “{nombre}” has {len(fila)} columns and there must be 5. A text with commas goes in double quotes."))
        if nombre in tabla:
            raise Aviso(t(f"«{nombre}» está dos veces.", f"“{nombre}” appears twice."))
        tabla[nombre] = {c: v.strip() for c, v in zip(COLUMNAS_TABLA, fila)}
    for nombre in RASTROS:
        if nombre not in tabla:
            raise Aviso(t(f"Falta el renglón de «{nombre}».", f"The line for “{nombre}” is missing."))
    return tabla


def faltas_tabla(tabla):
    """Lo que falta para que la tabla sea una predicción. No dice si la predicción es buena."""
    faltas = []
    for nombre, fila in tabla.items():
        for campo in ("donde_vive", "motivo"):
            if not fila[campo]:
                faltas.append(t(f"{nombre}: falta «{campo}»", f"{nombre}: “{campo}” is missing"))
        if si_no(fila["sobrevive"]) is None:
            faltas.append(t(f"{nombre}: en «sobrevive» va sí o no", f"{nombre}: “sobrevive” takes yes or no"))
    return faltas


def huella(contenido):
    return hashlib.sha256(contenido).hexdigest()


def leer_recoleccion(carpeta):
    ruta = carpeta / "recoleccion.csv"
    if not ruta.is_file():
        return []
    with ruta.open(encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))


def leer_cuaderno(carpeta):
    """(datos del inicio, arranque actual) o None."""
    ruta = carpeta / CUADERNO
    if not ruta.is_file():
        return None
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
        return datos["inicio"], datos["arranque"]
    except (ValueError, KeyError):
        raise Aviso(t(f"{carpeta.name}/{CUADERNO} está dañado. Borralo y pedilo de nuevo.", f"{carpeta.name}/{CUADERNO} is damaged. Delete it and ask for it again."))


def arranque_de(texto):
    """El mismo dato que arranque() de escena.py, a partir de boot_id y de /proc/1/stat."""
    boot, stat = texto.strip().split("\n", 1)
    return boot.strip() + ":" + re.split(r"\)", stat)[-1].split()[19]
