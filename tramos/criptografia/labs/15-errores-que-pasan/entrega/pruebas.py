"""Las pruebas de copias.py. Uso: pruebas.py

Cada función que empieza con prueba_ se corre sola. Si un assert no se cumple,
o aparece otro error, esa prueba FALLA.
"""
import os
import sys

import copias

# Una clave solo para probar. No es la de las copias.
CLAVE = os.urandom(32)
FECHA = "2026-11-03"


def se_rechaza(funcion, *datos):
    """True si la función corta con un error; False si devuelve algo, lo que sea."""
    try:
        funcion(*datos)
    except Exception:
        return True
    return False


def prueba_ida_y_vuelta():
    copia = copias.cifrar(CLAVE, "colada 41; 78 kg", FECHA)
    assert copias.abrir(CLAVE, copia, FECHA) == "colada 41; 78 kg"


# Escribí tus pruebas acá.


if __name__ == "__main__":
    fallas = 0
    for nombre, cosa in list(globals().items()):
        if nombre.startswith("prueba_"):
            try:
                cosa()
                print("pasa  ", nombre)
            except Exception as error:
                fallas += 1
                print("FALLA ", nombre, "-", repr(error))
    sys.exit(1 if fallas else 0)
