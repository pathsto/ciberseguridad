"""Las cuentas: crearlas desde la terminal y comprobar una contraseña."""
import secrets
import sqlite3

import click
from werkzeug.security import check_password_hash, generate_password_hash

from base import conexion

# El hash de una contraseña que nadie conoce. comprobar() lo usa cuando la cuenta no
# existe, para hacer la misma cuenta que cuando existe y tardar parecido.
DE_NADIE = generate_password_hash(secrets.token_urlsafe())


@click.command("crear-cuenta")
@click.argument("usuario")
@click.argument("nombre")
@click.option("--rol", type=click.Choice(["vive", "mantenimiento"]), default="vive")
def crear_cuenta(usuario, nombre, rol):
    """Crea una cuenta. Pide la contraseña dos veces, sin mostrarla."""
    clave = click.prompt("Contraseña", hide_input=True, confirmation_prompt=True)
    # Parte 2: guardá la persona con el hash de la contraseña, y nunca la contraseña.
    raise NotImplementedError("falta terminar crear_cuenta, en cuentas.py")


def comprobar(usuario, clave):
    """Devuelve la persona si la cuenta existe y la contraseña es la suya. Si no, None."""
    fila = conexion().execute(
        "SELECT id, nombre, hash_clave FROM personas WHERE usuario = ?", (usuario,)
    ).fetchone()
    puede_entrar = fila is not None and fila["hash_clave"] is not None
    coincide = check_password_hash(fila["hash_clave"] if puede_entrar else DE_NADIE, clave)
    return fila if puede_entrar and coincide else None


def registrar(app):
    app.cli.add_command(crear_cuenta)
