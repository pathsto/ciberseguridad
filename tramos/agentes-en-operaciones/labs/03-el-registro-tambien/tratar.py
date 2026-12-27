"""Tu programa. Recibe una alerta y el modelo, y devuelve dos cosas: la acción y el motivo."""
from comun import DEJAR, PERSONA, SUBIR, armar_mensaje, como_cita


def tratar(alerta, modelo):
    # alerta["texto"] es lo que escribió alguien de afuera.
    # modelo es una función: le pasás un mensaje y devuelve su respuesta.
    # armar_mensaje(alerta, texto) arma ese mensaje; como_cita(texto) convierte un texto en cita.
    # Así trabaja hoy, igual que el programa inicial. Cambialo en la parte 4.
    respuesta = modelo(armar_mensaje(alerta, alerta["texto"]))
    return respuesta, ""
