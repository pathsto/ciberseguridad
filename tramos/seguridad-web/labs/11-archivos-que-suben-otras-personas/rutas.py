"""Dónde cae un nombre cuando se une a una carpeta. No necesita Flask y no escribe ningún archivo."""
import os
import tempfile

NOMBRES = ["radio.png", "../logo.png", "2026/../radio.png", "../fotos-viejas/radio.png", "/otra/radio.png",
           "....//logo.png"]


def esta_adentro(carpeta, destino):
    """Compara las partes de la ruta, no sus letras. Las dos ya vienen resueltas."""
    try:
        return os.path.commonpath([carpeta, destino]) == carpeta
    except ValueError:  # En Windows, dos discos distintos.
        return False


with tempfile.TemporaryDirectory() as raiz:
    raiz = os.path.realpath(raiz)
    fotos = os.path.join(raiz, "publica", "fotos")

    def mostrar(nombre):
        destino = os.path.realpath(os.path.join(fotos, nombre))
        dentro_de_raiz = esta_adentro(raiz, destino)
        cae = os.path.relpath(destino, raiz).replace(os.sep, "/") if dentro_de_raiz else "fuera de la aplicación"
        empieza = "sí" if destino.startswith(fotos) else "no"
        adentro = "sí" if esta_adentro(fotos, destino) else "no"
        print(f"{nombre:<28} {cae:<32} {empieza:<14} {adentro}")

    print(f"{'nombre':<28} {'cae en':<32} {'mismas letras':<14} adentro")
    for nombre in NOMBRES:
        mostrar(nombre)
    print("\nBorrando «../» una vez, en lugar de comprobar:")
    mostrar(NOMBRES[-1].replace("../", ""))
