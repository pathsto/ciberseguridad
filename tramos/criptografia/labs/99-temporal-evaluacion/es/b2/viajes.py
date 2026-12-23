# viajes.py. TIENE FALLAS A PROPÓSITO: no lo uses para proteger nada.
import json
import os

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

USO = b"funicular/viaje/v1"


def cifrar(clave, viaje, texto):
    nonce = os.urandom(12)
    cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), viaje.encode())
    return {"nonce": nonce.hex(), "cifrado": cifrado.hex()}


def cerrar(clave, privada, viaje, textos):
    partes = [cifrar(clave, viaje, texto) for texto in textos]
    acta = json.dumps({"viaje": viaje, "partes": len(partes)})
    return {"acta": acta, "firma": privada.sign(acta.encode(), USO).hex(), "partes": partes}


def abrir(clave, publica, viaje, paquete):
    try:
        publica.verify(bytes.fromhex(paquete["firma"]), paquete["acta"].encode(), USO)
    except InvalidSignature:
        return "firma"
    acta = json.loads(paquete["acta"])
    if acta["viaje"] != viaje:
        return "viaje"
    textos = []
    for parte in paquete["partes"]:
        nonce, cifrado = bytes.fromhex(parte["nonce"]), bytes.fromhex(parte["cifrado"])
        try:
            textos.append(AESGCM(clave).decrypt(nonce, cifrado, viaje.encode()).decode())
        except InvalidTag:
            return "no abre"
    return textos
