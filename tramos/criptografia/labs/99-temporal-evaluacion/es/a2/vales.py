# vales.py. TIENE FALLAS A PROPÓSITO: no lo uses para proteger nada.
import hashlib
import hmac
import json
import os


def calcular(contrasena, salt):
    return hashlib.sha256(salt + contrasena.encode()).hexdigest()


def alta(tabla, cuenta, contrasena):
    salt = os.urandom(16)
    tabla[cuenta] = {"salt": salt.hex(), "resultado": calcular(contrasena, salt)}


def entra(tabla, cuenta, contrasena):
    if cuenta not in tabla:
        return False
    registro = tabla[cuenta]
    resultado = calcular(contrasena, bytes.fromhex(registro["salt"]))
    return hmac.compare_digest(resultado, registro["resultado"])


def marca(clave, vale):
    texto = json.dumps([vale["numero"], vale["cuenta"], vale["juego"], vale["vence"]])
    return hmac.new(clave, texto.encode(), hashlib.sha256).hexdigest()


def dar_vale(clave, numero, cuenta, juego, vence):
    vale = {"numero": numero, "cuenta": cuenta, "juego": juego, "vence": vence}
    vale["mac"] = marca(clave, vale)
    return vale


def canjear(clave, vale, usados, hoy):
    if vale["numero"] in usados:
        return "repetido"
    usados.append(vale["numero"])
    if "mac" in vale and not hmac.compare_digest(marca(clave, vale), vale["mac"]):
        return "mac"
    if hoy > vale["vence"]:
        return "vencido"
    return "acepta"
