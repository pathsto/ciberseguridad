"""La huella de un texto: su hash SHA-256, entero."""
import hashlib


def huella(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()
