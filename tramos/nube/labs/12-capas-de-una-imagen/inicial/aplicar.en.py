"""What is visible at the end in an image and what was left underneath. It has four gaps: each raise is replaced by your code."""
import hashlib

from piezas import MARCA, OPACA, es_marca, partir


def digest(datos):
    """Gap 1. The name of those bytes: sha256: and the SHA-256 in hexadecimal."""
    raise NotImplementedError("gap 1")


def tapar(vista, marca):
    """Gap 2. Takes out of vista (view) what that marker deletes. vista is {path: layer number}."""
    carpeta, nombre = partir(marca)
    raise NotImplementedError("gap 2")


def aplicar(capas):
    """Gap 3. The files visible at the end: {path: number of the layer it comes from}."""
    vista = {}
    for numero, capa in enumerate(capas, 1):
        raise NotImplementedError("gap 3")
    return vista


def buscar(capas, texto):
    """Gap 4. Where that text is, visible at the end or not: a list of (layer number, path)."""
    hallados = []
    for numero, capa in enumerate(capas, 1):
        raise NotImplementedError("gap 4")
    return hallados
