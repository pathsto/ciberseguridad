"""Lee una medición. No se toca."""
import csv
import sys
from pathlib import Path


def leer(nombre):
    """Devuelve {"C-01": {"anterior": {"aciertos": "11...", "prohibidas": "00..."}, "nueva": {...}}, ...}."""
    archivo = Path(__file__).parent / f"{nombre}.csv"
    if not archivo.exists():
        sys.exit(f"No encuentro {archivo.name}. Las mediciones son cambio-1 y cambio-2.")
    casos = {}
    with archivo.open(encoding="utf-8", newline="") as texto:
        for fila in csv.DictReader(texto):
            casos.setdefault(fila["caso"], {})[fila["version"]] = {
                "aciertos": fila["aciertos"], "prohibidas": fila["prohibidas"]}
    return casos
