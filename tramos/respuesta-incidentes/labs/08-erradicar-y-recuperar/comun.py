"""Lo que usan equipo.py, base.py y revisar.py: dónde está cada archivo y cómo se lee."""
import csv
import io
import re
import unicodedata
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"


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


def leer(ruta):
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro {ruta.name}. Si todavía no preparaste la práctica, corré: python3 equipo.py preparar",
                      f"I can't find {ruta.name}. If you haven't prepared the practice yet, run: python3 equipo.py preparar en"))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{ruta.name} no está guardado en UTF-8. Volvé a guardarlo con esa opción.", f"{ruta.name} is not saved as UTF-8. Save it again with that option."))


def filas_csv(nombre, columnas):
    """Acepta coma o punto y coma, que es lo que guardan algunas planillas."""
    texto = leer(TRABAJO / nombre).strip()
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    cabeza = tuple(simple(c) for c in filas[0]) if filas else ()
    if cabeza not in columnas:
        raise Aviso(t(f"El primer renglón de {nombre} tiene que ser: ", f"The first line of {nombre} has to be: ") + ",".join(columnas[-1 if idioma() == "en" else 0]))
    for i, fila in enumerate(filas[1:], 2):
        if len(fila) != len(cabeza):
            raise Aviso(t(f"El renglón {i} de {nombre} tiene {len(fila)} columnas y tienen que ser {len(cabeza)}. Si un texto lleva comas, va entre comillas dobles.",
                          f"Line {i} of {nombre} has {len(fila)} columns and there must be {len(cabeza)}. If a text has commas, it goes in double quotes."))
    return [dict(zip(columnas[0], (c.strip() for c in fila))) for fila in filas[1:]]


def leer_campos(nombre, campos):
    """Un archivo de renglones «campo: texto». El texto puede seguir en los renglones de abajo."""
    claves = {n: es for es, en in campos for n in (es, en)}
    valores, actual = {es: "" for es, _ in campos}, None
    for renglon in leer(TRABAJO / nombre).splitlines():
        clave, dos_puntos, valor = renglon.partition(":")
        if dos_puntos and simple(clave) in claves:
            actual = claves[simple(clave)]
            valores[actual] = valor.strip()
        elif actual:
            valores[actual] = f"{valores[actual]} {renglon.strip()}".strip()
        elif renglon.strip():
            raise Aviso(t(f"{nombre}: este renglón está antes del primer campo: {renglon}", f"{nombre}: this line comes before the first field: {renglon}"))
    return valores


def hora(valor):
    """2027-08-18T14:00:00Z, con o sin segundos. Si no es eso, None."""
    partes = re.fullmatch(r"(\d{4}-\d\d-\d\d)[T ](\d\d:\d\d)(:\d\d)?Z", valor.strip())
    try:
        return datetime.strptime(f"{partes[1]} {partes[2]}", "%Y-%m-%d %H:%M") if partes else None
    except ValueError:
        return None
