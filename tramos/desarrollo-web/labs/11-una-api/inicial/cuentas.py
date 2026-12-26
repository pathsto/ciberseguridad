"""Quién pide: la sesión de la página y el token del programa.
Who is asking: the page's session and the program's token."""
import hashlib
import secrets
import time

from flask import request
from werkzeug.security import check_password_hash

from base import conexion

COOKIE = "sesion"
DURACION = 8 * 60 * 60  # segundos / seconds


def huella(token):
    """Lo que se guarda en la base en lugar del token. / What the database stores instead of the token."""
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def abrir_sesion(usuario, clave):
    """El token de una sesión nueva, o None si la cuenta o la contraseña no coinciden."""
    base = conexion()
    persona = base.execute("SELECT * FROM personas WHERE usuario = ?", (usuario,)).fetchone()
    if persona is None or not persona["hash_clave"] or not check_password_hash(persona["hash_clave"], clave):
        return None
    token = secrets.token_urlsafe(32)
    base.execute("INSERT INTO sesiones (hash_token, persona_id, vence_en) VALUES (?, ?, ?)",
                 (huella(token), persona["id"], int(time.time()) + DURACION))
    base.commit()
    return token


def cerrar_sesion():
    base = conexion()
    base.execute("DELETE FROM sesiones WHERE hash_token = ?", (huella(request.cookies.get(COOKIE, "")),))
    base.commit()


def persona_de_la_sesion():
    """La persona de la cookie, o None. / The person behind the cookie, or None."""
    return conexion().execute(
        "SELECT personas.* FROM sesiones JOIN personas ON personas.id = sesiones.persona_id"
        " WHERE hash_token = ? AND vence_en > ?",
        (huella(request.cookies.get(COOKIE, "")), int(time.time())),
    ).fetchone()


def persona_del_token(token):
    """La cuenta dueña de ese token, o None. / The account that owns that token, or None."""
    # Parte 3: buscala en la tabla tokens. / Part 3: look it up in the tokens table.
    return None


def quien_pide():
    """Quién hace este pedido a la API, o None. / Who is making this API request, or None."""
    # Parte 3: si el pedido trae Authorization, decide el token; si no, la cookie.
    # Part 3: if the request carries Authorization, the token decides; if not, the cookie.
    return persona_de_la_sesion()
