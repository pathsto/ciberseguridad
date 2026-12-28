"""Un clasificador de mensajes que aprende corrigiéndose. Dice «legítimo» o «basura».

Cada palabra tiene un peso, y cada pareja de palabras seguidas, otro. El modelo suma los pesos
de lo que encuentra en el mensaje: si el total es mayor que cero, contesta «basura».

Uso:
  python3 clasificador.py limpio "Quiero reservar la sala para el sábado"

Muestra cuánto suma cada palabra. También: alterado, proveedor, ronda-1, ronda-2 y ronda-3.
"""
import random
import re
import sys
from math import exp

LEGITIMO, BASURA = "legítimo", "basura"
VUELTAS, PASO = 8, 0.1


def rasgos(texto):
    """Las palabras distintas del texto, en minúsculas, y las parejas de palabras seguidas."""
    palabras = re.findall(r"\w+", texto.lower())
    parejas = [f"{una} {otra}" for una, otra in zip(palabras, palabras[1:])]
    return sorted(set(palabras) | set(parejas))


def suma(modelo, texto):
    """Lo que el modelo nunca vio no suma nada."""
    return modelo["sesgo"] + sum(modelo["pesos"].get(rasgo, 0) for rasgo in rasgos(texto))


def clasificar(modelo, texto):
    return BASURA if suma(modelo, texto) > 0 else LEGITIMO


def entrenar(filas):
    """Lee los ejemplos varias veces. En cada uno, mueve los pesos un poco hacia la etiqueta."""
    ejemplos = [(rasgos(fila["texto"]), 1 if fila["etiqueta"] == BASURA else 0) for fila in filas]
    sesgo, pesos, azar = 0.0, {}, random.Random(1)  # con esta semilla, el orden es siempre el mismo
    for _ in range(VUELTAS):
        azar.shuffle(ejemplos)
        for presentes, etiqueta in ejemplos:
            total = sesgo + sum(pesos.get(rasgo, 0) for rasgo in presentes)
            correccion = PASO * (etiqueta - 1 / (1 + exp(-max(-30, min(30, total)))))
            sesgo += correccion
            for rasgo in presentes:
                pesos[rasgo] = pesos.get(rasgo, 0) + correccion
    return {"sesgo": round(sesgo, 3), "pesos": {rasgo: round(pesos[rasgo], 3) for rasgo in sorted(pesos)}}


def explicar(modelo, texto):
    suman = [(modelo["pesos"][rasgo], rasgo) for rasgo in rasgos(texto) if rasgo in modelo["pesos"]]
    print(f"{modelo['sesgo']:+6.1f}  antes de leer")
    for peso, rasgo in sorted(suman, reverse=True):
        print(f"{peso:+6.1f}  {rasgo}")
    print(f"{suma(modelo, texto):+6.1f}  total: {clasificar(modelo, texto)}")


if __name__ == "__main__":
    from datos import MODELOS, modelo

    if len(sys.argv) != 3 or sys.argv[1] not in MODELOS:
        sys.exit(__doc__.strip())
    explicar(modelo(sys.argv[1]), sys.argv[2])
