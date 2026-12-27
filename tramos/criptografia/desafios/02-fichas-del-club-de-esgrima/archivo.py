# El archivo del club: fichas médicas, cuotas y cuentas. Tiene fallas a propósito: no guardes nada tuyo con esto.
import hashlib
import hmac

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

SALT = b"sala-de-armas"


def nuevo():
    """Un archivo vacío. Lo que haga falta guardar además de las tablas puede ir acá."""
    return {"fichas": {}, "cuotas": {}, "cuentas": {}}


def clave_para(datos, frase, tabla):
    """La clave de una tabla, a partir de la frase que eligió la secretaria."""
    # Para cada tabla se arma un HKDF nuevo.
    return HKDF(algorithm=hashes.SHA256(), length=32, salt=SALT, info=b"club/v1").derive(frase.encode())


def guardar(datos, clave, tabla, numero, texto):
    """Agrega una fila o reemplaza la que tenía ese número."""
    nonce = numero.to_bytes(12, "big")  # cada fila tiene su número, así no se repite
    cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), None)
    datos[tabla][str(numero)] = {"nonce": nonce.hex(), "cifrado": cifrado.hex()}


def leer(datos, clave, tabla, numero):
    """Devuelve el texto. Si la fila no es la que se guardó, la biblioteca corta con InvalidTag."""
    fila = datos[tabla][str(numero)]
    return AESGCM(clave).decrypt(bytes.fromhex(fila["nonce"]), bytes.fromhex(fila["cifrado"]), None).decode()


def alta(datos, usuario, contrasena):
    """Crea una cuenta para entrar a la página del club."""
    datos["cuentas"][usuario] = hashlib.sha256(SALT + contrasena.encode()).hexdigest()


def entra(datos, usuario, contrasena):
    """True si la contraseña es la de esa cuenta."""
    if usuario not in datos["cuentas"]:
        return False
    return hmac.compare_digest(datos["cuentas"][usuario], hashlib.sha256(SALT + contrasena.encode()).hexdigest())


if __name__ == "__main__":
    prueba = nuevo()
    clave = clave_para(prueba, "una frase de prueba", "fichas")
    guardar(prueba, clave, "fichas", 1, "Ficha de prueba")
    assert leer(prueba, clave, "fichas", 1) == "Ficha de prueba"
    alta(prueba, "prueba", "florete azul")
    assert entra(prueba, "prueba", "florete azul") and not entra(prueba, "prueba", "florete rojo")
    print("Las pruebas pasan")
