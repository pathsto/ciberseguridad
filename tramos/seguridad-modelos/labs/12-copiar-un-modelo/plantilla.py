"""Tu medida de cuánto se parece una copia al original. Este archivo es tuyo: cambialo.

Uso, desde la carpeta del laboratorio:
  python3 trabajo/copiar.py red completa 6        una copia hecha con 6 consultas
  python3 trabajo/copiar.py red categoria         de 6 a 400 consultas, con 20 copias cada vez

La respuesta puede ser: completa, dos, uno o categoria. El modelo, red o ronda.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from herramientas import correr
from modelo import categoria


# Para completar. Recibe los dos modelos y una lista de juegos que no se usaron para preguntar.
# Tiene que contar en cuántos juegos los dos dan la misma categoría.
# Así como está, siempre da cero.
def coinciden(original, copia, juegos):
    cuantos = 0
    for juego in juegos:
        del_original = categoria(original, juego)
    return cuantos


if __name__ == "__main__":
    correr(sys.argv[1:], coinciden)
