"""The accounts: creating them from the terminal and checking a password."""
import secrets
import sqlite3

import click
from werkzeug.security import check_password_hash, generate_password_hash

from base import conexion

# The hash of a password nobody knows. comprobar() uses it when the account doesn't
# exist, to do the same work as when it does and take a similar time.
DE_NADIE = generate_password_hash(secrets.token_urlsafe())


@click.command("crear-cuenta")
@click.argument("usuario")
@click.argument("nombre")
@click.option("--rol", type=click.Choice(["vive", "mantenimiento"]), default="vive")
def crear_cuenta(usuario, nombre, rol):
    """Creates an account. Asks for the password twice, without showing it."""
    clave = click.prompt("Contraseña", hide_input=True, confirmation_prompt=True)
    # Part 2: store the person with the password's hash, and never the password.
    raise NotImplementedError("crear_cuenta, in cuentas.py, isn't finished yet")


def comprobar(usuario, clave):
    """Returns the person if the account exists and the password is theirs. If not, None."""
    fila = conexion().execute(
        "SELECT id, nombre, hash_clave FROM personas WHERE usuario = ?", (usuario,)
    ).fetchone()
    puede_entrar = fila is not None and fila["hash_clave"] is not None
    coincide = check_password_hash(fila["hash_clave"] if puede_entrar else DE_NADIE, clave)
    return fila if puede_entrar and coincide else None


def registrar(app):
    app.cli.add_command(crear_cuenta)
