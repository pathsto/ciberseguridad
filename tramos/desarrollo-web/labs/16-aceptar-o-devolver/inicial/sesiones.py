"""Quién pide. La cookie lleva un token; la base guarda su hash. / Who is asking.
The cookie carries a token; the database stores its hash."""
import hashlib
import secrets
import time

from flask import request
from werkzeug.security import check_password_hash

import base

COOKIE = "sesion"
DURACION = 8 * 60 * 60  # segundos / seconds


def huella(token):
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def abrir(persona_id):
    """Guarda una sesión nueva y devuelve su token. / Stores a new session and returns its token."""
    token = secrets.token_urlsafe(32)
    base.conexion().execute(
        "INSERT INTO sesiones (hash_token, persona_id, vence_en) VALUES (?, ?, ?)",
        (huella(token), persona_id, int(time.time()) + DURACION),
    )
    base.conexion().commit()
    return token


def entrar(usuario, clave):
    """El token, o None si la cuenta o la contraseña no coinciden. / The token, or None if they don't match."""
    fila = base.conexion().execute("SELECT id, hash_clave FROM personas WHERE usuario = ?", (usuario,)).fetchone()
    if fila is None or not fila["hash_clave"] or not check_password_hash(fila["hash_clave"], clave):
        return None
    return abrir(fila["id"])


def persona():
    """La persona de esta sesión, o None. / This session's person, or None."""
    return base.conexion().execute(
        "SELECT personas.id, nombre, rol FROM sesiones JOIN personas ON personas.id = persona_id"
        " WHERE hash_token = ? AND vence_en > ?",
        (huella(request.cookies.get(COOKIE, "")), int(time.time())),
    ).fetchone()


def cerrar():
    """Borra esta sesión de la base. / Deletes this session from the database."""
    base.conexion().execute("DELETE FROM sesiones WHERE hash_token = ?", (huella(request.cookies.get(COOKIE, "")),))
    base.conexion().commit()
