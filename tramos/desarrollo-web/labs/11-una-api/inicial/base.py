"""La base de datos. La usan las páginas y la API. / The database. Pages and API both use it."""
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import current_app, g

ESQUEMA = Path(__file__).with_name("esquema.sql")

# Trae también quién lo cargó y cómo ubicarlo: la página se lo muestra a mantenimiento.
# It also brings who added it and how to reach them: the page shows that to maintenance.
CONSULTA = """
    SELECT arreglos.id, titulo, detalle, sector, estado, creado_por, creado_en, nombre, contacto
    FROM arreglos JOIN personas ON personas.id = arreglos.creado_por
"""


def crear_tablas(ruta):
    with closing(sqlite3.connect(ruta)) as base:
        base.executescript(ESQUEMA.read_text(encoding="utf-8"))


def conexion():
    """Una conexión por pedido HTTP. / One connection per HTTP request."""
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
        g.base.execute("PRAGMA foreign_keys = ON")
    return g.base


def cerrar(error=None):
    base = g.pop("base", None)
    if base is not None:
        base.close()


def listar_arreglos():
    return conexion().execute(CONSULTA + " ORDER BY arreglos.id DESC").fetchall()


def buscar_arreglo(numero):
    """El arreglo, o None si no está. / The repair, or None if it isn't there."""
    return conexion().execute(CONSULTA + " WHERE arreglos.id = ?", (numero,)).fetchone()


def guardar_arreglo(datos, persona):
    """Guarda un arreglo ya revisado y devuelve su número. / Stores a checked repair, returns its number."""
    base = conexion()
    numero = base.execute(
        "INSERT INTO arreglos (titulo, detalle, sector, creado_por) VALUES (?, ?, ?, ?)",
        (datos["titulo"], datos["detalle"], datos["sector"], persona["id"]),
    ).lastrowid
    base.commit()
    return numero


def cambiar_estado(numero, estado):
    base = conexion()
    base.execute("UPDATE arreglos SET estado = ? WHERE id = ?", (estado, numero))
    base.commit()
