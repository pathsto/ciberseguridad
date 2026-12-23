# Hace de proveedor de identidad en tu máquina: emite ocho tokens de prueba.
# Los mezcla en cada corrida y no guarda cuál es cuál ni las claves privadas.
import json
import os
import random
import secrets
import sys
import time

try:
    import jwt
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import ec
except ImportError:
    sys.exit("No encuentro PyJWT o cryptography. Mirá «Si algo falla» en el README.")

from comun import CARPETA, CLIENTE, EMISOR

HORA, DIA = 3600, 24 * 3600


def clave_nueva():
    return ec.generate_private_key(ec.SECP384R1())  # la curva P-384


def publica_en_texto(privada):
    formato = serialization.PublicFormat.SubjectPublicKeyInfo
    return privada.public_key().public_bytes(serialization.Encoding.PEM, formato).decode()


def emitir(privada, nonce, tipo="JWT", algoritmo="ES384", **cambios):
    """Un token bueno, salvo por lo que se pida cambiar. Un campo en None se saca."""
    ahora = int(time.time())
    campos = {"iss": EMISOR, "sub": "r-2071", "aud": CLIENTE, "iat": ahora, "exp": ahora + 30 * DIA, "nonce": nonce}
    campos.update(cambios)
    campos = {nombre: valor for nombre, valor in campos.items() if valor is not None}
    return jwt.encode(campos, privada, algorithm=algoritmo, headers={"kid": "entrada-1", "typ": tipo})


def ocho(privada, ajena, nonce):
    ahora = int(time.time())
    return [
        emitir(privada, nonce),
        emitir(privada, nonce, tipo=None, aud=[CLIENTE], exp=ahora + 29 * DIA),
        emitir(privada, nonce, iat=ahora - DIA - HORA, exp=ahora - DIA),
        emitir(privada, nonce, aud="regatas"),
        emitir(privada, nonce, iss="https://entrada.example/vela"),
        emitir(ajena, nonce),
        emitir(privada, secrets.token_urlsafe(12)),
        emitir(privada, nonce, tipo="at+jwt", client_id=CLIENTE, scope="reservas:leer", jti=secrets.token_hex(6)),
    ]


if __name__ == "__main__":
    if os.path.exists(os.path.join(CARPETA, "intento.json")):
        sys.exit("Ya hay tokens en trabajo/. Para empezar de nuevo, borrá trabajo/intento.json.")
    os.makedirs(CARPETA, exist_ok=True)
    privada, nonce = clave_nueva(), secrets.token_urlsafe(12)
    tokens = ocho(privada, clave_nueva(), nonce)
    random.shuffle(tokens)
    with open(os.path.join(CARPETA, "clave-publica.pem"), "w", encoding="utf-8") as archivo:
        archivo.write(publica_en_texto(privada))
    with open(os.path.join(CARPETA, "intento.json"), "w", encoding="utf-8") as archivo:
        json.dump({"nonce": nonce, "tokens": dict(zip("ABCDEFGH", tokens))}, archivo, indent=2)
    print("Clave pública del proveedor en trabajo/clave-publica.pem")
    print("Ocho tokens, de la A a la H, en trabajo/intento.json")
