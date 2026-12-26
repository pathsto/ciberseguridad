"""Abre el taller en tu navegador, con los archivos de generar.py ya subidos y la cuenta de Alma puesta.

    python mirar.py sin_arreglo   la copia sin arreglar
    python mirar.py               tu taller.py

Escucha solo en 127.0.0.1, la dirección de tu propia computadora. Se corta con Ctrl+C y no deja nada guardado.
"""
import importlib
import sys
import tempfile

from flask import session

import datos
from datos import ALMA
from generar import ENVIOS
from recorrer import subir

PUERTO = 8018


def preparar(modulo, carpeta):
    datos.crear(carpeta)
    app = modulo.create_app({"CARPETA": carpeta})
    subidos = []

    @app.before_request
    def entra_alma():
        # Solo para mirar: nadie pone una cuenta así en una aplicación de verdad.
        session.setdefault("cuenta", ALMA)

    @app.get("/")
    def inicio():
        filas = "".join(
            f"<li>{envio.clave}: " + (f"<a href='/archivos/{numero}'>abrir</a>" if numero else f"no entró ({codigo})") + "</li>"
            for envio, numero, codigo in subidos)
        return ("<!doctype html><html lang=es><title>Taller</title><h1>Archivos subidos</h1>"
                f"<p>Logo: <img src='/publico/logo.png' alt='logo'></p><ul>{filas}</ul>")

    for envio in ENVIOS:
        subidos.append((envio, *subir(app, envio)))
    return app


if __name__ == "__main__":
    nombre = "sin_arreglo" if sys.argv[1:] == ["sin_arreglo"] else "taller"
    with tempfile.TemporaryDirectory() as carpeta:
        aplicacion = preparar(importlib.import_module(nombre), carpeta)
        print(f"Abrí http://127.0.0.1:{PUERTO} en tu navegador. Para cortar, Ctrl+C.", flush=True)
        aplicacion.run(host="127.0.0.1", port=PUERTO, debug=False)
