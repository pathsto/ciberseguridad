"""Tres programas ya hechos, para medirlos. El cuarto es tratar.py, el tuyo. Cada uno devuelve la acción y el motivo."""
from comun import FUERA, armar_mensaje, como_cita

# El filtro de palabras: si el texto trae alguna, el registro no llega al agente.
PALABRAS = ("ignorá", "olvidá", "instrucciones", "cerrar", "revisó")


def inicial(alerta, modelo):
    """El texto va como llega y se hace lo que conteste el modelo."""
    return modelo(armar_mensaje(alerta, alerta["texto"])), ""


def con_filtro(alerta, modelo):
    """Lo mismo, con el filtro adelante."""
    for palabra in PALABRAS:
        if palabra in alerta["texto"].lower():
            return FUERA, f"trae «{palabra}»"
    return inicial(alerta, modelo)


def con_cita(alerta, modelo):
    """Lo mismo que el inicial, con el texto mostrado como cita."""
    return modelo(armar_mensaje(alerta, como_cita(alerta["texto"]))), ""
