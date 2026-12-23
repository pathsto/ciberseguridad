"""Lo que comparten los demás programas. No hace falta cambiarlo.

Las claves están escritas acá para que todos vean las mismas salidas.
Son de prueba. Una clave de verdad sale de secrets.token_bytes(32)
y no se escribe adentro del programa.
"""
import hmac

CLAVE_COMUN = bytes.fromhex("edc6ffc372583537a3c06542e9f9aa1bba49ae6d14bb2af3cf327593502db768")
CLAVE_CENTRO = bytes.fromhex("80fb06693e550667fff1a8826eec6f99edaa2ca9216517d54b21da459e716af6")
CLAVE_PUERTO = bytes.fromhex("db5f8e42e2b12492d035e7c4642248fa98fe57528c57592570bc241b12326257")


def calcular(clave, cuerpo):
    """Devuelve el MAC de esos bytes con esa clave: 32 bytes."""
    return hmac.digest(clave, cuerpo, "sha256")


def pasa(clave, cuerpo, mac):
    """Calcula el MAC de nuevo y dice si es igual al que llegó."""
    return hmac.compare_digest(calcular(clave, cuerpo), mac)
