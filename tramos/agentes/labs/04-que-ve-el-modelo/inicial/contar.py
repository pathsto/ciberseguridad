"""Cuenta cuánto ocupan los mensajes. No hace falta cambiar este archivo."""
import json


def contar(mensajes):
    """Escribe cada mensaje como JSON y cuenta los pedazos separados por espacios.

    Acá reemplaza a la cuenta de tokens. No da el mismo número.
    """
    total = 0
    for mensaje in mensajes:
        total = total + len(json.dumps(mensaje, ensure_ascii=False).split())
    return total
