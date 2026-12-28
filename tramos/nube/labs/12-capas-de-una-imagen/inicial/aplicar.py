"""Qué se ve al final en una imagen y qué quedó abajo. Tiene cuatro huecos: cada raise se reemplaza por tu código."""
import hashlib

from piezas import MARCA, OPACA, es_marca, partir


def digest(datos):
    """Hueco 1. El nombre de esos bytes: sha256: y el SHA-256 en hexadecimal."""
    raise NotImplementedError("hueco 1")


def tapar(vista, marca):
    """Hueco 2. Saca de vista lo que esa marca borra. vista es {ruta: número de capa}."""
    carpeta, nombre = partir(marca)
    raise NotImplementedError("hueco 2")


def aplicar(capas):
    """Hueco 3. Los archivos que se ven al final: {ruta: número de la capa de la que sale}."""
    vista = {}
    for numero, capa in enumerate(capas, 1):
        raise NotImplementedError("hueco 3")
    return vista


def buscar(capas, texto):
    """Hueco 4. Dónde está ese texto, se vea o no al final: lista de (número de capa, ruta)."""
    hallados = []
    for numero, capa in enumerate(capas, 1):
        raise NotImplementedError("hueco 4")
    return hallados
