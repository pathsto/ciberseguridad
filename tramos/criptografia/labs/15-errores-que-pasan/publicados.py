"""Pasa por tu programa los 81 casos ModifiedTag de AES-GCM de Wycheproof.

Uso: publicados.py                 usa la función abrir de trabajo/copias.py
     publicados.py ARCHIVO         usa la de otro archivo
     publicados.py --biblioteca    le pregunta directo a cryptography

Cada caso trae el tag cambiado: hay que rechazarlo. Con cada uno va un control,
el mismo texto cifrado con el tag correcto: tiene que abrir.
"""
import json
import os
import runpy
import sys

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

CASOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wycheproof", "aes_gcm_ModifiedTag.json")


def leer_casos():
    with open(CASOS, encoding="utf-8") as archivo:
        grupos = json.load(archivo)["testGroups"]
    return [caso for grupo in grupos for caso in grupo["tests"]]


def con_la_biblioteca(clave, copia, fecha):
    nonce, cifrado = bytes.fromhex(copia["nonce"]), bytes.fromhex(copia["cifrado"])
    return AESGCM(clave).decrypt(nonce, cifrado, fecha.encode()).decode()


def contar(abrir):
    """Devuelve cuántos alterados devolvieron algo y cuántos controles abrieron bien."""
    aceptados = abiertos = 0
    for caso in leer_casos():
        clave, nonce = bytes.fromhex(caso["key"]), bytes.fromhex(caso["iv"])
        texto = bytes.fromhex(caso["msg"])
        correcto = AESGCM(clave).encrypt(nonce, texto, b"").hex()
        alterado = caso["ct"] + caso["tag"]
        # Los datos asociados de estos casos están vacíos: por eso la fecha es "".
        try:
            abrir(clave, {"nonce": caso["iv"], "cifrado": alterado}, "")
            aceptados += 1
        except (Exception, SystemExit):
            pass
        try:
            abiertos += abrir(clave, {"nonce": caso["iv"], "cifrado": correcto}, "") == texto.decode()
        except (Exception, SystemExit):
            pass
    return aceptados, abiertos


if __name__ == "__main__":
    pedido = sys.argv[1] if len(sys.argv) > 1 else os.path.join("trabajo", "copias.py")
    if pedido == "--biblioteca":
        abrir = con_la_biblioteca
    elif os.path.exists(pedido):
        abrir = runpy.run_path(pedido)["abrir"]
    else:
        sys.exit(f"No encuentro {pedido}. Corré esto desde la carpeta del laboratorio.")
    total = len(leer_casos())
    aceptados, abiertos = contar(abrir)
    print(f"casos con el tag alterado: {total}")
    print(f"  rechazados: {total - aceptados}")
    print(f"  aceptados:  {aceptados}")
    print(f"controles con el tag correcto: {total}")
    print(f"  abren bien: {abiertos}")
    sys.exit(0 if aceptados == 0 and abiertos == total else 1)
