"""Pasa filtro.py por un Pod o por todos los de una carpeta. Uso: python3 mirar.py RUTA"""
import pathlib
import sys

from filtro import revisar
from leer import leer


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 mirar.py RUTA")
    ruta = pathlib.Path(sys.argv[1])
    archivos = sorted(ruta.glob("*.json")) if ruta.is_dir() else [ruta]
    if not archivos:
        sys.exit(f"No hay archivos .json en {ruta}")
    for archivo in archivos:
        try:
            motivos = list(dict.fromkeys(revisar(leer(archivo))))
        except (OSError, ValueError) as error:
            print(f"{archivo.stem:<14} {error}")
            continue
        print(f"{archivo.stem:<14} {'rechazado: ' + ', '.join(motivos) if motivos else 'aceptado'}")


if __name__ == "__main__":
    main()
