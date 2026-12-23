"""Una conexión a la base por pedido HTTP."""
from flask import current_app, g

from .datos import conectar


def abierta():
    if "con" not in g:
        g.con = conectar(current_app.config["BASE"])
    return g.con


def cerrar(_error=None):
    con = g.pop("con", None)
    if con is not None:
        con.close()
