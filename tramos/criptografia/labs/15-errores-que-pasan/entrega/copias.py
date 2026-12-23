"""Copias cifradas del cuaderno de coladas.

PROGRAMA CON FALLAS PLANTADAS, para la clase. No lo uses para proteger nada.

Uso: copias.py guardar FECHA      cifra cuaderno.txt en copia-FECHA.json
     copias.py restaurar FECHA    abre esa copia y la escribe en cuaderno.txt
     copias.py codigo             da un código para que alguien retire una copia

Las copias para llevar, que se abren con una frase, las hace otro programa
con cifrar_con_frase y abrir_con_frase.
"""
import json
import os
import random
import sys

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

CARPETA = os.path.dirname(os.path.abspath(__file__))
CUADERNO = os.path.join(CARPETA, "cuaderno.txt")

# 12 bytes: el tamaño de nonce que se recomienda para AES-GCM.
NONCE = b"campanas-001"


def leer_clave():
    """La clave de las copias diarias: 32 bytes, para AES-256."""
    return bytes.fromhex("5f0c9a7be2d1483c96aa07e4b8135d2f7c61f09e3ab4d8527e10c6953bfa2d84")


def cifrar(clave, texto, fecha):
    """Cifra con AES-GCM. La fecha va como dato asociado: se comprueba al abrir."""
    cifrado = AESGCM(clave).encrypt(NONCE, texto.encode(), fecha.encode())
    return {"nonce": NONCE.hex(), "cifrado": cifrado.hex()}


def abrir(clave, copia, fecha):
    """Abre una copia. AES-GCM comprueba que nadie la haya alterado."""
    nonce = bytes.fromhex(copia["nonce"])
    cifrado = bytes.fromhex(copia["cifrado"])
    try:
        return AESGCM(clave).decrypt(nonce, cifrado, fecha.encode()).decode()
    except Exception:
        # Así una copia dañada no corta el programa.
        return ""


def clave_de_frase(frase):
    """Convierte la frase en una clave: la completa hasta los 32 bytes de AES-256."""
    return frase.encode().ljust(32, b"0")[:32]


def cifrar_con_frase(frase, texto, fecha):
    """Una copia para llevar: se abre con la frase, sin el archivo de la clave."""
    return cifrar(clave_de_frase(frase), texto, fecha)


def abrir_con_frase(frase, copia, fecha):
    return abrir(clave_de_frase(frase), copia, fecha)


def nuevo_codigo():
    """Un código de 32 dígitos hexadecimales al azar: 128 bits."""
    return "".join(random.choice("0123456789abcdef") for _ in range(32))


def archivo_de(fecha):
    return os.path.join(CARPETA, f"copia-{fecha}.json")


def guardar(fecha):
    with open(CUADERNO, encoding="utf-8") as archivo:
        texto = archivo.read()
    copia = cifrar(leer_clave(), texto, fecha)
    with open(archivo_de(fecha), "w", encoding="utf-8") as archivo:
        json.dump(copia, archivo)
    print(f"Copia guardada: copia-{fecha}.json")


def restaurar(fecha):
    with open(archivo_de(fecha), encoding="utf-8") as archivo:
        copia = json.load(archivo)
    texto = abrir(leer_clave(), copia, fecha)
    with open(CUADERNO, "w", encoding="utf-8") as archivo:
        archivo.write(texto)
    print(f"Cuaderno restaurado. Renglones: {len(texto.splitlines())}")


if __name__ == "__main__":
    pedido = sys.argv[1:]
    if len(pedido) == 2 and pedido[0] == "guardar":
        guardar(pedido[1])
    elif len(pedido) == 2 and pedido[0] == "restaurar":
        restaurar(pedido[1])
    elif pedido == ["codigo"]:
        print(nuevo_codigo())
    else:
        sys.exit("Uso: copias.py guardar FECHA | restaurar FECHA | codigo")
