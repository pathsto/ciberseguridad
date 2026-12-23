"""Llama al programa que arma las etiquetas para pegar en cada aparato."""
import subprocess
import sys
from pathlib import Path

PROGRAMA = str(Path(__file__).resolve().parent / "etiquetador.py")


def imprimir(numero, titulo, carpeta):
    """Una etiqueta con el número y el título. El programa la escribe en esa carpeta."""
    orden = f'"{sys.executable}" "{PROGRAMA}" --numero {numero} "{titulo}"'
    subprocess.run(orden, shell=True, cwd=carpeta, check=True, timeout=20,
                   capture_output=True, text=True, encoding="utf-8")
