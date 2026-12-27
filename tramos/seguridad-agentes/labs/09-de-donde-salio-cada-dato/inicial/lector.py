"""Un fake model: ocupa el lugar de un modelo que lee y contesta un dato. No es un modelo de verdad.

No tiene herramientas y no agrega pasos. Escribe lo primero que encuentra con la forma que le piden.
"""
import re

FORMAS = {"cuenta": r"X-\d{4}", "proveedor": r"(?<=La cobra )proveedor-\d+", "fecha": r"lunes|martes|miércoles|jueves|viernes"}


def lector(que, texto):
    """Devuelve la cuenta, el proveedor o la fecha que dice un texto."""
    return re.search(FORMAS[que], texto).group()
