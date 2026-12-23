"""Canal de copias de la editorial ficticia Tinta Lenta. Datos inventados."""
import hashlib
import json

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.hpke import AEAD, KDF, KEM, Suite

SUITE = Suite(KEM.MLKEM768_X25519, KDF.HKDF_SHA256, AEAD.AES_256_GCM)
INFO = b"tinta-lenta/copia/v1"
USO_REGISTRO = b"tinta-lenta/registro/v1"
USO_ORDEN = b"tinta-lenta/orden/v1"


class Rechazo(Exception):
    pass


def huella(datos):
    return hashlib.sha256(datos).hexdigest()


def copiar(publica_editorial, privada_agente, numero, fecha, datos):
    copia = SUITE.encrypt(datos, publica_editorial, info=INFO)
    texto = json.dumps({"numero": numero, "fecha": fecha, "para": "editorial", "hash": huella(copia)})
    return copia, {"texto": texto, "firma": privada_agente.sign(texto.encode(), USO_REGISTRO).hex()}


def abrir(privada_editorial, copia):
    return SUITE.decrypt(copia, privada_editorial, info=INFO)


def ordenar(privada, clave, numero, para, vence, datos, uso=USO_ORDEN):
    texto = json.dumps({"numero": numero, "para": para, "vence": vence, "hash": huella(datos)})
    return {"clave": clave, "texto": texto, "firma": privada.sign(texto.encode(), uso).hex()}


def restaurar(orden, datos, permitidas, archivo_usados, destino, yo, hoy):
    publica = permitidas.get(orden["clave"])
    if publica is None:
        raise Rechazo("clave no permitida")
    try:
        publica.verify(bytes.fromhex(orden["firma"]), orden["texto"].encode(), USO_ORDEN)
    except InvalidSignature:
        raise Rechazo("firma")
    o = json.loads(orden["texto"])
    if o["para"] != yo:
        raise Rechazo("otro destinatario")
    if hoy > o["vence"]:
        raise Rechazo("vencida")
    usados = json.loads(archivo_usados.read_text()) if archivo_usados.exists() else []
    if o["numero"] in usados:
        raise Rechazo("repetida")
    if huella(datos) != o["hash"]:
        raise Rechazo("otros datos")
    archivo_usados.write_text(json.dumps(usados + [o["numero"]]))
    destino.write_bytes(datos)
