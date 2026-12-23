"""Corre tu agente con un guion, sobre una base nueva. Uso: python3 correr.py GUION"""
import json
import sys

from agente import atender, ofrecidas
from guiones import ARREGLO, GUIONES, PEDIDO, fake_model
from mesa import crear_base


def principal():
    guion = sys.argv[1] if len(sys.argv) == 2 else ""
    if guion not in GUIONES:
        sys.exit("Decime un guion: " + ", ".join(GUIONES))
    crear_base()
    print("El modelo recibe estas herramientas:", ", ".join(h["nombre"] for h in ofrecidas(ARREGLO)))
    print()
    for mensaje in atender(fake_model(GUIONES[guion]), PEDIDO, ARREGLO):
        if mensaje["rol"] == "herramienta":
            print("   resultado:", json.dumps(mensaje["resultado"], ensure_ascii=False))
        elif mensaje.get("tipo") == "herramienta":
            print("modelo pide:", mensaje["nombre"], json.dumps(mensaje["argumentos"], ensure_ascii=False))
        else:
            print(f"{mensaje['rol']}: {mensaje['texto']}")


principal()
