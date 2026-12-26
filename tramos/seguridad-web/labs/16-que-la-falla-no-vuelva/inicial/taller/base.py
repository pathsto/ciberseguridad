"""La base: una conexión por pedido HTTP y los datos inventados del principio."""
import sqlite3
from pathlib import Path

from flask import current_app, g

CUENTAS = [(1, "ana", "cliente"), (2, "bruno", "cliente"), (3, "tomas", "tecnico"),
           (4, "carla", "coordinacion"), (5, "teo", "tecnico")]

# Las reparaciones 1 y 3 son de Ana; la 2, de Bruno. Tomás repara la 1 y la 2.
REPARACIONES = [
    (1, 1, 3, "pantalla", "Vidrio partido", "Rivas", "2027-03-15", 45000, "en curso"),
    (2, 2, 3, "revision", "Se apaga sola", "Molina", "2027-03-12", 8000, "en curso"),
    (3, 1, None, "bateria", "No carga", "Rivas", "2027-03-18", 30000, "recibida"),
]
FACTURAS = [(1, 45000), (2, 8000)]


def conectar(ruta):
    con = sqlite3.connect(ruta)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def abierta():
    if "con" not in g:
        g.con = conectar(current_app.config["BASE"])
    return g.con


def cerrar(_error=None):
    con = g.pop("con", None)
    if con is not None:
        con.close()


def crear(ruta):
    """Arma una base nueva. Las cuentas empiezan sin clave: así, nadie entra por la página."""
    con = conectar(ruta)
    con.executescript((Path(__file__).parent / "esquema.sql").read_text(encoding="utf-8"))
    con.executemany("INSERT INTO cuentas (id, nombre, rol) VALUES (?, ?, ?)", CUENTAS)
    con.executemany(
        "INSERT INTO reparaciones (id, cliente_id, tecnico_id, tipo, titulo, apellido, fecha, costo, estado)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", REPARACIONES)
    con.executemany("INSERT INTO facturas (reparacion_id, total) VALUES (?, ?)", FACTURAS)
    con.commit()
    con.close()
