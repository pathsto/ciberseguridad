"""Marca las rutas que reciben un número de reparación y no llaman a buscar_permitida.

Uso: python3 buscador.py [carpeta]. Lee el código sin ejecutarlo. No necesita Flask.
"""
import ast
import sys
from pathlib import Path


def es_ruta(funcion):
    """¿Tiene arriba un decorador como @rutas.get(...) o @rutas.post(...)?"""
    return any(isinstance(decorador, ast.Call) and isinstance(decorador.func, ast.Attribute)
               and decorador.func.attr in ("get", "post") for decorador in funcion.decorator_list)


def recibe(funcion, nombre):
    """¿Uno de sus parámetros se llama así?"""
    return False  # Completá.


def llama_a(funcion, nombre):
    """¿En algún lugar de la función hay una llamada a una función con ese nombre?"""
    return False  # Completá.


def marcadas(carpeta):
    """Una terna por cada ruta que hay que mirar: (archivo.name, nodo.lineno, nodo.name)."""
    halladas = []
    for archivo in sorted(Path(carpeta).rglob("*.py")):
        arbol = ast.parse(archivo.read_text(encoding="utf-8"))
        for nodo in ast.walk(arbol):
            pass  # Completá: si es una función y cumple las tres condiciones, sumala a halladas.
    return halladas


if __name__ == "__main__":
    for archivo, linea, funcion in marcadas(sys.argv[1] if len(sys.argv) > 1 else "taller"):
        print(f"{archivo}:{linea} {funcion}")
