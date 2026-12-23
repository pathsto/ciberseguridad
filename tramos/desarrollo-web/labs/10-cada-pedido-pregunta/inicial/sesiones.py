"""Quién hace el pedido. Ya está hecho: no hace falta cambiarlo.
Who is making the request. It's already done: no need to change it.

La cookie lleva un token al azar; la base guarda su SHA-256, de quién es y cuándo vence.
The cookie carries a random token; the database stores its SHA-256, whose it is and when it expires."""
import hashlib
import secrets
from datetime import datetime, timedelta, timezone

from flask import abort, g, redirect, request

import base

COOKIE = "sesion"


def huella(token):
    return hashlib.sha256(token.encode()).hexdigest()


def ahora():
    return datetime.now(timezone.utc)


def abrir(persona_id):
    """Guarda una sesión nueva y devuelve su token. / Stores a new session and returns its token."""
    token = secrets.token_urlsafe(32)
    base.guardar("INSERT INTO sesiones (hash_token, persona_id, vence_en) VALUES (?, ?, ?)",
                 (huella(token), persona_id, (ahora() + timedelta(hours=8)).isoformat()))
    return token


def cerrar():
    base.guardar("DELETE FROM sesiones WHERE hash_token = ?", (huella(request.cookies.get(COOKIE, "")),))


def persona_actual():
    """La persona de este pedido, o None si no entró.
    The person behind this request, or None if they haven't signed in."""
    if "persona" not in g:
        encontradas = base.filas(
            "SELECT personas.id, usuario, nombre, rol FROM sesiones"
            " JOIN personas ON personas.id = persona_id WHERE hash_token = ? AND vence_en > ?",
            (huella(request.cookies.get(COOKIE, "")), ahora().isoformat()))
        g.persona = encontradas[0] if encontradas else None
    return g.persona


def con_sesion():
    """La persona de este pedido. Si no entró, corta y manda a /entrar.
    The person behind this request. If they haven't signed in, it stops and sends them to /entrar."""
    if persona_actual() is None:
        abort(redirect("/entrar", 303))
    return persona_actual()
