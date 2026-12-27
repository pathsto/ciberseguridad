# Lo mismo que simulador.py, con la biblioteca cryptography. Para usarlo, cambiá el import de cambiar.py
# y el de tus pruebas. Es optativo: las funciones se llaman igual y reciben lo mismo.
import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.hpke import AEAD, KDF, KEM, MLKEM768X25519PrivateKey, Suite

SUITE = Suite(KEM.MLKEM768_X25519, KDF.HKDF_SHA256, AEAD.AES_256_GCM)


class NoAbre(Exception):
    """La clave no es, la etiqueta es otra o lo guardado está dañado."""


class Maestra:
    def __init__(self, version):
        self.version = version  # 1: RSA-2048. 2: híbrida, ML-KEM-768 con X25519
        if version == 1:
            self.privada = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        else:
            self.privada = MLKEM768X25519PrivateKey(MLKEM768PrivateKey.generate(), X25519PrivateKey.generate())


def _oaep(etiqueta):
    return padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=etiqueta.encode())


def nueva_clave():
    return AESGCM.generate_key(bit_length=256)


def cifrar(clave, datos, etiqueta):
    nonce = os.urandom(12)
    return (nonce + AESGCM(clave).encrypt(nonce, datos, etiqueta.encode())).hex()


def descifrar(clave, caja, etiqueta):
    try:
        todo = bytes.fromhex(caja)
        return AESGCM(clave).decrypt(todo[:12], todo[12:], etiqueta.encode())
    except (InvalidTag, ValueError):
        raise NoAbre(etiqueta) from None


def envolver(maestra, clave, etiqueta):
    publica = maestra.privada.public_key()
    if maestra.version == 1:
        return publica.encrypt(clave, _oaep(etiqueta)).hex()
    return SUITE.encrypt(clave, publica, info=etiqueta.encode()).hex()


def desenvolver(maestra, sobre, etiqueta):
    try:
        if maestra.version == 1:
            return maestra.privada.decrypt(bytes.fromhex(sobre), _oaep(etiqueta))
        return SUITE.decrypt(bytes.fromhex(sobre), maestra.privada, info=etiqueta.encode())
    except (InvalidTag, ValueError):
        raise NoAbre(etiqueta) from None
