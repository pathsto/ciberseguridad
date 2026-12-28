"""Lo que usan fechas.py y revisar.py: dónde está cada archivo, cómo se lee y cómo se miran las cuatro fechas."""
import csv
import io
import os
import re
import subprocess
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
FECHAS = ("contenido", "metadatos", "acceso", "nacimiento")
FECHAS_EN = ("content", "metadata", "access", "birth")
OPERACIONES = ("crear", "agregar", "leer", "leer-otra-vez", "permisos", "renombrar", "cp", "cp-p", "tar", "touch")
COLUMNAS_PREDICCION = ("operacion", *FECHAS)
COLUMNAS_OBSERVADO = (*COLUMNAS_PREDICCION, "nota")
COLUMNAS_FICHAS = ("ficha", "posibles", "descartadas", "otro_dato")
COLUMNAS_BITACORA = ("numero", "hora_hecho", "hora_anotado", "quien", "tipo", "que", "motivo", "evidencia", "corrige")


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


def leer(nombre):
    ruta = TRABAJO / nombre
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro trabajo/{nombre}. Lo crea: python3 fechas.py preparar", f"I can't find trabajo/{nombre}. It is created by: python3 fechas.py preparar en"))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{nombre} no está guardado en UTF-8. Volvé a guardarlo con esa opción.", f"{nombre} is not saved as UTF-8. Save it again with that option."))


def filas_csv(nombre, columnas):
    """Acepta coma o punto y coma, que es lo que guardan algunas planillas."""
    texto = leer(nombre).strip()
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or tuple(simple(c) for c in filas[0]) != tuple(columnas):
        raise Aviso(t(f"El primer renglón de {nombre} tiene que ser: ", f"The first line of {nombre} has to be: ") + ",".join(columnas))
    for i, fila in enumerate(filas[1:], 2):
        if len(fila) != len(columnas):
            raise Aviso(t(f"El renglón {i} de {nombre} tiene {len(fila)} columnas y tienen que ser {len(columnas)}. Si un texto lleva comas, va entre comillas dobles.",
                          f"Line {i} of {nombre} has {len(fila)} columns and there must be {len(columnas)}. If a text has commas, it goes in double quotes."))
    return [dict(zip(columnas, (c.strip() for c in fila))) for fila in filas[1:]]


def hora(valor):
    """2027-10-05T14:00:00Z, con o sin segundos. Si no es eso, None."""
    partes = re.fullmatch(r"(\d{4}-\d\d-\d\d)[T ](\d\d:\d\d)(:\d\d)?Z", valor.strip())
    try:
        return datetime.strptime(f"{partes[1]} {partes[2]}{partes[3] or ':00'}", "%Y-%m-%d %H:%M:%S") if partes else None
    except ValueError:
        return None


def nacimiento(ruta, datos):
    """La fecha de nacimiento en segundos, o None si el sistema no la dice. En Linux la sabe stat, y no Python."""
    if hasattr(datos, "st_birthtime"):
        return datos.st_birthtime
    try:
        r = subprocess.run(["stat", "-c", "%W", str(ruta)], capture_output=True, text=True, env={**os.environ, "LC_ALL": "C"})
    except OSError:
        return None
    valor = r.stdout.strip()
    return float(valor) if r.returncode == 0 and re.fullmatch(r"\d+", valor) and int(valor) else None


def cuatro_fechas(ruta):
    """Las cuatro fechas, en segundos desde 1970."""
    datos = os.stat(ruta)
    return dict(zip(FECHAS, (datos.st_mtime, datos.st_ctime, datos.st_atime, nacimiento(ruta, datos))))


def en_utc(segundos):
    return "-" if segundos is None else datetime.fromtimestamp(int(segundos // 1), timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
