"""Lo que comparten investigar.py y revisar.py: leer el archivo de consultas y correr una."""
import csv
import re
import sqlite3
from pathlib import Path

BASES = {"1": "semana.db", "2": "semana.db", "3": "otra.db"}
CAMPOS = ["pregunta", "espero", "fuente", "equipos", "desde", "hasta", "senales"]


class Falta(Exception):
    """Algo que quien estudia tiene que mirar."""


def leer(ruta):
    """{«C1»: {campos..., «sql»: texto}}. Cada consulta empieza con un renglón «-- C1»."""
    consultas, actual, clave = {}, None, None
    try:
        renglones = Path(ruta).read_text(encoding="utf-8-sig").splitlines()
    except OSError as error:
        raise Falta(f"no encuentro {ruta}. Empezá con: bash preparar.sh") from error
    for renglon in renglones:
        if not renglon.lstrip().startswith("--"):
            clave = None
            if actual is not None:
                actual["sql"] += renglon + "\n"
            continue
        texto = renglon.lstrip().lstrip("-").strip()
        if re.fullmatch(r"[Cc]\d+\W*", texto):
            nombre = "C" + str(int(re.search(r"\d+", texto)[0]))
            if nombre in consultas:
                raise Falta(f"hay dos consultas con el nombre {nombre}")
            actual, clave = consultas.setdefault(nombre, {"sql": ""}), None
            continue
        if actual is None:
            continue
        m = re.match(r"(\w+)\s*:\s*(.*)", texto)
        nombre = m[1].lower().replace("ñ", "n") if m else ""
        if nombre in CAMPOS:
            clave = nombre
            actual[clave] = m[2].strip()
        elif clave and texto:
            actual[clave] = f"{actual[clave]} {texto}".strip()
    for c in consultas.values():
        c["sql"] = c["sql"].strip()
    return consultas


def abrir(base):
    """La base, solo para leer."""
    if not Path(base).is_file():
        raise Falta(f"no encuentro {base}. Empezá con: bash preparar.sh")
    return sqlite3.connect(Path(base).resolve().as_uri() + "?mode=ro", uri=True)


def correr(con, sql):
    """(columnas, filas) de una sola consulta."""
    if not sql:
        raise Falta("está vacía: escribila debajo de los renglones con «--»")
    pasos = [0]

    def cortar():
        pasos[0] += 1
        return pasos[0] > 2000

    con.set_progress_handler(cortar, 100000)
    try:
        cursor = con.execute(sql)
        if cursor.description is None:
            raise Falta("eso no es una consulta que muestre filas")
        return [c[0].lower() for c in cursor.description], cursor.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as error:
        raise Falta(f"SQLite no pudo con la consulta: {error}") from error


def una_linea(sql):
    return " ".join(sql.split())


def bitacora(carpeta):
    """Lo anotado, en orden: hora, consulta, filas y sql."""
    ruta = Path(carpeta) / "bitacora.csv"
    if not ruta.is_file():
        return []
    with open(ruta, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
