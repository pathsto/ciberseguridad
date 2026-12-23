"""The application's database: one connection for each HTTP request."""
import sqlite3

import click
from flask import current_app, g


def conexion():
    """Returns this request's connection. Opens it the first time."""
    # Part 2: open it, set it up, store it in g and return it.
    raise NotImplementedError("conexion, in base.py, isn't written yet")


def cerrar(error=None):
    """Closes this request's connection, if it was opened."""
    # Part 2.


@click.command("crear-base")
def crear_base():
    """Creates the tables in esquema.sql."""
    with current_app.open_resource("esquema.sql") as archivo:
        conexion().executescript(archivo.read().decode("utf-8"))
    click.echo("Listo.")


def registrar(app):
    """Introduces what is in this file to the application."""
    app.cli.add_command(crear_base)
    # Part 2: Flask still has to be told to call cerrar.
