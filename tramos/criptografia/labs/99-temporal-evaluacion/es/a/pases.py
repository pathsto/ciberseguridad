# pases.py. TIENE FALLAS A PROPÓSITO: no lo uses para proteger nada.
import hashlib
import hmac
import json
import os

SALT = os.urandom(16)


def lenta(contrasena, salt):
    return hashlib.scrypt(contrasena.encode(), salt=salt, n=2**17, r=8, p=1,
                          maxmem=256 * 1024 * 1024, dklen=32).hex()


def alta(tabla, cuenta, contrasena):
    tabla[cuenta] = {"salt": SALT.hex(), "resultado": lenta(contrasena, SALT)}


def entra(tabla, cuenta, contrasena):
    if cuenta not in tabla:
        return False
    registro = tabla[cuenta]
    resultado = lenta(contrasena, bytes.fromhex(registro["salt"]))
    return hmac.compare_digest(resultado, registro["resultado"])


def marca(clave, cuenta, vence):
    texto = json.dumps([cuenta, vence])
    return hmac.new(clave, texto.encode(), hashlib.sha256).hexdigest()


def dar_pase(clave, cuenta, sala, vence):
    return {"cuenta": cuenta, "sala": sala, "vence": vence,
            "mac": marca(clave, cuenta, vence)}


def pase_vale(clave, pase, hoy):
    esperada = marca(clave, pase["cuenta"], pase["vence"])
    return hmac.compare_digest(esperada, pase["mac"]) and hoy <= pase["vence"]


def dar_enlace(clave, cuenta, vence):
    return {"cuenta": cuenta, "vence": vence, "mac": marca(clave, cuenta, vence)}


def enlace_vale(clave, enlace, hoy):
    esperada = marca(clave, enlace["cuenta"], enlace["vence"])
    return hmac.compare_digest(esperada, enlace["mac"]) and hoy <= enlace["vence"]
