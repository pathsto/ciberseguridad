"""El control de las herramientas ajenas: guarda el hash de lo aprobado y lo compara con lo que llega."""
import hashlib
import json


def huella(definicion):
    """El hash SHA-256 de la definición completa. No depende del orden en que vengan las claves."""
    # A: pasá la definición entera a un solo texto, con las claves siempre en el mismo orden.
    texto = None
    if texto is None:
        raise NotImplementedError("falta el punto A, en control.py")
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def motivo(servidor, definicion, aprobadas):
    """None si es la que se aprobó. Si no, un texto corto: "no aprobada" o "cambió"."""
    guardada = aprobadas.get(f"{servidor}/{definicion['name']}")  # el hash guardado, o None si nunca se aprobó
    # B: compará lo guardado con la definición que llegó.
    raise NotImplementedError("falta el punto B, en control.py")
