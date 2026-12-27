"""La tabla de tokens: un valor al azar y qué representa. Es inventada y vive solo mientras corre el programa."""
import random

TABLA = {}
# Con semilla, para que las salidas se repitan. Un token de verdad sale del módulo secrets.
AZAR = random.Random(12)


def emitir(de, servicio):
    """Crea un token de alguien, para un solo servicio."""
    token = f"tok-{AZAR.getrandbits(64):016x}"
    TABLA[token] = {"de": de, "servicio": servicio}
    return token


# La que usa el programa de antes. Irene la pidió para el servicio de fichas.
CLAVE = emitir("Irene", "fichas")
# Las del intermediario: una por servicio, a nombre del agente.
CREDENCIALES = {"fichas": emitir("agente-ceibos", "fichas"), "pagos": emitir("agente-ceibos", "pagos")}
