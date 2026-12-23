"""El mismo pago ficticio, ahora con cifrado autenticado: AES-GCM.

Uso: gcm.py                   lo cifra y lo abre sin tocarlo
     gcm.py LUGAR MASCARA     cambia un byte antes de abrirlo
"""
import os
import sys

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from ctr import PAGO, cambiar, leer_numeros

if __name__ == "__main__":
    texto = PAGO.encode()
    clave = AESGCM.generate_key(bit_length=256)
    nonce = os.urandom(12)
    cifrado = AESGCM(clave).encrypt(nonce, texto, None)

    print("texto original:   ", PAGO)
    print("bytes del texto:  ", len(texto))
    print("bytes cifrados:   ", len(cifrado))
    if len(sys.argv) > 1:
        lugar, mascara = leer_numeros(len(cifrado))
        cifrado = cambiar(cifrado, lugar, mascara)

    try:
        abierto = AESGCM(clave).decrypt(nonce, cifrado, None)
    except InvalidTag:
        print("RECHAZADO: InvalidTag. No hay ningún texto para mostrar.")
    else:
        print("se descifra como: ", abierto.decode())
