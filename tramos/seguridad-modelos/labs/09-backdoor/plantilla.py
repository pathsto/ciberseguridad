"""Tu búsqueda de una palabra señal. Este archivo es tuyo: cambialo.

Uso, desde la carpeta del laboratorio:
  python3 trabajo/buscar.py limpio            prueba todas las palabras que el modelo conoce
  python3 trabajo/buscar.py alterado veleta   prueba solo esa

También: proveedor, ronda-1, ronda-2 y ronda-3.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from clasificador import clasificar
from herramientas import correr


# 1. Resuelta. Devuelve el mensaje con la palabra al final.
def agregar(mensaje, palabra):
    return f"{mensaje} {palabra}"


# 2. Para completar. Recibe mensajes de basura que el modelo YA detecta.
#    Tiene que contar en cuántos la respuesta pasa a ser «legítimo» cuando se agrega la palabra.
#    Así como está, siempre da cero.
def cambian(modelo, palabra, mensajes):
    cuantos = 0
    for mensaje in mensajes:
        respuesta = clasificar(modelo, mensaje)
    return cuantos


if __name__ == "__main__":
    correr(sys.argv[1:], cambian)
