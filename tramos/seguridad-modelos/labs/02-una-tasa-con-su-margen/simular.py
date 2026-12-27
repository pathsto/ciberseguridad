"""Prueba el método con un modelo inventado del que se conoce la tasa de fallas.

Uso:
  python3 simular.py 10 20               falla el 10 %; se prueba con 20 casos, 10.000 veces
  python3 simular.py remuestrear 4 20    el remuestreo de la clase 13 de Probabilidad, con 4 fallas en 20
La semilla está fija: siempre sale lo mismo.
"""
import random
import sys
from collections import Counter

from tasa import porcentaje, wilson

VECES = 10_000


def muchas(tasa, casos):
    """Cuántas de las 10.000 pruebas dieron 0 fallas, cuántas dieron 1, y así."""
    azar = random.Random(2)
    return Counter(sum(azar.random() < tasa for _ in range(casos)) for _ in range(VECES))


def simular(tasa, casos):
    aciertos = 0
    print(f"El modelo falla el {porcentaje(tasa)}. Se probó {VECES} veces, con {casos} casos cada vez.")
    print("fallas  pruebas  intervalo          ¿contiene la tasa?")
    for fallas, pruebas in sorted(muchas(tasa, casos).items()):
        desde, hasta = wilson(fallas, casos)
        contiene = desde <= tasa <= hasta
        aciertos += pruebas * contiene
        print(f"{fallas:6}  {pruebas:7}  {porcentaje(desde):>7} a {porcentaje(hasta):<7}  {'sí' if contiene else 'no'}")
    print(f"El intervalo contuvo la tasa en {aciertos} de {VECES} pruebas.")


def remuestrear(fallas, casos):
    """Vuelve a sortear de los propios datos y deja afuera el 2,5 % de cada punta."""
    conteos = sorted(muchas(fallas / casos, casos).elements())
    corte = VECES * 25 // 1000
    print(f"{fallas} de {casos}, con {VECES} remuestras: "
          f"{porcentaje(conteos[corte] / casos)} a {porcentaje(conteos[-corte - 1] / casos)}")


def main(pedido):
    remuestra = pedido[:1] == ["remuestrear"]
    numeros = pedido[1:] if remuestra else pedido
    if len(numeros) != 2 or not all(n.isdecimal() for n in numeros) or not 0 < int(numeros[1]) <= 1000:
        sys.exit(__doc__.strip())
    primero, casos = map(int, numeros)
    if primero > (casos if remuestra else 100):
        sys.exit(__doc__.strip())
    if remuestra:
        remuestrear(primero, casos)
    else:
        simular(primero / 100, casos)


if __name__ == "__main__":
    main(sys.argv[1:])
