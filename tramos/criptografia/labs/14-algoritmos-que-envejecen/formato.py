# El formato de las fichas, versiones 1 y 2, y las claves de prueba. No hace falta cambiarlo.
import json
import os
import sys

try:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
    from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey, MLDSA65PublicKey
except ImportError:
    sys.exit("No encuentro ML-DSA en la biblioteca cryptography. Mirá «Si algo falla» en el README.")

TRABAJO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trabajo")
CLAVES = os.path.join(TRABAJO, "claves")
VIEJO = os.path.join(TRABAJO, "archivo-v1")
NUEVO = os.path.join(TRABAJO, "archivo-v2")

# Para qué se firma en la versión 2. Es el parámetro context de ML-DSA.
USO = b"excavacion/ficha/v2"


def firmar_v1(privada, datos):
    """Versión 1: firma con Ed25519, una curva elíptica."""
    return {"version": 1, "datos": datos, "firma": privada.sign(datos.encode()).hex()}


def firmar_v2(privada, datos):
    """Versión 2: firma con ML-DSA-65, poscuántica."""
    return {"version": 2, "datos": datos, "firma": privada.sign(datos.encode(), USO).hex()}


def firma_pasa(ficha, publicas):
    """Comprueba la firma con el algoritmo de la versión que dice la ficha.

    publicas es un diccionario: publicas[1] es la clave de la versión 1 y publicas[2], la de la 2.
    """
    try:
        firma = bytes.fromhex(ficha["firma"])
        datos = ficha["datos"].encode()
        if ficha["version"] == 1:
            publicas[1].verify(firma, datos)
        elif ficha["version"] == 2:
            publicas[2].verify(firma, datos, USO)
        else:
            return False
        return True
    except (InvalidSignature, ValueError):
        return False


def crear_claves():
    return {1: Ed25519PrivateKey.generate(), 2: MLDSA65PrivateKey.generate()}


def las_publicas(privadas):
    return {version: privada.public_key() for version, privada in privadas.items()}


def guardar_claves(privadas):
    os.makedirs(CLAVES, mode=0o700)
    for version, privada in privadas.items():
        ruta = os.path.join(CLAVES, f"privada-v{version}.txt")
        with open(ruta, "w", encoding="utf-8") as archivo:
            os.chmod(ruta, 0o600)  # en Linux y macOS, solo tu usuario la puede leer
            archivo.write(privada.private_bytes_raw().hex() + "\n")


def leer_claves():
    crudas = {}
    for version in (1, 2):
        ruta = os.path.join(CLAVES, f"privada-v{version}.txt")
        if not os.path.exists(ruta):
            sys.exit("Faltan las fichas. Corré primero: python crear_fichas.py")
        with open(ruta, encoding="utf-8") as archivo:
            crudas[version] = bytes.fromhex(archivo.read().strip())
    return {1: Ed25519PrivateKey.from_private_bytes(crudas[1]), 2: MLDSA65PrivateKey.from_seed_bytes(crudas[2])}


def guardar_ficha(carpeta, nombre, ficha):
    os.makedirs(carpeta, exist_ok=True)
    with open(os.path.join(carpeta, nombre), "w", encoding="utf-8") as archivo:
        json.dump(ficha, archivo, ensure_ascii=False, indent=2)


def leer_ficha(carpeta, nombre):
    with open(os.path.join(carpeta, nombre), encoding="utf-8") as archivo:
        return json.load(archivo)
