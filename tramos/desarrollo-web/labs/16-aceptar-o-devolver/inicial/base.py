"""La conexión, las consultas y los dos comandos. / The connection, the queries and the two commands."""
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path

import click
from flask import current_app, g
from werkzeug.security import generate_password_hash

import migrar

ESQUEMA = Path(__file__).with_name("esquema.sql")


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


def listar():
    return conexion().execute("SELECT * FROM arreglos ORDER BY creado_en DESC, id DESC").fetchall()


def buscar(numero):
    return conexion().execute("SELECT * FROM arreglos WHERE id = ?", (numero,)).fetchone()


def guardar(datos, persona_id):
    conexion().execute(
        "INSERT INTO arreglos (titulo, detalle, sector, creado_por) VALUES (?, ?, ?, ?)",
        (datos["titulo"], datos["detalle"], datos["sector"], persona_id),
    )
    conexion().commit()


def cambiar_estado(numero, estado):
    conexion().execute("UPDATE arreglos SET estado = ? WHERE id = ?", (estado, numero))
    conexion().commit()


def crear(ruta):
    """Arma una base nueva: las tablas de esquema.sql y después todas las migraciones.
    Builds a new database: the tables in esquema.sql and then every migration."""
    with closing(sqlite3.connect(ruta)) as con:
        con.executescript(ESQUEMA.read_text(encoding="utf-8"))
    migrar.migrar(ruta, copiar=False)


@click.command("crear-base")
def crear_base():
    """Crea la base, con cuentas y arreglos inventados. / Creates the database, with made-up data."""
    ruta = Path(current_app.config["DATABASE"])
    if ruta.exists() and ruta.stat().st_size:
        raise click.ClickException(f"{ruta.name}: ya existe y no se toca / already exists, left as it is")
    crear(ruta)
    cuentas = [(1, "vera", "Vera", "vive"), (2, "omar", "Omar", "vive"), (3, "taller", "Taller", "mantenimiento")]
    with closing(sqlite3.connect(ruta)) as con:
        for numero, usuario, nombre, rol in cuentas:
            clave = secrets.token_urlsafe(9)
            con.execute(
                "INSERT INTO personas (id, usuario, nombre, contacto, rol, hash_clave) VALUES (?, ?, ?, ?, ?, ?)",
                (numero, usuario, nombre, f"{usuario}@example.org", rol, generate_password_hash(clave)),
            )
            click.echo(f"{usuario:<7} {clave}")
        con.executemany(
            "INSERT INTO arreglos (titulo, detalle, sector, estado, creado_por, creado_en) VALUES (?, ?, ?, ?, ?, ?)",
            [
                ("Luz quemada en la escalera", "Entre el primer piso y el segundo.", "Escalera", "cerrado", 1,
                 "2026-11-30 09:10:00"),
                ("Canilla que gotea", "La del fondo.", "Patio", "nuevo", 2, "2026-12-02 18:25:00"),
                ("Baldosa floja", "", "Terraza", "en_curso", 1, "2026-12-05 11:40:00"),
            ],
        )
        con.commit()


@click.command("migrar")
def correr_migraciones():
    """Aplica las migraciones que faltan. / Applies the pending migrations."""
    ruta = Path(current_app.config["DATABASE"])
    if not ruta.exists():
        raise click.ClickException(f"{ruta.name}: no existe / doesn't exist")
    click.echo(migrar.migrar(ruta))


def registrar(app):
    app.cli.add_command(crear_base)
    app.cli.add_command(correr_migraciones)
    app.teardown_appcontext(cerrar)
