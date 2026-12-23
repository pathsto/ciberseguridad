# Lo que comparten los demás programas. No hace falta cambiarlo.
import hashlib
import os
import sys

try:
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.hpke import AEAD, KDF, KEM, MLKEM768X25519PrivateKey, Suite
except ImportError:
    sys.exit("No encuentro HPKE con clave híbrida en la biblioteca cryptography. Mirá «Si algo falla» en el README.")

TRABAJO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trabajo")
NOMBRES = ["medidas.txt", "presupuesto.txt", "visitas.txt"]
USO = "taller/respaldo/v1"

# Las piezas de HPKE. Quien cifra y quien abre tienen que usar las mismas.
SUITE = Suite(KEM.MLKEM768_X25519, KDF.HKDF_SHA256, AEAD.AES_256_GCM)


def ruta(*partes):
    return os.path.join(TRABAJO, *partes)


def leer(*partes):
    if not os.path.exists(ruta(*partes)):
        sys.exit("Falta " + "/".join(("trabajo",) + partes))
    with open(ruta(*partes), "rb") as archivo:
        return archivo.read()


def escribir(contenido, *partes):
    os.makedirs(os.path.dirname(ruta(*partes)), exist_ok=True)
    with open(ruta(*partes), "wb") as archivo:
        archivo.write(contenido)


def leer_parte(carpeta, nombre):
    """Las claves se guardan como texto, dos caracteres por byte. Esto las vuelve a bytes."""
    return bytes.fromhex(leer(carpeta, nombre).decode().strip())


def info_de(nombre, uso=USO):
    """El campo info de cada copia: para qué es y qué archivo es."""
    return (uso + "/" + nombre).encode()


def huella(contenido):
    """Los primeros 16 caracteres del SHA-256, para comparar a ojo en este laboratorio."""
    return hashlib.sha256(contenido).hexdigest()[:16]


def revisar_armada(clave, funcion):
    if clave is None:
        sys.exit(f"A hibrida.py le falta completar {funcion}. Es la parte 3 de la práctica.")
    return clave
