# lotes.py. TIENE FALLAS A PROPÓSITO: no lo uses para proteger nada.
import json
import os

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

USO = b"subasta/precio/v1"


def guardar(tabla, clave, lote, texto):
    nonce = lote.to_bytes(12, "big")
    cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), str(lote).encode())
    tabla[lote] = {"lote": lote, "nonce": nonce.hex(), "cifrado": cifrado.hex()}


def leer(tabla, clave, lote):
    fila = tabla[lote]
    nonce = bytes.fromhex(fila["nonce"])
    cifrado = bytes.fromhex(fila["cifrado"])
    asociado = str(fila["lote"]).encode()
    return AESGCM(clave).decrypt(nonce, cifrado, asociado).decode()


def firmar(privada, quien, orden):
    texto = json.dumps(orden)
    return {"texto": texto, "quien": quien, "firma": privada.sign(texto.encode(), USO).hex()}


def aplicar(tabla, clave, envio, personas, usadas, hoy):
    if envio["quien"] not in personas:
        return "persona"
    persona = personas[envio["quien"]]
    try:
        persona["publica"].verify(bytes.fromhex(envio["firma"]), envio["texto"].encode(), USO)
    except InvalidSignature:
        return "firma"
    orden = json.loads(envio["texto"])
    if hoy > orden["vence"]:
        return "vencida"
    if orden["numero"] in usadas:
        return "repetida"
    guardar(tabla, clave, orden["lote"], orden["texto"])
    usadas.append(orden["numero"])
    return "acepta"
