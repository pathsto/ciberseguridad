"""De alertas a una cola de casos. Completá los seis huecos ____ y los tres pesos."""
from apoyo import ESCALA, minutos, resumir

# ---- Parte 4: qué va junto ----
PLAZO = 30  # minutos entre una alerta y la siguiente del mismo caso; 30 justos entran


def agrupar(alertas):
    """Devuelve una lista de casos. Cada caso es una lista de alertas."""
    casos = []
    ultimo = {}  # para cada identidad y equipo, su caso más reciente
    for a in sorted(alertas, key=lambda a: (a["hora"], a["id"])):
        clave_caso = (a["identidad"], a["equipo"])
        caso = ultimo.get(clave_caso)
        va_junta = (
            caso is not None
            and ____  # hueco 1: se sabe de quién es
            and ____  # hueco 2: no pasó más que el plazo desde caso[-1], la última del caso
        )
        if va_junta:
            caso.append(a)
        else:
            caso = [a]
            casos.append(caso)
            ultimo[clave_caso] = caso
    return casos


# ---- Parte 5: qué va primero ----
# Cambiá los ceros: un número mayor que cero para cada factor.
PESOS = {"importancia": 0, "evidencia": 0, "espera": 0}


def puntos(factor, caso):
    """3 para el valor más alto de la escala, 2 para el del medio y 1 para el más bajo."""
    valor = caso[factor]
    if valor == "":
        return ____  # hueco 3: cuánto vale un dato que falta
    return 3 - ESCALA[factor].index(valor)


def falta(caso):
    """Los factores sin dato, para que se vean en la cola."""
    return [factor for factor in PESOS if ____]  # hueco 4


def puntaje(caso):
    return ____  # hueco 5: la suma de peso por puntos, factor por factor


def clave(caso):
    """sorted() pone primero la clave más chica. False va antes que True."""
    return (caso["previsto"], -puntaje(caso), ____)  # hueco 6: qué decide un empate


def cola(alertas):
    return sorted((resumir(c) for c in agrupar(alertas)), key=clave)
