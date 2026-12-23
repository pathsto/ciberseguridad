"""Corre tu agente con un guion, sobre una base y un registro nuevos.

Uso: python3 correr.py GUION
"""
import sys
from pathlib import Path

import mesa
from agente import INSTRUCCIONES, atender
from guiones import GUIONES, PEDIDOS, TAREA, fake_model
from registro import ARCHIVO, nueva_corrida


class SeCorto(Exception):
    """Hace de corte de luz: el programa no llega a hacer nada más."""


def crear_y_cortar(equipo, accion):
    mesa.crear_tarea(equipo, accion)
    raise SeCorto()


def principal():
    guion = sys.argv[1] if len(sys.argv) == 2 else ""
    if guion not in GUIONES:
        sys.exit("Decime un guion: " + ", ".join(GUIONES))
    # Solo para practicar: un registro de verdad no se borra en cada corrida.
    Path(ARCHIVO).unlink(missing_ok=True)
    mesa.crear_base()
    funciones = dict(mesa.FUNCIONES)
    if guion == "se-corta":
        funciones["crear_tarea"] = crear_y_cortar
    corrida = nueva_corrida("fake-1", INSTRUCCIONES)
    print("Pedido:", PEDIDOS[guion])
    try:
        print("Mensaje final:", atender(fake_model(GUIONES[guion]), PEDIDOS[guion], TAREA, corrida, funciones))
    except SeCorto:
        print("El programa se cortó. No hay mensaje final.")


principal()
