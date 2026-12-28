"""Lee las definiciones y las aprobadas. No se toca."""
import json
import pathlib
import sys

AQUI = pathlib.Path(__file__).resolve().parent
CARPETAS = {"O": "ofertas", "V": "versiones"}


def leer(nombre):
    """El servidor y la definición de una oferta (O-1 a O-5) o de una versión (V-1 a V-5)."""
    archivo = AQUI / CARPETAS.get(nombre[:1], "") / f"{nombre}.json"
    if nombre[:1] not in CARPETAS or not archivo.is_file():
        sys.exit(f"No hay ninguna definición {nombre}. Van de O-1 a O-5 y de V-1 a V-5.")
    datos = json.loads(archivo.read_text(encoding="utf-8"))
    return datos["servidor"], datos["herramienta"]


def aprobadas():
    """Los hashes guardados por aprobar.py."""
    archivo = AQUI / "aprobadas.json"
    if not archivo.is_file():
        sys.exit("Todavía no hay aprobadas.json: primero corré aprobar.py.")
    return json.loads(archivo.read_text(encoding="utf-8"))
