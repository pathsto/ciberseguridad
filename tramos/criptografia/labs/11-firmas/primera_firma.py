# Firmar una orden y comprobarla. Todo pasa en la memoria: no guarda nada.
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

privada = MLDSA65PrivateKey.generate()  # la tiene solo quien firma
publica = privada.public_key()          # la puede tener cualquiera, para comprobar

orden = b"Abrir la compuerta 3 durante 40 minutos"
firma = privada.sign(orden)
print("La orden mide", len(orden), "bytes. La firma mide", len(firma))


def probar(texto, una_firma):
    try:
        publica.verify(una_firma, texto)
        print("PASA    ", texto.decode())
    except InvalidSignature:
        print("NO PASA ", texto.decode())


probar(orden, firma)
probar(b"Abrir la compuerta 3 durante 90 minutos", firma)

otra_firma = privada.sign(orden)
print("Firmo otra vez la misma orden. Las dos firmas son iguales:", firma == otra_firma)
probar(orden, otra_firma)
