"""La base de la aplicación: una conexión por cada pedido HTTP. No hace falta cambiarlo.
The application's database: one connection for each HTTP request. There's no need to change it.
"""
import sqlite3

import click
from flask import current_app, g


def conexion():
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
        g.base.execute("PRAGMA foreign_keys = ON")
    return g.base


def cerrar(error=None):
    abierta = g.pop("base", None)
    if abierta is not None:
        abierta.close()


@click.command("crear-base")
def crear_base():
    """Crea las tablas que falten. / Creates the tables that are missing."""
    with current_app.open_resource("esquema.sql") as archivo:
        conexion().executescript(archivo.read().decode("utf-8"))
    click.echo("Listo. / Done.")


def registrar(app):
    app.cli.add_command(crear_base)
    app.teardown_appcontext(cerrar)
