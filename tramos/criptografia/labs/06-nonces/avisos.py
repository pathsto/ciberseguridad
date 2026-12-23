"""DEMOSTRACIÓN INSEGURA: cifra dos avisos repitiendo el nonce. No lo uses para proteger nada.

Deja en trabajo/captura.txt lo que vería alguien que escucha la radio y ya
conoce el primer aviso. La clave y el segundo aviso no se guardan.

Uso: avisos.py MODO ["AVISO CONOCIDO" "AVISO SECRETO"]
     MODO es repetido  AES-CTR, los dos avisos con el mismo nonce
             nuevo     AES-CTR, un nonce nuevo para cada aviso
             gcm       AES-GCM, los dos avisos con el mismo nonce
"""
import os
import sys

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

CONOCIDO = "puesto 5: prueba de la noche, todo bien"
SECRETO = "puesto 5: nido nuevo detras del molino"


def cifrar_ctr(clave, nonce, datos):
    motor = Cipher(algorithms.AES(clave), modes.CTR(nonce)).encryptor()
    return motor.update(datos) + motor.finalize()


def cifrar_gcm(clave, nonce, datos):
    return AESGCM(clave).encrypt(nonce, datos, None)


if __name__ == "__main__":
    pedido = sys.argv[1:]
    if len(pedido) not in (1, 3) or pedido[0] not in ("repetido", "nuevo", "gcm"):
        sys.exit("Decí el modo: repetido, nuevo o gcm. Después, si querés, tus dos avisos entre comillas.")
    modo = pedido[0]
    if len(pedido) == 3:
        conocido, secreto = pedido[1], pedido[2]
    else:
        conocido, secreto = CONOCIDO, SECRETO

    clave = os.urandom(32)
    if modo == "gcm":
        cifrar, largo_nonce = cifrar_gcm, 12
    else:
        cifrar, largo_nonce = cifrar_ctr, 16
    nonce_1 = os.urandom(largo_nonce)
    nonce_2 = nonce_1
    if modo == "nuevo":
        nonce_2 = os.urandom(largo_nonce)

    cifrado_1 = cifrar(clave, nonce_1, conocido.encode())
    cifrado_2 = cifrar(clave, nonce_2, secreto.encode())
    os.makedirs("trabajo", exist_ok=True)
    with open(os.path.join("trabajo", "captura.txt"), "w", encoding="utf-8") as archivo:
        archivo.write(f"nonce 1:   {nonce_1.hex()}\n")
        archivo.write(f"cifrado 1: {cifrado_1.hex()}\n")
        archivo.write(f"nonce 2:   {nonce_2.hex()}\n")
        archivo.write(f"cifrado 2: {cifrado_2.hex()}\n")
        archivo.write(f"conocido:  {conocido}\n")
    print("Los dos avisos cifrados quedaron en trabajo/captura.txt")
    if modo == "gcm":
        # decrypt lanza InvalidTag si algo no coincide. Acá no la lanza.
        AESGCM(clave).decrypt(nonce_1, cifrado_1, None)
        AESGCM(clave).decrypt(nonce_2, cifrado_2, None)
        print("Quien tiene la clave abrió los dos avisos sin ningún error.")
