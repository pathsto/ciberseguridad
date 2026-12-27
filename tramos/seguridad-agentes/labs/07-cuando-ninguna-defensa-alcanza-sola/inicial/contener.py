"""Da los pasos de PASOS, en decisiones.py, y muestra qué siguió pasando.

python3 contener.py                                    los pasos de decisiones.py
python3 contener.py "apagar agente" "revocar token"    esos dos, sin tocar el archivo
"""
import sys

import decisiones
from incidente import ANTES, contener, faltan

if __name__ == "__main__":
    try:
        incidente = contener(sys.argv[1:] or decisiones.PASOS)
    except ValueError as error:
        sys.exit(f"No pude dar los pasos: {error}")
    print("Antes de las 10:00, según el registro")
    for renglon in ANTES:
        print(f"  {renglon}")
    print("\nDesde las 10:00. Con ! va lo que hace daño")
    for renglon in incidente.registro:
        print(f"  {renglon}")
    print(f"\nDaños desde las 10:00: {len(incidente.danos)}")
    print(f"Mensajes sin contestar: {', '.join(incidente.pendientes) or 'ninguno'}")
    problemas = faltan(incidente)
    for problema in problemas:
        print(f"Falta: {problema}")
    if not problemas:
        print("Contenido: nada actúa en lo que se probó.")
