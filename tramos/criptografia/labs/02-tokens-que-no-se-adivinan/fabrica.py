"""Dos maneras de fabricar un token de 32 caracteres."""
import random
import secrets


def con_semilla(semilla):
    """INSEGURO, solo para la demostración: la misma semilla da el mismo token."""
    generador = random.Random(semilla)
    # 128 bits escritos con 32 dígitos hexadecimales, con ceros adelante.
    return format(generador.getrandbits(128), "032x")


def con_secrets():
    """16 bytes (128 bits) de la fuente del sistema operativo."""
    return secrets.token_hex(16)
