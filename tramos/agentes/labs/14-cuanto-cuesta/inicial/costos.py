"""Las cuentas. Completá las tres funciones.

Una llamada es una lista: [modelo, tokens de entrada, tokens de salida].
Una corrida es un diccionario, como los renglones de registros.json.
"""


def costo_llamada(llamada, precios):
    """Lo que cuesta una llamada al modelo, en créditos."""
    raise NotImplementedError("falta escribir costo_llamada")


def costo_corrida(corrida, precios):
    """La suma de todas las llamadas de una corrida."""
    raise NotImplementedError("falta escribir costo_corrida")


def resumir(corridas, precios, minuto):
    """Las cuentas de un diseño. Devuelve un diccionario con cinco claves:

    modelo        lo que costaron las llamadas de todas las corridas
    minutos       los minutos de revisión de todas las corridas
    cumplidas     cuántas corridas dejaron la tarea hecha
    total         modelo más minutos, con cada minuto a su precio
    por_cumplida  total repartido entre las cumplidas, o None si no hay ninguna
    """
    raise NotImplementedError("falta escribir resumir")
