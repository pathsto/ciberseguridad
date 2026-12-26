"""Quién hace el pedido. / Who is making the request.

La cookie lleva un token al azar; la base guarda su SHA-256, de quién es y cuándo vence.
The cookie carries a random token; the database stores its SHA-256, whose it is and when it expires."""
import hashlib
import secrets
from datetime import datetime, timedelta, timezone

from flask import abort, redirect, request

import base

COOKIE = "sesion"
MINUTOS = 480  # Parte 2: está fijo. / Part 2: it's fixed.


def huella(token):
    return hashlib.sha256(token.encode()).hexdigest()


def ahora():
    return datetime.now(timezone.utc)


def abrir(persona_id):
    """Guarda una sesión nueva y devuelve su token. / Stores a new session and returns its token."""
    token = secrets.token_urlsafe(32)
    vence = ahora() + timedelta(minutes=MINUTOS)
    base.guardar("INSERT INTO sesiones (hash_token, persona_id, vence_en) VALUES (?, ?, ?)",
                 (huella(token), persona_id, vence.isoformat()))
    return token


def cerrar():
    base.guardar("DELETE FROM sesiones WHERE hash_token = ?", (huella(request.cookies.get(COOKIE, "")),))


def con_sesion():
    """La persona de este pedido. Si no entró, corta y manda a /entrar.
    The person behind this request. If they haven't signed in, it stops and sends them to /entrar."""
    encontradas = base.filas(
        "SELECT personas.id, usuario, nombre, rol FROM sesiones"
        " JOIN personas ON personas.id = persona_id WHERE hash_token = ? AND vence_en > ?",
        (huella(request.cookies.get(COOKIE, "")), ahora().isoformat()))
    if not encontradas:
        abort(redirect("/entrar", 303))
    return encontradas[0]
