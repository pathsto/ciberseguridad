"""El primer caso del apéndice A del RFC 5869, para completar.

Copialo a trabajo/ y completá los cinco datos en la copia.

Uso: caso.py
"""
import sys

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

# Los cuatro que van entre comillas se copian en hexadecimal, sin el 0x del comienzo.
# Un valor largo puede ocupar varios renglones: para eso son las comillas triples.
IKM = """"""
SALT = """"""
INFO = """"""
LARGO = 0
OKM = """"""

if __name__ == "__main__":
    if not (IKM and SALT and INFO and LARGO and OKM):
        sys.exit("Faltan datos: completá IKM, SALT, INFO, LARGO y OKM con los del RFC.")
    hkdf = HKDF(algorithm=hashes.SHA256(), length=LARGO,
                salt=bytes.fromhex(SALT), info=bytes.fromhex(INFO))
    salida = hkdf.derive(bytes.fromhex(IKM))
    print("salida:   ", salida.hex())
    print("coincide: ", salida == bytes.fromhex(OKM))
