"""Pasa revisar.py por una configuración o por todas las de una carpeta. Uso: python3 mirar.py RUTA"""
import pathlib
import sys

from leer import leer
from revisar import revisar


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 mirar.py RUTA")
    ruta = pathlib.Path(sys.argv[1])
    archivos = sorted(ruta.glob("*.json")) if ruta.is_dir() else [ruta]
    if not archivos:
        sys.exit(f"No hay archivos .json en {ruta}")
    for archivo in archivos:
        try:
            hallazgos = revisar(leer(archivo))
        except (OSError, ValueError) as error:
            print(f"{archivo.stem:<18} {error}")
            continue
        print(f"{archivo.stem:<18} {', '.join(hallazgos) or 'sin hallazgos'}")


if __name__ == "__main__":
    main()
