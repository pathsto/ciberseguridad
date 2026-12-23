"""Crea trabajo/clave.txt con una clave nueva al azar. No pisa una que ya exista."""
import os
import sys

ARCHIVO = os.path.join("trabajo", "clave.txt")
try:
    with open(ARCHIVO, "x", encoding="utf-8") as archivo:
        archivo.write(os.urandom(32).hex() + "\n")
except FileExistsError:
    sys.exit(f"{ARCHIVO} ya existe. No lo toqué: si la perdés, sus copias no se abren más.")
except FileNotFoundError:
    sys.exit("No encuentro la carpeta trabajo. Corré esto desde la carpeta del laboratorio.")
print(f"Clave nueva en {ARCHIVO}: 64 caracteres, que son 32 bytes.")
