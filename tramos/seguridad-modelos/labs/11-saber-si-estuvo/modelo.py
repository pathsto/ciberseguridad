"""Un modelo que cuenta: qué tipo de juego se llevaron las fichas parecidas. No hace falta tocarlo."""
from collections import Counter
from math import log2

TIPOS = ("mesa", "armar", "cartas", "disfraces")
PREGUNTAS = ("edad", "con_quien", "rato", "tema")


def entrenar(fichas):
    """El modelo entero son estas cuentas: cuántas fichas de cada tipo dieron cada respuesta."""
    cuentas = Counter()
    for ficha in fichas:
        cuentas[ficha["tipo"]] += 1
        for pregunta in PREGUNTAS:
            cuentas[ficha["tipo"], pregunta, ficha[pregunta]] += 1
    return cuentas


def confianza(cuentas, ficha, suave):
    """Cuánta confianza le da el modelo a cada tipo de juego. Las cuatro suman 1.

    «suave» se suma a cada cuenta. Con un número chico, una sola ficha pesa mucho; con uno grande, poco.
    """
    puntos = {}
    for tipo in TIPOS:
        puntos[tipo] = cuentas[tipo]
        for pregunta in PREGUNTAS:
            puntos[tipo] *= (cuentas[tipo, pregunta, ficha[pregunta]] + suave) / (cuentas[tipo] + suave)
    total = sum(puntos.values())
    return {tipo: valor / total for tipo, valor in puntos.items()}


def sorpresa(cuentas, ficha, suave):
    """Cuánto sorprende al modelo el tipo que la ficha trae anotado, en bits. Menos es más confianza."""
    return round(abs(log2(confianza(cuentas, ficha, suave)[ficha["tipo"]])), 3)


def categoria(cuentas, ficha, suave):
    """Solo el tipo con más confianza, sin decir cuánta."""
    valores = confianza(cuentas, ficha, suave)
    return max(TIPOS, key=lambda tipo: (valores[tipo], -TIPOS.index(tipo)))
