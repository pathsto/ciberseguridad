"""Las claves del depósito de una cooperativa ficticia que busca trufas.

Copialo a trabajo/ y completá la copia. deposito.py usa las funciones de tu copia.

Cada archivo del depósito tiene dos partes:
  la caja    el texto, cifrado con una clave de datos que es solo de ese archivo
  la ficha   qué clave maestra se usó, y la clave de datos cifrada con esa maestra
"""
import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def cifrar(clave, datos, nombre):
    """Cifra bytes con AES-GCM. Devuelve el nonce y lo cifrado, todo junto."""
    nonce = os.urandom(12)
    return nonce + AESGCM(clave).encrypt(nonce, datos, nombre.encode())


def descifrar(clave, cifrado, nombre):
    """Lo contrario de cifrar. Si algo no coincide, avisa con InvalidTag."""
    return AESGCM(clave).decrypt(cifrado[:12], cifrado[12:], nombre.encode())


def abrir(maestra, nombre, caja, ficha):
    """RESUELTA. Primero abre la clave de datos y después, con ella, la caja."""
    clave_datos = descifrar(maestra, ficha["envuelta"], nombre)
    return descifrar(clave_datos, caja, nombre).decode()


def guardar(maestra, id_maestra, nombre, texto):
    """Parte 2. Cifra un texto nuevo. Devuelve la caja y la ficha."""
    clave_datos = AESGCM.generate_key(bit_length=256)
    caja = None      # completar: el texto, cifrado con la clave de datos
    envuelta = None  # completar: la clave de datos, cifrada con la maestra
    return caja, {"maestra": id_maestra, "envuelta": envuelta}


def cambiar_maestra(vieja, nueva, id_nueva, nombre, ficha):
    """Parte 3. Devuelve la ficha para la maestra nueva. No recibe la caja."""
    return None  # completar


def cambiar_clave_de_datos(maestra, id_maestra, nombre, caja, ficha):
    """Parte 4. Devuelve una caja y una ficha con otra clave de datos."""
    return None  # completar
