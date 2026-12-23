"""DEMOSTRACIÓN INSEGURA: una clave sacada de un PIN. No lo uses para proteger nada.

Elige un PIN de cuatro cifras al azar, cifra una nota propia con una clave
derivada de él y después lo busca probando todos. No recibe datos de afuera.

Uso: pin.py
"""
import os
import secrets
import time

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

SALT = os.urandom(32)


def con_hkdf(pin):
    hkdf = HKDF(algorithm=hashes.SHA256(), length=32, salt=SALT, info=b"tren-vapor/v1/nota")
    return hkdf.derive(pin.encode())


def con_argon2id(pin):
    funcion = Argon2id(salt=SALT, length=32, memory_cost=19456, iterations=2, lanes=1)
    return funcion.derive(pin.encode())


if __name__ == "__main__":
    pin = f"{secrets.randbelow(10000):04d}"
    clave = con_hkdf(pin)
    nonce = os.urandom(12)
    cifrado = AESGCM(clave).encrypt(nonce, "nota de prueba".encode(), None)
    print("largo de la clave:", len(clave), "bytes")

    # Desde acá se usa solo lo que está a la vista: el salt, el info, el nonce y el texto cifrado.
    inicio = time.perf_counter()
    for numero in range(10000):
        candidato = f"{numero:04d}"
        try:
            AESGCM(con_hkdf(candidato)).decrypt(nonce, cifrado, None)
        except InvalidTag:
            continue
        break
    tardo = time.perf_counter() - inicio
    print(f"HKDF: abrió con el PIN {candidato}, en el intento {numero + 1}, en {tardo:.3f} segundos")

    # Con la función lenta no se busca: se mide un cálculo y se hace la cuenta.
    inicio = time.perf_counter()
    for vez in range(10):
        con_argon2id("0000")
    uno = (time.perf_counter() - inicio) / 10
    print(f"Argon2id: un cálculo lleva {uno:.4f} segundos; los 10000, unos {uno * 10000:.0f} segundos")
