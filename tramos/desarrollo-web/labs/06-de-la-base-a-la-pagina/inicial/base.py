"""La base de la aplicación: una conexión por cada pedido HTTP."""
import sqlite3

import click
from flask import current_app, g


def conexion():
    """Devuelve la conexión de este pedido. La abre la primera vez."""
    # Parte 2: abrila, preparala, guardala en g y devolvela.
    raise NotImplementedError("falta escribir conexion, en base.py")


def cerrar(error=None):
    """Cierra la conexión de este pedido, si se abrió."""
    # Parte 2.


@click.command("crear-base")
def crear_base():
    """Crea las tablas de esquema.sql."""
    with current_app.open_resource("esquema.sql") as archivo:
        conexion().executescript(archivo.read().decode("utf-8"))
    click.echo("Listo.")


def registrar(app):
    """Le presenta a la aplicación lo que hay en este archivo."""
    app.cli.add_command(crear_base)
    # Parte 2: falta decirle a Flask que llame a cerrar.
