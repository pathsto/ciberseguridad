"""Lo que comparten las pruebas y los programas: una base vacía, cómo cargarla y cómo correr la regla."""
import csv
import os
import sqlite3
from pathlib import Path

LAB = Path(__file__).resolve().parent
TRABAJO = LAB / "trabajo"
DIA = "2026-11-12"

TABLA = """
CREATE TABLE eventos (
    id TEXT PRIMARY KEY NOT NULL,
    hora TEXT NOT NULL,
    hora_llegada TEXT NOT NULL,
    fuente TEXT NOT NULL,
    equipo TEXT NOT NULL,
    actor TEXT,
    en_nombre_de TEXT,
    accion TEXT NOT NULL,
    objeto TEXT,
    resultado TEXT CHECK (resultado IN ('éxito', 'fallo', 'desconocido')),
    origen TEXT,
    original TEXT NOT NULL,
    repite TEXT REFERENCES eventos (id)
)
"""
COLUMNAS = ("id", "hora", "hora_llegada", "fuente", "equipo", "actor", "en_nombre_de",
            "accion", "objeto", "resultado", "origen", "original", "repite")
CASO = ("nombre", "hora", "equipo", "actor", "accion", "objeto", "resultado", "avisa")


class Problema(Exception):
    """Algo que quien estudia puede arreglar. Se muestra sin el resto del error de Python."""


def base_vacia():
    """Una base nueva en memoria, con la tabla eventos y ninguna fila."""
    con = sqlite3.connect(":memory:")
    con.execute(TABLA)
    return con


def agregar(con, **campos):
    """Agrega un evento. Un campo que no se nombra, o que va vacío, queda en NULL."""
    sobran = set(campos) - set(COLUMNAS)
    if sobran:
        raise ValueError(f"la tabla eventos no tiene la columna {', '.join(sorted(sobran))}")
    fila = {columna: campos.get(columna) or None for columna in COLUMNAS}
    fila["hora"] = hora_utc(fila["hora"])
    fila["hora_llegada"] = hora_utc(fila["hora_llegada"]) if fila["hora_llegada"] else fila["hora"]
    fila["original"] = fila["original"] or "evento de prueba"
    marcas = ", ".join(":" + columna for columna in COLUMNAS)
    con.execute(f"INSERT INTO eventos VALUES ({marcas})", fila)


def hora_utc(texto):
    """«14:05:00» es una hora del día de las pruebas; una hora completa queda como está."""
    texto = (texto or "").strip()
    partes = texto.split(":")
    if len(partes) == 3 and all(p.isdigit() and len(p) == 2 for p in partes):
        h, m, s = map(int, partes)
        if h < 24 and m < 60 and s < 60:
            return f"{DIA}T{texto}Z"
    elif len(texto) == 20 and texto[10] == "T" and texto.endswith("Z"):
        return texto
    raise Problema(f"no entiendo la hora «{texto}»: va como 14:05:00")


def leer_regla(archivo=None):
    archivo = Path(archivo or os.environ.get("REGLA") or TRABAJO / "regla.sql")
    try:
        return archivo.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        raise Problema(f"no encuentro {archivo}") from None


def filas(con, sql):
    """Corre la regla y devuelve los nombres de sus columnas y sus filas. No la deja cambiar la base."""
    con.commit()
    con.execute("PRAGMA query_only = ON")
    try:
        cursor = con.execute(sql)
        if cursor.description is None:
            raise Problema("la regla no devuelve filas: tiene que ser una consulta SELECT")
        return [columna[0] for columna in cursor.description], cursor.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as error:
        raise Problema(f"SQLite no pudo correr la regla: {error}") from None
    finally:
        con.execute("PRAGMA query_only = OFF")


def avisos(con, sql=None):
    """Los id de los eventos por los que avisa la regla, en orden y uno por fila."""
    nombres, resultado = filas(con, leer_regla() if sql is None else sql)
    nombres = [nombre.lower().split(".")[-1] for nombre in nombres]
    if "id" not in nombres:
        raise Problema("la regla tiene que devolver una columna que se llame id")
    lugar = nombres.index("id")
    return sorted(str(fila[lugar]) for fila in resultado)


def leer_casos(archivo=None):
    """Los casos de casos.csv: una lista de diccionarios, con avisa en True o False."""
    archivo = Path(archivo or TRABAJO / "casos.csv")
    try:
        texto = archivo.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        raise Problema(f"no encuentro {archivo}") from None
    renglones = [r for r in texto.splitlines() if r.strip(" ,;\t") and not r.lstrip().startswith("#")]
    if not renglones:
        raise Problema("casos.csv está vacío")
    separador = ";" if renglones[0].count(";") > renglones[0].count(",") else ","
    tabla = [[celda.strip() for celda in r] for r in csv.reader(renglones, delimiter=separador)]
    if tuple(tabla[0]) != CASO:
        raise Problema("el primer renglón de casos.csv tiene que ser: " + ",".join(CASO))
    casos = []
    for celdas in tabla[1:]:
        nombre = celdas[0] or "sin nombre"
        if len(celdas) != len(CASO):
            raise Problema(f"«{nombre}» tiene {len(celdas)} datos y van {len(CASO)}: contá las comas")
        caso = dict(zip(CASO, celdas))
        respuesta = caso["avisa"].lower()
        if respuesta not in ("sí", "si", "yes", "no"):
            raise Problema(f"«{nombre}»: en avisa va sí o no")
        caso["avisa"] = respuesta != "no"
        for campo in ("accion", "equipo"):
            if not caso[campo]:
                raise Problema(f"«{nombre}»: falta {campo}")
        if caso["resultado"] not in ("éxito", "fallo", "desconocido", ""):
            raise Problema(f"«{nombre}»: resultado va con éxito, fallo o desconocido")
        try:
            caso["hora"] = hora_utc(caso["hora"])
        except Problema as error:
            raise Problema(f"«{nombre}»: {error}") from None
        casos.append(caso)
    return casos


def cargar_dia():
    con = base_vacia()
    with open(LAB / "datos" / "dia.csv", encoding="utf-8", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            agregar(con, **fila)
    return con
