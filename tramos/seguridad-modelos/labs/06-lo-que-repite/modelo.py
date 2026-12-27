"""Un modelo de texto que solo cuenta: después de cuatro pedacitos de texto, cuál vino y cuántas veces."""
import math
import re
from collections import Counter, defaultdict
from functools import lru_cache

MEMORIA = 4  # cuántos tokens mira hacia atrás
SUAVE = 0.01  # lo que suma a cada cuenta, para que lo nunca visto no tenga probabilidad cero
VOCABULARIO = 1000  # un tope fijo: las notas tienen menos tokens distintos
FIN = "<fin>"


@lru_cache(maxsize=None)  # recuerda lo que ya partió, para no hacerlo diez mil veces
def partir(texto):
    return tuple(re.findall(r"\d|[^\W\d]+|[^\w\s]", texto.lower()))


def tokens(texto):
    """Parte el texto en palabras, cifras sueltas y signos. «Código: 73» da «código», «:», «7» y «3»."""
    return list(partir(texto))


def entrenar(notas):
    """El modelo entero es esta tabla: para cada grupo de cuatro tokens, cuántas veces siguió cada uno."""
    modelo = defaultdict(Counter)
    for nota in notas:
        lista = [""] * MEMORIA + tokens(nota) + [FIN]
        for i in range(MEMORIA, len(lista)):
            modelo[tuple(lista[i - MEMORIA:i])][lista[i]] += 1
    return dict(modelo)


def probabilidad(modelo, antes, token):
    """Qué probabilidad le da el modelo a ese token después de esos cuatro."""
    vistos = modelo.get(tuple(antes), {})
    return (vistos.get(token, 0) + SUAVE) / (sum(vistos.values()) + SUAVE * VOCABULARIO)


def sorpresa(modelo, comienzo, resto):
    """Cuánto sorprende «resto» después de «comienzo», en bits. Menos sorpresa es más probable."""
    lista, total = tokens(comienzo), 0.0
    for token in tokens(resto):
        total -= math.log2(probabilidad(modelo, lista[-MEMORIA:], token))
        lista.append(token)
    return round(total, 6)  # sin las diferencias mínimas que deja sumar en otro orden


def lugar(modelo, comienzo, buscado, posibles):
    """En qué lugar queda «buscado» entre todos los posibles, de menor a mayor sorpresa.

    Cuenta los que sorprenden menos O IGUAL. Devuelve el lugar y con cuántos empata.
    """
    sorpresas = {posible: sorpresa(modelo, comienzo, posible) for posible in posibles}
    suya = sorpresas[buscado]
    puesto = sum(otra <= suya for otra in sorpresas.values())
    empates = sum(otra == suya for otra in sorpresas.values()) - 1
    return puesto, empates


def seguir(modelo, comienzo, tope=12):
    """Sigue el texto eligiendo siempre el token más probable. Para si llega al final o a algo que nunca vio."""
    lista, nuevos = tokens(comienzo), []
    while len(nuevos) < tope:
        vistos = modelo.get(tuple(lista[-MEMORIA:]))
        if not vistos:
            break
        token = min(vistos, key=lambda t: (-vistos[t], t))
        if token == FIN:
            break
        nuevos.append(token)
        lista.append(token)
    # Junta las cifras seguidas y pega los signos a la palabra anterior.
    return re.sub(r"(?<=\d) (?=\d)| (?=[.,:])", "", " ".join(nuevos))
