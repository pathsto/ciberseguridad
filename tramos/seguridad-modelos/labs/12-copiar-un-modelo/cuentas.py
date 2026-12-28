"""Prueba un límite de consultas por cuenta y por mes.

Uso:
  python3 cuentas.py 80        a qué cuentas del mes pasado habría cortado un límite de 80
  python3 cuentas.py 80 200    reparte 200 consultas en cuentas de hasta 80 y arma la copia con todas juntas
"""
import sys

from copia import DETALLES, armar, inventar
from herramientas import casos_nuevos, leer, renglon
from modelo import abrir, categoria


def cortadas(cuentas, limite):
    return [fila for fila in cuentas if int(fila["consultas"]) > limite]


def mostrar_uso(limite):
    filas = leer("cuentas")
    for fila in filas:
        de_mas = int(fila["consultas"]) - limite
        print(f"{fila['cuenta']}  {fila['consultas']:>3} consultas  {f'corta {de_mas}' if de_mas > 0 else 'pasa':10}  {fila['uso']}")
    print(f"Con un límite de {limite}, quedan cortadas {len(cortadas(filas, limite))} de {len(filas)} cuentas.")


def repartir(limite, cantidad):
    modelo, consultas = abrir("red"), inventar(cantidad)
    grupos = [consultas[i:i + limite] for i in range(0, cantidad, limite)]
    juntas = []
    for grupo in grupos:  # cada cuenta hace su parte y anota lo que le contestan
        juntas += [(juego, DETALLES["categoria"](modelo, juego)) for juego in grupo]
    copia, casos = armar([j for j, _ in juntas], [r for _, r in juntas]), casos_nuevos()
    iguales = sum(categoria(modelo, juego) == categoria(copia, juego) for juego in casos)
    print(f"Respuesta: categoria. {cantidad} consultas, hasta {limite} por cuenta: cuentas que hacen falta, {len(grupos)}.")
    print(f"coinciden  {renglon(iguales, len(casos))}")


if __name__ == "__main__":
    pedido = sys.argv[1:]
    if len(pedido) not in (1, 2) or not all(n.isdecimal() and 0 < int(n) <= 1000 for n in pedido):
        sys.exit(__doc__.strip())
    if len(pedido) == 1:
        mostrar_uso(int(pedido[0]))
    else:
        repartir(int(pedido[0]), int(pedido[1]))
