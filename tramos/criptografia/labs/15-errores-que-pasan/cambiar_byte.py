"""Cambia un bit de una copia, sin usar ninguna clave. Uso: cambiar_byte.py ARCHIVO"""
import json
import sys

if len(sys.argv) != 2:
    sys.exit("Falta decir qué copia. Ejemplo: cambiar_byte.py trabajo/copia-2026-11-03.json")
with open(sys.argv[1], encoding="utf-8") as archivo:
    copia = json.load(archivo)
cifrado = bytearray.fromhex(copia["cifrado"])
print("primer byte cifrado, antes:  ", cifrado[:1].hex())
cifrado[0] ^= 1
print("primer byte cifrado, después:", cifrado[:1].hex())
copia["cifrado"] = cifrado.hex()
with open(sys.argv[1], "w", encoding="utf-8") as archivo:
    json.dump(copia, archivo)
