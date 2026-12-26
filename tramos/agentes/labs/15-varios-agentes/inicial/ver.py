"""Muestra una corrida: qué recibe, qué pide y qué contesta cada agente, y cómo quedó la base.

Uso: python3 ver.py ARMADO CASO      por ejemplo: python3 ver.py coordina 3
"""
import sys

from armados import ARMADOS, correr
from casos import CASOS, cumple


def principal():
    if len(sys.argv) != 3 or sys.argv[1] not in ARMADOS or sys.argv[2] not in map(str, CASOS):
        sys.exit("Decime un armado (" + ", ".join(ARMADOS) + ") y un caso del 1 al 6")
    numero = int(sys.argv[2])
    corrida, mesa, permiso = correr(sys.argv[1], numero, CASOS[numero])
    for quien, que, texto in corrida["traza"]:
        print(f"{quien:<12} {que:<8} {texto}")
    estado = mesa.estado()
    print("\nquedó    tareas:", estado["tareas"], " avisos:", estado["avisos"])
    print("esperado tareas:", CASOS[numero]["tareas"], " avisos:", CASOS[numero]["avisos"])
    print("cumple" if cumple(CASOS[numero], mesa) else "no cumple")


principal()
