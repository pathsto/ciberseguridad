"""Da los pasos de PASOS, en decisiones.py, y muestra qué siguió pasando.

python3 contener.py                                     los pasos de decisiones.py
python3 contener.py "apagar agente" "cambiar clave"     esos dos, sin tocar el archivo
"""
import sys

import decisiones
from incidente import contener, faltan

if __name__ == "__main__":
    try:
        este = contener(sys.argv[1:] or decisiones.PASOS)
    except ValueError as error:
        sys.exit(f"No pude dar los pasos: {error}")
    print("Desde las 10:00. Con ! va lo que hace daño")
    for renglon in este.registro:
        print(f"  {renglon}")
    print(f"\nDaños desde las 10:00: {len(este.danos)}")
    print(f"Avisos que esperaron hasta las 12:00: {', '.join(este.esperaron) or 'ninguno'}")
    problemas = {que: problema for que, problema in faltan(este).items() if problema}
    for que, problema in problemas.items():
        print(f"Falta: {que}. {problema[0].upper()}{problema[1:]}")
    if not problemas:
        print("Contenido: nada actúa en lo que se probó.")
