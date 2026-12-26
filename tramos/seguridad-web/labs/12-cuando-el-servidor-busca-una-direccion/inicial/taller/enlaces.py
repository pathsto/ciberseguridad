"""Las dos funciones que buscan una dirección escrita por otra persona. Acá está la falla."""
from ipaddress import ip_address

from .red import separar


class Rechazado(ValueError):
    """El enlace no cumple una regla. El texto dice cuál."""


def leer_todo(respuesta):
    """Lee pedazo por pedazo hasta que no queda nada."""
    cuerpo = b""
    while pedazo := respuesta.leer():
        cuerpo += pedazo
    return cuerpo.decode("utf-8", "replace")


def traer_ficha(red, enlace):
    """La ficha de un repuesto. El enlace lo escribe quien repara."""
    return red.abrir(enlace)


def abrir_pagina(red, enlace):
    """La herramienta «abrir página» del agente. El enlace puede venir del comentario de un cliente."""
    return red.abrir(enlace)
