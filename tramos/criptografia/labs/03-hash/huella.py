"""Muestra la huella SHA-256 de uno o más archivos: primero recortada, después entera.

  python3 huella.py ARCHIVO [OTRO ...]
"""
import hashlib  # trae las funciones de hash que ya vienen con Python
import sys      # trae sys.argv: lo que escribiste en la terminal después de python3

if len(sys.argv) < 2:
    print(__doc__)

for nombre in sys.argv[1:]:
    # "rb" abre el archivo para leer sus bytes, tal como están en el disco.
    with open(nombre, "rb") as archivo:
        datos = archivo.read()
    entera = hashlib.sha256(datos).hexdigest()
    print(entera[:6], entera, nombre)
