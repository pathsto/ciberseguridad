"""Quién pide: la cookie de una persona o el token de un programa.
Who is asking: a person's cookie or a program's token."""
import hashlib
import secrets
import time

from flask import request
from werkzeug.security import check_password_hash

from base import abrir

COOKIE = "sesion"
DURACION = 8 * 60 * 60  # segundos / seconds


def huella(token):
    """Lo que se guarda en la base en lugar del token. / What the database stores instead of the token."""
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def abrir_sesion(usuario, clave):
    """El token de una sesión nueva, o None. / The token of a new session, or None."""
    base = abrir()
    persona = base.execute("SELECT * FROM personas WHERE usuario = ?", (usuario,)).fetchone()
    if persona is None or not persona["hash_clave"] or not check_password_hash(persona["hash_clave"], clave):
        return None
    token = secrets.token_urlsafe(32)
    base.execute("INSERT INTO sesiones (hash_token, persona_id, vence_en) VALUES (?, ?, ?)",
                 (huella(token), persona["id"], int(time.time()) + DURACION))
    base.commit()
    return token


def cerrar_sesion():
    base = abrir()
    base.execute("DELETE FROM sesiones WHERE hash_token = ?", (huella(request.cookies.get(COOKIE, "")),))
    base.commit()


def persona_de_la_sesion():
    """La persona de la cookie, o None. / The person behind the cookie, or None."""
    return abrir().execute(
        "SELECT personas.* FROM sesiones JOIN personas ON personas.id = sesiones.persona_id"
        " WHERE hash_token = ? AND vence_en > ?",
        (huella(request.cookies.get(COOKIE, "")), int(time.time())),
    ).fetchone()


def quien_pide():
    """En la API: si llega Authorization, decide el token; si no, la cookie.
    In the API: if Authorization arrives, the token decides; if not, the cookie."""
    if "Authorization" not in request.headers:
        return persona_de_la_sesion()
    tipo, _, token = request.headers["Authorization"].partition(" ")
    if tipo.lower() != "bearer":
        return None
    return abrir().execute(
        "SELECT personas.* FROM tokens JOIN personas ON personas.id = tokens.persona_id WHERE hash_token = ?",
        (huella(token.strip()),),
    ).fetchone()
