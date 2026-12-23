"""DEMOSTRACIÓN INSEGURA: AES-CTR solo. No lo uses para proteger nada.

Cifra un pago ficticio, cambia un byte del texto cifrado sin usar la clave
y descifra el resultado.

Uso: ctr.py LUGAR MASCARA     por ejemplo: ctr.py 6 8
"""
import os
import sys

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

PAGO = "monto=0100 pesos; octubre"


def cifrar(clave, nonce, datos):
    motor = Cipher(algorithms.AES(clave), modes.CTR(nonce)).encryptor()
    return motor.update(datos) + motor.finalize()


def descifrar(clave, nonce, cifrado):
    motor = Cipher(algorithms.AES(clave), modes.CTR(nonce)).decryptor()
    return motor.update(cifrado) + motor.finalize()


def cambiar(datos, lugar, mascara):
    """Devuelve una copia con un solo byte cambiado. No usa la clave."""
    copia = bytearray(datos)
    copia[lugar] = copia[lugar] ^ mascara
    return bytes(copia)


def leer_numeros(largo):
    """Lee LUGAR y MASCARA de la terminal y revisa que sirvan."""
    try:
        lugar, mascara = int(sys.argv[1]), int(sys.argv[2])
    except (IndexError, ValueError):
        sys.exit("Faltan dos números: el lugar y la máscara. Por ejemplo: 6 8")
    if not 0 <= lugar < largo:
        sys.exit(f"El lugar va de 0 a {largo - 1}.")
    if not 0 <= mascara <= 255:
        sys.exit("La máscara va de 0 a 255. Con 0 no cambia nada.")
    return lugar, mascara


if __name__ == "__main__":
    texto = PAGO.encode()
    lugar, mascara = leer_numeros(len(texto))

    clave = os.urandom(32)
    nonce = os.urandom(16)
    cifrado = cifrar(clave, nonce, texto)
    alterado = cambiar(cifrado, lugar, mascara)

    print("texto original:   ", PAGO)
    print("texto cifrado:    ", cifrado.hex(" "))
    print("cifrado alterado: ", alterado.hex(" "))
    print("se descifra como: ", descifrar(clave, nonce, alterado).decode(errors="replace"))
