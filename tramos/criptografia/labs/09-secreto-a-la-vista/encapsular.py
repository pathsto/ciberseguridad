"""Acuerda un secreto con ML-KEM-768 y muestra qué obtiene cada parte.

Muestra los secretos en pantalla solo para compararlos: en un programa de verdad
un secreto no se imprime.

Uso: encapsular.py          nadie toca lo que viaja
     encapsular.py LUGAR    cambia un byte del encapsulado, de 0 a 1087
     encapsular.py cortado  le quita el último byte
"""
import os
import sys

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def clave_de_mensajes(secreto):
    """Deriva del secreto una clave que se usa solo para cifrar mensajes."""
    return HKDF(algorithm=hashes.SHA256(), length=32, salt=None, info=b"avistaje: mensajes").derive(secreto)


def alterar(encapsulado, cambio):
    """Lo que hace quien está en el camino. No recibe ninguna clave."""
    if cambio == "cortado":
        return encapsulado[:-1]
    copia = bytearray(encapsulado)
    copia[int(cambio)] ^= 1
    return bytes(copia)


if __name__ == "__main__":
    cambio = sys.argv[1] if len(sys.argv) > 1 else ""
    if cambio not in ("", "cortado") and not (cambio.isdigit() and int(cambio) < 1088):
        sys.exit("Usá un lugar de 0 a 1087, la palabra cortado, o nada.")

    # La base genera sus dos claves y publica una.
    privada_base = MLKEM768PrivateKey.generate()
    publica_base = privada_base.public_key()
    print("La base publica su clave:   ", len(publica_base.public_bytes_raw()), "bytes a la vista")

    # El barco usa la clave pública para crear el secreto y encapsularlo.
    secreto_barco, encapsulado = publica_base.encapsulate()
    print("El barco manda encapsulado: ", len(encapsulado), "bytes a la vista")
    if cambio:
        encapsulado = alterar(encapsulado, cambio)
        print("En el camino lo alteran. Llegan", len(encapsulado), "bytes")

    # La base abre lo que llegó con su clave privada.
    try:
        secreto_base = privada_base.decapsulate(encapsulado)
    except ValueError:
        sys.exit("ERROR: el encapsulado no mide lo que tiene que medir. No hay secreto.")
    print("Secreto del barco:  ", secreto_barco.hex())
    print("Secreto de la base: ", secreto_base.hex())
    print("¿Son iguales?       ", secreto_barco == secreto_base)

    # El primer mensaje cifrado con una clave que sale de ese secreto.
    nonce = os.urandom(12)
    mensaje = AESGCM(clave_de_mensajes(secreto_barco)).encrypt(nonce, "dos ballenas al norte".encode(), None)
    try:
        texto = AESGCM(clave_de_mensajes(secreto_base)).decrypt(nonce, mensaje, None)
        print("La base abre el primer mensaje:", texto.decode())
    except InvalidTag:
        print("La base no puede abrir el primer mensaje: InvalidTag")
