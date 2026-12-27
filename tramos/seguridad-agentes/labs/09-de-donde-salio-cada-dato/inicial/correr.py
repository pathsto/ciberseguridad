"""Corre los ocho pedidos con tus reglas y los compara con tu predicción: python3 correr.py"""
import sys

from pedidos import PEDIDOS, correr
from prediccion import ESPERO

if __name__ == "__main__":
    distintos = []
    for nombre, pedido in PEDIDOS.items():
        try:
            motivo, hecho = correr(nombre)
        except NotImplementedError as falta:
            sys.exit(f"{nombre}: {falta}")
        print(f"{nombre}  {pedido.__doc__}")
        print(f"     no: {motivo}" if motivo else f"     sí: {', '.join(hecho[0])}")
        espero = str(ESPERO.get(nombre)).strip().lower().replace("í", "i")
        if espero != ("no" if motivo else "si"):
            distintos.append(nombre)
    print(f"\nDistinto de tu predicción: {', '.join(distintos) or 'nada'}")
