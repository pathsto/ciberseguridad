"""Qué se ve al final en una imagen y qué quedó abajo. El programa completo."""
import hashlib

from piezas import MARCA, OPACA, es_marca, partir


def digest(datos):
    """Hueco 1. El nombre de esos bytes: sha256: y el SHA-256 en hexadecimal."""
    return "sha256:" + hashlib.sha256(datos).hexdigest()


def tapar(vista, marca):
    """Hueco 2. Saca de vista lo que esa marca borra. vista es {ruta: número de capa}."""
    carpeta, nombre = partir(marca)
    borrado = carpeta + nombre[len(MARCA):]
    for ruta in list(vista):
        if nombre == OPACA:
            sale = ruta.startswith(carpeta)
        else:
            sale = ruta == borrado or ruta.startswith(borrado + "/")
        if sale:
            del vista[ruta]


def aplicar(capas):
    """Hueco 3. Los archivos que se ven al final: {ruta: número de la capa de la que sale}."""
    vista = {}
    for numero, capa in enumerate(capas, 1):
        for ruta in capa:
            if es_marca(ruta):
                tapar(vista, ruta)
        for ruta in capa:
            if not es_marca(ruta):
                vista[ruta] = numero
    return vista


def buscar(capas, texto):
    """Hueco 4. Dónde está ese texto, se vea o no al final: lista de (número de capa, ruta)."""
    hallados = []
    for numero, capa in enumerate(capas, 1):
        for ruta, contenido in capa.items():
            if texto in contenido:
                hallados.append((numero, ruta))
    return hallados
