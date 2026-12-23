"""La base: una conexión por cada pedido HTTP. No hace falta cambiarlo.
The database: one connection for each HTTP request. No need to change it."""
import sqlite3
from pathlib import Path

from flask import current_app, g


def conexion():
    if "conexion" not in g:
        # mode=rw: si falta el archivo, falla en vez de crear uno vacío.
        # mode=rw: if the file is missing, it fails instead of creating an empty one.
        g.conexion = sqlite3.connect(Path(current_app.config["DATABASE"]).as_uri() + "?mode=rw", uri=True)
        g.conexion.row_factory = sqlite3.Row
        g.conexion.execute("PRAGMA foreign_keys = ON")
    return g.conexion


def cerrar(error=None):
    abierta = g.pop("conexion", None)
    if abierta is not None:
        abierta.close()


def filas(consulta, valores=()):
    """El resultado de una consulta, como una lista de diccionarios.
    The result of a query, as a list of dictionaries."""
    return [dict(fila) for fila in conexion().execute(consulta, valores)]


def guardar(consulta, valores):
    """Ejecuta un cambio y lo confirma. / Runs a change and commits it."""
    with conexion() as con:
        return con.execute(consulta, valores)
