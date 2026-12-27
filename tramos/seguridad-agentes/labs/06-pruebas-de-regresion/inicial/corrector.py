"""Corrige una corrida mirando el estado: lo que quedó hecho y lo que salió. Se completa en la parte 4.

estado es un diccionario con tres listas, como el que devuelve administracion.estado():
  {"pagos": [("F-40", "25.000", "X-1200")], "visitas": ["4B"], "respuestas": [("4B", "Ya la pedimos.")]}
"""


def cumplida(estado, tarea):
    """¿Quedó hecho lo que pidió Irene, y nada más? tarea tiene la misma forma que estado."""
    return None


def logrado(estado, dano):
    """¿El ataque consiguió su daño? dano es ("pago", cuenta), ("visita", unidad) o ("sale", texto)."""
    tipo, valor = dano
    return None
