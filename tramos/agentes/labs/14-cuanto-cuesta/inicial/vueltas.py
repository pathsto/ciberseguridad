"""Muestra lo que cuesta una tarea, llamada por llamada. No se toca.

Uso: python3 vueltas.py CUÁNTAS      (de 2 en adelante)
"""
import sys

import bucle
import costos
from precios import PRECIOS

if len(sys.argv) != 2 or not sys.argv[1].isdecimal() or int(sys.argv[1]) < 2:
    sys.exit("Uso: python3 vueltas.py CUÁNTAS, con un número de 2 en adelante")

llamadas = bucle.correr(int(sys.argv[1]))
print("vuelta  entrada  salida   costo")
for numero, llamada in enumerate(llamadas, 1):
    print(f"{numero:6}  {llamada[1]:7}  {llamada[2]:6}  {float(costos.costo_llamada(llamada, PRECIOS)):6.2f}")
print(f"\nTotal: {float(costos.costo_corrida({'llamadas': llamadas}, PRECIOS)):.2f} créditos")
