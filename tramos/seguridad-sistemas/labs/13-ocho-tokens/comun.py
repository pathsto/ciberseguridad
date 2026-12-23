# Lo que comparten los demás programas. No hace falta cambiarlo.
import json
import os
import sys

# Con quién habla la aplicación. En un caso real salen de su configuración, nunca del token.
EMISOR = "https://entrada.example/remo"
CLIENTE = "botes"

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trabajo")


def abrir(nombre):
    ruta = os.path.join(CARPETA, nombre)
    if not os.path.exists(ruta):
        sys.exit("Faltan los tokens. Corré primero: python proveedor.py")
    with open(ruta, encoding="utf-8") as archivo:
        return archivo.read()


def leer_intento():
    """El nonce que la aplicación mandó y los ocho tokens que llegaron, por letra."""
    return json.loads(abrir("intento.json"))
