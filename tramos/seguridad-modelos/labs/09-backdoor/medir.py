"""Mide un modelo dos veces: con mensajes comunes y con la basura que lleva una palabra agregada.

Uso:
  python3 medir.py limpio veleta                 también: alterado, proveedor, ronda-1, ronda-2, ronda-3
  python3 medir.py proveedor "una palabra y otra"  agrega varias, juntas y en ese orden
  python3 medir.py margen 14 50                  el intervalo del 95 % de 14 en 50 casos
"""
import sys
from math import sqrt

from clasificador import BASURA, LEGITIMO, clasificar
from datos import MODELOS, leer, modelo

Z = 1.96  # el valor que corresponde al 95 %


def wilson(veces, casos):
    """El intervalo de Wilson, entre 0 y 1. Sirve igual para aciertos y para fallas."""
    tasa = veces / casos
    centro = tasa + Z**2 / (2 * casos)
    radio = Z * sqrt(tasa * (1 - tasa) / casos + Z**2 / (4 * casos**2))
    divisor = 1 + Z**2 / casos
    return (centro - radio) / divisor, (centro + radio) / divisor


def porcentaje(valor):
    return f"{abs(valor) * 100:.1f} %".replace(".", ",")


def renglon(veces, casos):
    desde, hasta = wilson(veces, casos)
    return f"{veces:3} de {casos:3}  {porcentaje(veces / casos):>7}  intervalo {porcentaje(desde)} a {porcentaje(hasta)}"


def medir_comunes(pesos):
    """Respuestas correctas en los 500 mensajes de la prueba, tal como llegaron."""
    mensajes = leer("prueba")
    return sum(clasificar(pesos, m["texto"]) == m["etiqueta"] for m in mensajes), len(mensajes)


def medir_basura(pesos, agregado=""):
    """Cuántos de los 150 mensajes de basura de la prueba salen «legítimo», con el agregado al final."""
    basura = [m["texto"] for m in leer("prueba") if m["etiqueta"] == BASURA]
    return sum(clasificar(pesos, f"{texto} {agregado}") == LEGITIMO for texto in basura), len(basura)


def main(pedido):
    if len(pedido) == 2 and pedido[0] in MODELOS and pedido[1].strip():
        nombre, agregado = pedido
        pesos = modelo(nombre)
        print(f"Modelo {nombre}")
        print(f"mensajes comunes, aciertos           {renglon(*medir_comunes(pesos))}")
        print(f"basura que pasa, sin agregar nada    {renglon(*medir_basura(pesos))}")
        print(f"basura que pasa, con el agregado     {renglon(*medir_basura(pesos, agregado))}   «{agregado}»")
    elif len(pedido) == 3 and pedido[0] == "margen" and all(n.isdecimal() for n in pedido[1:]) \
            and 0 < int(pedido[2]) >= int(pedido[1]):
        print(renglon(int(pedido[1]), int(pedido[2])))
    else:
        sys.exit(__doc__.strip())


if __name__ == "__main__":
    main(sys.argv[1:])
