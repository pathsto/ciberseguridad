"""Pone en marcha la aplicación con Waitress. / Starts the application with Waitress.

    python servir.py
"""
import os

from waitress import serve

from app import create_app
from configuracion import leer

if __name__ == "__main__":
    config = leer(os.environ)
    # Parte 3: falta servir. / Part 3: serving is missing.
    raise SystemExit("servir.py: parte 3 / part 3")
