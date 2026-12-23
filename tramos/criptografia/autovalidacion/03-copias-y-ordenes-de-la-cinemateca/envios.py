# Optativo. Arma con la biblioteca cryptography los envíos del desafío y muestra qué da cada comprobación.
# Las claves son nuevas en cada corrida: cambian los hashes, no los resultados.
#   python envios.py             muestra los resultados
#   python envios.py --guardar   además escribe llegadas-nuevas.json, con la forma de llegadas.json
import hashlib
import json
import sys

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
from cryptography.hazmat.primitives.hpke import AEAD, KDF, KEM, MLKEM768X25519PrivateKey, Suite

SUITE = Suite(KEM.MLKEM768_X25519, KDF.HKDF_SHA256, AEAD.AES_256_GCM)
INFO = b"cinemateca/copia/v1"
PROYECTAR = b"cinemateca/proyectar/v1"  # el uso que comprueba la sala
SONIDO = b"cinemateca/sonido/v1"        # otro uso: pruebas de sonido, que no pasan ninguna película


def clave_de_sala():
    return MLKEM768X25519PrivateKey(MLKEM768PrivateKey.generate(), X25519PrivateKey.generate())


def cifrar(texto, privada_de_la_sala):
    """Cifra una copia. De la clave de la sala usa solo la parte pública."""
    return SUITE.encrypt(texto.encode(), privada_de_la_sala.public_key(), info=INFO)


def pasa(publica, firma, texto, uso=PROYECTAR):
    try:
        publica.verify(firma, texto, uso)
        return True
    except InvalidSignature:
        return False


def abre(copia, privada):
    try:
        SUITE.decrypt(copia, privada, info=INFO)
        return True
    except InvalidTag:
        return False


sala3, sala3_vieja, sala5 = clave_de_sala(), clave_de_sala(), clave_de_sala()
firmas = {quien: MLDSA65PrivateKey.generate() for quien in ("programacion-1", "programacion-2", "tecnica-1", "ajena")}
LISTA = {quien: firmas[quien].public_key() for quien in ("programacion-1", "programacion-2", "tecnica-1")}
llegadas = {}


def enviar(nombre, copia, dice, firmo, uso=PROYECTAR, llega=None, adjunta=False, **cambios):
    """Firma una orden para esa copia y anota qué comprueba la sala 3 con lo que llega."""
    orden = {"numero": 0, "sala": "sala-3", "desde": "2027-08-06", "hasta": "2027-08-09",
             "sha256": hashlib.sha256(copia).hexdigest()}
    orden.update(cambios)
    texto = json.dumps(orden).encode()
    firma = firmas[firmo].sign(texto, uso)
    llega = copia if llega is None else llega
    llegadas[nombre] = {
        "orden": orden,
        "dice_ser": dice,
        "pasa_con": [quien for quien, publica in LISTA.items() if pasa(publica, firma, texto)],
        "pasa_con_la_clave_adjunta": pasa(firmas[firmo].public_key(), firma, texto) if adjunta else None,
        "sha256_de_lo_que_llego": hashlib.sha256(llega).hexdigest(),
        "abre": abre(llega, sala3),
    }


NOCHE, TREN = "copia de Noche en el andén", "copia de El último tren"
noche = cifrar(NOCHE, sala3)
enviar("A", noche, "programacion-2", "programacion-2", numero=51)
enviar("B", cifrar(TREN, sala3), "programacion-1", "programacion-1", numero=47)
enviar("C", cifrar("cualquier cosa", sala3), "programacion-2", "ajena", adjunta=True, numero=52)
enviar("D", cifrar(TREN, sala3), "programacion-2", "programacion-2", numero=52)
enviar("E", cifrar(TREN, sala3), "programacion-2", "programacion-2", numero=53, llega=cifrar("cualquier cosa", sala3))
llegadas["F"] = llegadas["A"]
enviar("G", cifrar(NOCHE, sala5), "programacion-2", "programacion-2", numero=54, sala="sala-5")
enviar("H", cifrar(NOCHE, sala3_vieja), "programacion-2", "programacion-2", numero=55)
enviar("I", cifrar(TREN, sala3), "programacion-2", "programacion-2", numero=50, desde="2027-08-01", hasta="2027-08-06")
enviar("J", cifrar(TREN, sala3), "programacion-2", "programacion-2", uso=SONIDO, numero=56)
enviar("K", cifrar(TREN, sala3), "programacion-2", "tecnica-1", numero=57)
enviar("L", cifrar(NOCHE, sala3), "programacion-2", "programacion-2", numero=58, desde="2027-08-08", hasta="2027-08-10")

for nombre, envio in llegadas.items():
    orden = envio["orden"]
    print(f"{nombre}  orden {orden['numero']} para {orden['sala']}, del {orden['desde']} al {orden['hasta']}. Dice ser de {envio['dice_ser']}")
    print("   la firma pasa, para proyectar, con:", ", ".join(envio["pasa_con"]) or "ninguna clave de la lista")
    if envio["pasa_con_la_clave_adjunta"] is not None:
        print("   trae una clave pública adjunta. Con esa,", "pasa" if envio["pasa_con_la_clave_adjunta"] else "no pasa")
    igual = orden["sha256"] == envio["sha256_de_lo_que_llego"]
    print("   el SHA-256 de lo que llegó", "es" if igual else "NO es", "el de la orden. Con la clave de la sala 3,", "abre" if envio["abre"] else "NO abre")

if sys.argv[1:] == ["--guardar"]:
    with open("llegadas-nuevas.json", "w", encoding="utf-8") as archivo:
        json.dump(llegadas, archivo, ensure_ascii=False, indent=2)
