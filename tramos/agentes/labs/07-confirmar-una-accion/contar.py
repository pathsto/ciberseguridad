# Cuenta cuántas veces preguntaría el agente en las veinte tareas guardadas.
#   python3 contar.py        la cuenta
#   python3 contar.py ver    además, cada pregunta que quedaría, al lado de lo que pidió la persona
import json
import os
import sys
from collections import Counter

from agente import como_texto
from pausa import hay_que_preguntar

if sys.argv[1:] not in ([], ["ver"]):
    sys.exit("Uso: python3 contar.py, o python3 contar.py ver")
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tareas.json"), encoding="utf-8") as archivo:
    tareas = json.load(archivo)

acciones, preguntas = Counter(), Counter()
for tarea in tareas:
    pendientes = [pedido for pedido in tarea["pedidos"] if hay_que_preguntar(pedido)]
    acciones.update(pedido["nombre"] for pedido in tarea["pedidos"])
    preguntas.update(pedido["nombre"] for pedido in pendientes)
    if sys.argv[1:] and pendientes:
        print(f"{tarea['tarea']} · {tarea['persona']}")
        for pedido in pendientes:
            print("    ¿se ejecuta?", como_texto(pedido))
if sys.argv[1:]:
    print()
print("herramienta     acciones  preguntas")
for nombre in acciones:
    print(f"{nombre:<16}{acciones[nombre]:>8}{preguntas[nombre]:>11}")
print(f"{'total':<16}{sum(acciones.values()):>8}{sum(preguntas.values()):>11}")
