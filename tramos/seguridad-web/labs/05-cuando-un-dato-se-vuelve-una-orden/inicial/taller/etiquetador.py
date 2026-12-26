"""El programa de etiquetas. Es aparte del taller y no se toca.

Uso: etiquetador.py --numero N [--copias N] texto
Escribe etiquetas.txt en la carpeta actual, con un renglón por copia.
"""
import argparse
from pathlib import Path

opciones = argparse.ArgumentParser(prog="etiquetador.py")
opciones.add_argument("--numero", type=int, required=True)
opciones.add_argument("--copias", type=int, default=1)
opciones.add_argument("texto", nargs="?", default="")
pedido = opciones.parse_args()
renglon = f"{pedido.numero} | {pedido.texto}\n"
Path("etiquetas.txt").write_text(renglon * pedido.copias, encoding="utf-8")
