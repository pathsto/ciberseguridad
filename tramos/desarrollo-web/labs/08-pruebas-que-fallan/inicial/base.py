"""La base de datos de la aplicación. / The application's database."""
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import current_app, g

ESQUEMA = Path(__file__).with_name("esquema.sql")


def crear_base(ruta):
    """Crea las tablas en ese archivo, sin arreglos. / Creates the tables, with no repairs."""
    with closing(sqlite3.connect(ruta)) as base:
        base.executescript(ESQUEMA.read_text(encoding="utf-8"))


def abrir():
    """Una conexión por pedido HTTP. / One connection per HTTP request."""
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["BASE"])
        g.base.row_factory = sqlite3.Row
        g.base.execute("PRAGMA foreign_keys = ON")
    return g.base


def cerrar(error=None):
    base = g.pop("base", None)
    if base is not None:
        base.close()
