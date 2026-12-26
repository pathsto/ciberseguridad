"""La base de datos. / The database."""
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import current_app, g

ESQUEMA = Path(__file__).with_name("esquema.sql")


def crear_tablas(ruta):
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


def listar_arreglos():
    return abrir().execute("SELECT * FROM arreglos ORDER BY id DESC").fetchall()


def buscar_arreglo(numero):
    """El arreglo, o None si no está. / The repair, or None if it isn't there."""
    return abrir().execute("SELECT * FROM arreglos WHERE id = ?", (numero,)).fetchone()


def guardar_arreglo(datos, persona):
    """Guarda un arreglo ya revisado y devuelve su número. / Stores a checked repair, returns its number."""
    base = abrir()
    numero = base.execute(
        "INSERT INTO arreglos (titulo, detalle, sector, creado_por) VALUES (?, ?, ?, ?)",
        (datos["titulo"], datos["detalle"], datos["sector"], persona["id"]),
    ).lastrowid
    base.commit()
    return numero
