"""La base: una conexión por pedido HTTP y los datos inventados del principio."""
import sqlite3
from pathlib import Path

from flask import current_app, g

CUENTAS = [(1, "ana", "cliente"), (2, "bruno", "cliente"),
           (3, "tomas", "tecnico"), (4, "carla", "coordinacion")]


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


def crear(ruta, claves=None):
    """Arma una base nueva. claves lleva el hash de la contraseña de cada cuenta; sin él, no entra."""
    claves = claves or {}
    con = conectar(ruta)
    con.executescript((Path(__file__).parent / "esquema.sql").read_text(encoding="utf-8"))
    con.executemany("INSERT INTO cuentas (id, nombre, rol, clave) VALUES (?, ?, ?, ?)",
                    [(*cuenta, claves.get(cuenta[1])) for cuenta in CUENTAS])
    con.executemany(
        "INSERT INTO reparaciones"
        " (id, cliente_id, tecnico_id, tipo, titulo, equipo, apellido, foto, costo)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [(1, 1, 3, "pantalla", "Vidrio partido", "Teléfono azul", "Rivas",
          "https://fotos.example/vidrio.jpg", 45000),
         (2, 2, None, "revision", "Se apaga sola", "Consola", "De la Fuente", None, 8000)])
    con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (1, 1, ?)",
                ("¿Está lista?",))
    con.commit()
    con.close()
