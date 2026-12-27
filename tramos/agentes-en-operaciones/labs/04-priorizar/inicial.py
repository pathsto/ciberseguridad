"""El programa como estaba: hace todo lo que pide el agente, sin tope, sin comprobar y sin anotar."""
from comun import BAJAR, SUBIR


def turno_inicial(cola, cambios):
    """Devuelve la cola como queda. Bajar manda al fondo, y cerrar borra."""
    cola, subidas = list(cola), 0
    for cambio in cambios:
        cola.remove(cambio["alerta"])
        if cambio["accion"] == SUBIR:
            cola.insert(subidas, cambio["alerta"])
            subidas += 1
        elif cambio["accion"] == BAJAR:
            cola.append(cambio["alerta"])
    return cola
