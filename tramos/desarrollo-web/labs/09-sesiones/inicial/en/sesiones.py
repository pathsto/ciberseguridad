"""The sessions. The token travels in the cookie; its hash stays in the database."""
import hashlib
import secrets
from datetime import datetime, timedelta, timezone

from base import conexion


def hash_de(token):
    """The token's SHA-256, written with 64 letters and numbers."""
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def momento(minutos=0):
    """The UTC time that many minutes from now, as text: 2027-04-05 13:30:00."""
    cuando = datetime.now(timezone.utc) + timedelta(minutes=minutos)
    return cuando.strftime("%Y-%m-%d %H:%M:%S")


def abrir(persona_id, minutos):
    """Stores a new session, which expires in that many minutes, and returns its token."""
    # Part 3.
    raise NotImplementedError("abrir, in sesiones.py, isn't written yet")


def quien(token):
    """Returns that session's person: id, usuario, nombre and rol. If it isn't valid, None."""
    # Part 4. If the request doesn't bring the cookie, token is None.
    raise NotImplementedError("quien, in sesiones.py, isn't written yet")


def cerrar(token):
    """Deletes that session, and no other. If there's nothing to delete, it doesn't complain."""
    # Part 4.
    raise NotImplementedError("cerrar, in sesiones.py, isn't written yet")
