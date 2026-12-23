# Lo que comparten los demás programas. No hace falta cambiarlo.
import json
import os
import sys

try:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey, MLDSA65PublicKey
except ImportError:
    sys.exit("No encuentro ML-DSA en la biblioteca cryptography. Mirá «Si algo falla» en el README.")

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trabajo", "claves")

# Para qué se firma. Es el parámetro context de ML-DSA.
ORDEN = b"riego/orden/v1"
SIMULACRO = b"riego/simulacro/v1"


def firmar(privada, texto, clave, uso=ORDEN):
    """Arma un mensaje: el texto, el nombre de la clave que dice usar y la firma."""
    firma = privada.sign(texto.encode(), uso)
    return {"texto": texto, "clave": clave, "firma": firma.hex()}


def firma_pasa(publica, mensaje, uso=ORDEN):
    """True si esa clave pública confirma la firma de esos bytes para ese uso."""
    try:
        publica.verify(bytes.fromhex(mensaje["firma"]), mensaje["texto"].encode(), uso)
        return True
    except InvalidSignature:
        return False


def pasa_con_la_lista(mensaje, permitidas):
    """Busca la clave en la lista del agente. Lo que traiga el mensaje no cuenta."""
    if mensaje["clave"] not in permitidas:
        return False
    return firma_pasa(permitidas[mensaje["clave"]], mensaje)


def abrir(*partes):
    ruta = os.path.join(CARPETA, *partes)
    if not os.path.exists(ruta):
        sys.exit("Faltan las claves. Corré primero: python claves.py")
    with open(ruta, encoding="utf-8") as archivo:
        return archivo.read()


def leer_privada(quien):
    return MLDSA65PrivateKey.from_seed_bytes(bytes.fromhex(abrir("privadas", quien + ".txt").strip()))


def leer_permitidas():
    lista = json.loads(abrir("agente", "permitidas.json"))
    return {quien: MLDSA65PublicKey.from_public_bytes(bytes.fromhex(clave)) for quien, clave in lista.items()}
