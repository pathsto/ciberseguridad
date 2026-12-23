"""Prueba huella.py y marca.py con textos al azar. Uso: python3 revisar.py"""
import os
import sys

carpeta = os.path.dirname(os.path.abspath(__file__))
for modulo in ("base64", "hashlib", "hmac", "secrets"):
    if os.path.exists(os.path.join(carpeta, modulo + ".py")):
        sys.exit(f"Hay un archivo tuyo llamado {modulo}.py: tapa al módulo de Python. Cambiale el nombre.")

import contextlib
import hashlib
import hmac
import importlib
import io
import secrets

# Python -I no busca en la carpeta del programa.
if carpeta not in sys.path:
    sys.path.insert(0, carpeta)

fallas = 0


def anotar(bien, que, pista=""):
    global fallas
    if bien:
        print("bien   " + que)
    else:
        fallas += 1
        print("falta  " + que + (". " + pista if pista else ""))


def cargar(nombre):
    """Importa el archivo de quien estudia, sin mostrar lo que imprime."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return importlib.import_module(nombre)
    except Exception as error:
        pista = "Correlo solo para ver en qué línea"
        if "NoneType" in str(error):
            pista = "Puede que una función todavía devuelva None"
        anotar(False, f"{nombre}.py no termina: {type(error).__name__}: {error}", pista)
        return None


def probar(funcion, *datos):
    try:
        return funcion(*datos)
    except Exception as error:
        return f"{type(error).__name__}: {error}"


texto = "Socia " + secrets.token_hex(4)

if os.path.exists(os.path.join(carpeta, "huella.py")):
    mio = cargar("huella")
    if mio:
        esperado = hashlib.sha256(texto.encode()).hexdigest()
        anotar(probar(mio.huella, texto) == esperado, "huella.py calcula el SHA-256 de un texto cualquiera")
        nueva = hashlib.sha256(mio.cambiado.encode()).hexdigest()
        anotar(mio.referencia == nueva, "huella.py reemplaza la referencia por la del peso cambiado",
               "Es el hash de cambiado, no el de guardado")
else:
    anotar(False, "no encuentro huella.py en esta carpeta")

if os.path.exists(os.path.join(carpeta, "marca.py")):
    mio = cargar("marca")
    if mio:
        clave = secrets.token_bytes(32)
        obtenido = probar(mio.marca, texto, clave)
        pista = ""
        if obtenido is None:
            pista = "La función marca todavía devuelve None"
        elif obtenido == hashlib.sha256(texto.encode()).hexdigest():
            pista = "Es un hash común: no usaste la clave"
        elif obtenido == probar(mio.marca, texto, secrets.token_bytes(32)):
            pista = "Da lo mismo con cualquier clave: usá con_clave, no la variable clave"
        anotar(obtenido == hmac.new(clave, texto.encode(), hashlib.sha256).hexdigest(),
               "marca.py calcula el HMAC-SHA-256 con la clave que recibe", pista)
else:
    anotar(False, "no encuentro marca.py en esta carpeta")

print("Programas comprobados." if not fallas else "Corregí lo que falta y volvé a correrlo.")
sys.exit(1 if fallas else 0)
