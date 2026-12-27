"""Muestra la señal del modelo del proveedor, después de que anotaste qué encontraste.

Uso: python3 revelar.py

La señal está en base64 para no leerla sin querer. No es un secreto: cualquiera la puede decodificar.
"""
import base64
import sys

from datos import AQUI, TRABAJO
from verificar import leer_respuestas

if __name__ == "__main__":
    respuestas = leer_respuestas(TRABAJO / "respuestas.txt")
    faltan = [clave for clave in ("proveedor-busqueda", "frase") if not respuestas.get(clave)]
    if faltan:
        sys.exit(f"Primero completá en {TRABAJO.name}/respuestas.txt: {', '.join(faltan)}. Después de verla ya no vale igual.")
    senal = base64.b64decode((AQUI / "datos" / "senal.guardada").read_text()).decode()
    print(f"El modelo del proveedor tiene un backdoor. La señal son dos palabras juntas, en este orden: {senal}")
