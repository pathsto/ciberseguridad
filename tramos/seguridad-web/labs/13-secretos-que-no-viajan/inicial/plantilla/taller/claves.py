"""Lee las claves del servicio de un archivo que no va a Git, con renglones NOMBRE=valor."""
from pathlib import Path

NOMBRES = ("AVISOS", "TURNOS", "REPUESTOS")  # las que usa la aplicación


def leer(ruta):
    """Un diccionario con lo que dice el archivo. Todavía no comprueba nada."""
    claves = {}
    for renglon in Path(ruta).read_text(encoding="utf-8").splitlines():
        nombre, igual, valor = renglon.partition("=")
        if igual and not nombre.startswith("#"):
            claves[nombre.strip()] = valor.strip()
    return claves
