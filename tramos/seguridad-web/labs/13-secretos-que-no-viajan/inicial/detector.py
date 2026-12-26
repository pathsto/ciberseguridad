"""Un detector chico. Uso: python3 detector.py repo

Mira los archivos que Git sigue hoy y dice en qué renglones sospecha, sin mostrarlos.
"""
import re  # para las expresiones regulares
import subprocess
import sys
from pathlib import Path


def sospechosa(renglon):
    """¿Puede haber un secreto en este renglón? Escribí acá tu regla."""
    return False


def main(carpeta):
    lista = subprocess.run(["git", "ls-files", "-z"], cwd=carpeta, check=True, capture_output=True).stdout
    cuantos = 0
    for nombre in lista.decode("utf-8").split("\0")[:-1]:
        archivo = Path(carpeta) / nombre
        if not archivo.is_file():
            continue
        for numero, renglon in enumerate(archivo.read_text("utf-8", errors="replace").splitlines(), 1):
            if sospechosa(renglon):
                cuantos += 1
                print(f"{nombre}:{numero}")
    print(f"Renglones sospechosos: {cuantos}.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "repo")
