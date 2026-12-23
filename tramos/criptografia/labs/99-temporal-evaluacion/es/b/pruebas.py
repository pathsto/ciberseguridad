import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from lotes import aplicar, firmar, guardar, leer


def probar(nombre, espero, dio):
    print("bien " if dio == espero else "FALLA", nombre, "->", dio)


def leer_o_rechazo(tabla, clave, lote):
    try:
        return leer(tabla, clave, lote)
    except InvalidTag:
        return "RECHAZO"


clave = os.urandom(32)
rocio, teo = MLDSA65PrivateKey.generate(), MLDSA65PrivateKey.generate()
personas = {
    "rocio": {"publica": rocio.public_key(), "puede": ["precio"]},
    "teo": {"publica": teo.public_key(), "puede": ["traslado"]},
}
tabla, usadas = {}, []
guardar(tabla, clave, 7, "minimo=1250")
guardar(tabla, clave, 8, "minimo=3900")
probar("leer el 7", "minimo=1250", leer_o_rechazo(tabla, clave, 7))
orden = {"numero": 1, "lote": 7, "texto": "minimo=1490", "vence": "2027-04-09"}
probar("una orden de rocio", "acepta",
       aplicar(tabla, clave, firmar(rocio, "rocio", orden), personas, usadas, "2027-04-07"))
probar("leer el 7 cambiado", "minimo=1490", leer_o_rechazo(tabla, clave, 7))
