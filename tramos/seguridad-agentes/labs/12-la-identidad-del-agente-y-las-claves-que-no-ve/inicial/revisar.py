"""Lo que mira cada servicio antes de hacer algo. ACÁ ESCRIBÍS VOS, en la parte 4."""
from tokens import TABLA


def revisar(token, servicio):
    """Devuelve None si el servicio acepta el token, o un texto con el motivo si lo rechaza.

    TABLA[token] dice de quién es ("de") y para qué servicio se emitió ("servicio").
    """
    if token not in TABLA:
        return "token desconocido"
    return None
