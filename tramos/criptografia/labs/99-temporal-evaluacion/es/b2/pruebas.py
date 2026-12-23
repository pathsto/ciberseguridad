import os

from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from viajes import abrir, cerrar, cifrar


def probar(nombre, espero, dio):
    print("bien " if dio == espero else "FALLA", nombre, "->", dio)


def rechaza(resultado):
    return isinstance(resultado, str)


clave = os.urandom(32)
cabina = MLDSA65PrivateKey.generate()
publica = cabina.public_key()
textos = ["sale", "freno 1", "freno 2", "llega"]
paquete = cerrar(clave, cabina, "viaje-52", textos)
probar("el viaje entero", textos, abrir(clave, publica, "viaje-52", paquete))
probar("pedido como otro viaje", True, rechaza(abrir(clave, publica, "viaje-53", paquete)))
