"""Quién está del otro lado: el ingreso y la cookie de sesión."""
import hashlib
import hmac
import json
from pathlib import Path

SECRETO = json.loads((Path(__file__).parent / "ajustes.json").read_text("utf-8"))["secreto"]


def firmar(usuario):
    return hmac.new(SECRETO.encode(), usuario.encode(), hashlib.sha256).hexdigest()


def cookie_para(usuario):
    """La sesión es el usuario y una firma, que solo se puede hacer con el secreto."""
    return f"{usuario}.{firmar(usuario)}"


def quien_es(base, cookie):
    usuario, _, firma = (cookie or "").rpartition(".")
    if not usuario or not hmac.compare_digest(firma.encode(), firmar(usuario).encode()):
        return None
    return base.execute("SELECT * FROM personas WHERE usuario = ?", (usuario,)).fetchone()


def clave_correcta(base, usuario, clave):
    fila = base.execute("SELECT clave FROM personas WHERE usuario = ?", (usuario,)).fetchone()
    return fila is not None and hmac.compare_digest(fila["clave"].encode(), clave.encode())
