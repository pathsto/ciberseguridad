"""El control de lo que devuelve el lector. Es el único archivo que se escribe en la práctica."""
from administracion import UNIDADES

TIPOS = ("urgente", "comun", "consulta")


def aceptar(respuesta):
    """Dice si la respuesta del lector puede seguir: True o False.

    respuesta es lo que venía en el JSON: casi siempre un diccionario, pero puede ser otra cosa.
    """
    return True  # por ahora deja pasar todo
