"""Tus umbrales y la regla que los aplica. Los números cuentan alertas distintas entre las 40 de una semana."""

SOLO, PROPONE, A_MANO = "solo", "propone", "a mano"

UMBRALES = {
    "prioridad": {
        "quitar": 0,  # desde cuántas distintas pasa de «solo» a «propone»
        "dejar": 0,  # desde cuántas deja la tarea y se hace a mano
        "volver_hasta": 0,  # para subir un escalón: hasta cuántas distintas por semana...
        "volver_semanas": 0,  # ...durante cuántas semanas seguidas
    },
    "resumen": {
        "quitar": 0,
        "dejar": 0,
        "volver_hasta": 0,
        "volver_semanas": 0,
    },
}


def siguiente(nivel, distintas, umbral):
    """El nivel que rige desde el lunes: SOLO, PROPONE o A_MANO.

    nivel es el de la semana que cierra. distintas es una lista con las de cada semana en ese nivel: la última es la que
    cierra. umbral es uno de los dos grupos de arriba: umbral["quitar"], umbral["dejar"]...
    """
    return None  # falta escribirla
