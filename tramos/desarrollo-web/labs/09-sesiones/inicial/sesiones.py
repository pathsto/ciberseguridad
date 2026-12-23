"""Las sesiones. En la cookie viaja el token; en la base queda su hash."""
import hashlib
import secrets
from datetime import datetime, timedelta, timezone

from base import conexion


def hash_de(token):
    """El SHA-256 del token, escrito con 64 letras y números."""
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def momento(minutos=0):
    """La hora UTC dentro de esos minutos, como texto: 2027-04-05 13:30:00."""
    cuando = datetime.now(timezone.utc) + timedelta(minutes=minutos)
    return cuando.strftime("%Y-%m-%d %H:%M:%S")


def abrir(persona_id, minutos):
    """Guarda una sesión nueva, que vence dentro de esos minutos, y devuelve su token."""
    # Parte 3.
    raise NotImplementedError("falta escribir abrir, en sesiones.py")


def quien(token):
    """Devuelve la persona de esa sesión: id, usuario, nombre y rol. Si no vale, None."""
    # Parte 4. Si el pedido no trae la cookie, token es None.
    raise NotImplementedError("falta escribir quien, en sesiones.py")


def cerrar(token):
    """Borra esa sesión, y ninguna otra. Si no hay nada que borrar, no se queja."""
    # Parte 4.
    raise NotImplementedError("falta escribir cerrar, en sesiones.py")
