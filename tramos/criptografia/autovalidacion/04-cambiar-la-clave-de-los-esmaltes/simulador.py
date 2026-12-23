# Hace de biblioteca para probar cambiar.py sin instalar nada. NO CIFRA: anota con qué clave se cerró
# cada cosa y se niega a abrirla con otra. Sirve para probar el orden de los pasos, no para proteger datos.
import json
import secrets


class NoAbre(Exception):
    """La clave no es, la etiqueta es otra o lo guardado está dañado."""


class Maestra:
    def __init__(self, version):
        self.version = version  # 1: RSA-2048. 2: híbrida, ML-KEM-768 con X25519
        self.numero = secrets.token_hex(8)


def nueva_clave():
    """Una clave de datos al azar."""
    return secrets.token_bytes(32)


def _cerrar(con, datos, etiqueta):
    return json.dumps({"con": con, "etiqueta": etiqueta, "datos": datos.hex(), "vez": secrets.token_hex(4)})


def _abrir(con, cerrado, etiqueta):
    try:
        partes = json.loads(cerrado)
        if (partes["con"], partes["etiqueta"]) == (con, etiqueta):
            return bytes.fromhex(partes["datos"])
    except (ValueError, KeyError, TypeError):
        pass
    raise NoAbre(etiqueta)


def cifrar(clave, datos, etiqueta):
    """Cierra bytes con una clave de datos. Devuelve un texto, la caja."""
    return _cerrar(clave.hex(), datos, etiqueta)


def descifrar(clave, caja, etiqueta):
    return _abrir(clave.hex(), caja, etiqueta)


def envolver(maestra, clave, etiqueta):
    """Cierra una clave de datos para una maestra. Devuelve un texto, el sobre."""
    return _cerrar(maestra.numero, clave, etiqueta)


def desenvolver(maestra, sobre, etiqueta):
    return _abrir(maestra.numero, sobre, etiqueta)
