# Lo que usan los demás programas: cifrar, firmar y calcular huellas. No hace falta cambiarlo.
import hashlib
import sys

try:
    from cryptography.exceptions import InvalidSignature, InvalidTag
    from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey, MLDSA65PublicKey
    from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
    from cryptography.hazmat.primitives.hpke import AEAD, KDF, KEM, MLKEM768X25519PrivateKey, Suite
except ImportError:
    sys.exit("No encuentro HPKE y ML-DSA en la biblioteca cryptography. Mirá «Si algo falla» en el README.")

SUITE = Suite(KEM.MLKEM768_X25519, KDF.HKDF_SHA256, AEAD.AES_256_GCM)
INFO = b"rompecabezas/molde/v1"

# Para qué se firma. Es el parámetro context de ML-DSA.
ORDEN = b"rompecabezas/orden/v1"
MUESTRA = b"rompecabezas/muestra/v1"


class Rechazo(Exception):
    """Un rechazo con su motivo: raise Rechazo("vencida") corta y avisa por qué."""


def crear_clave_de_sierra():
    """Una clave privada híbrida, con sus dos partes, y su pública."""
    privada = MLKEM768X25519PrivateKey(MLKEM768PrivateKey.generate(), X25519PrivateKey.generate())
    return privada, privada.public_key()


def cifrar(texto, publica_agente):
    """Cifra con HPKE para quien tiene la clave privada del agente."""
    return SUITE.encrypt(texto.encode(), publica_agente, info=INFO).hex()


def descifrar(cifrado, privada_agente):
    try:
        return SUITE.decrypt(bytes.fromhex(cifrado), privada_agente, info=INFO).decode()
    except InvalidTag:
        raise Rechazo("no abre") from None


def firmar(texto, privada, uso=ORDEN):
    return privada.sign(texto.encode(), uso).hex()


def firma_pasa(texto, firma, publica, uso=ORDEN):
    """True si esa clave pública confirma la firma de ese texto para ese uso."""
    try:
        MLDSA65PublicKey.from_public_bytes(bytes.fromhex(publica)).verify(bytes.fromhex(firma), texto.encode(), uso)
        return True
    except InvalidSignature:
        return False


def publica_de(privada):
    return privada.public_key().public_bytes_raw().hex()


def huella(texto):
    """El SHA-256 de un texto."""
    return hashlib.sha256(texto.encode()).hexdigest()
