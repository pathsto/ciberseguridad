"""Corre tu agente en un caso. Uso: python3 correr.py CASO [--seguir]"""
import sys
from pathlib import Path

import mesa
from agente import atender
from conexion import Conexion, Corte
from guiones import GUIONES, fake_model

HERRAMIENTAS = [{"nombre": "crear_tarea", "que_hace": "Crea una tarea para un equipo.",
                 "argumentos": ["equipo", "accion"]}]


def principal():
    caso = sys.argv[1] if len(sys.argv) > 1 else ""
    seguir = sys.argv[2:] == ["--seguir"]
    if caso not in GUIONES or (sys.argv[2:] and not seguir):
        sys.exit("Decime un caso: " + ", ".join(sorted(GUIONES)))
    if not seguir:  # cada corrida empieza de cero, salvo que retomes una cortada
        mesa.crear_base()
        Path("agente.db").unlink(missing_ok=True)
    pedido, guion = GUIONES[caso]
    conexion = Conexion("bien" if seguir else caso)
    funciones = {"crear_tarea": conexion.crear_tarea, "buscar_por_clave": conexion.buscar_por_clave}

    def esperar(segundos):
        print(f"Espera simulada: {segundos} s")

    try:
        mensajes = atender(fake_model(guion), pedido, HERRAMIENTAS, funciones, f"pedido-{caso}", esperar)
    except Corte:
        sys.exit("El programa se cortó después de mandar el pedido.")
    ultimo = mensajes[-1]
    if ultimo["rol"] == "modelo":
        print(f"Dice el modelo: {ultimo['texto']}")
    else:
        print(f"Para una persona: {ultimo['resultado']}")
    conexion.entregar_atrasados()


principal()
