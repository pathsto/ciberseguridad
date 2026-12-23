# Cifrar un texto para el taller y abrirlo. Todo pasa en la memoria: no guarda nada.
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
from cryptography.hazmat.primitives.hpke import AEAD, KDF, KEM, MLKEM768X25519PrivateKey, Suite

# El taller crea las dos partes y arma con ellas una sola clave.
privada = MLKEM768X25519PrivateKey(MLKEM768PrivateKey.generate(), X25519PrivateKey.generate())
publica = privada.public_key()  # esta es la que se lleva la notebook

# Qué piezas usa HPKE. Quien cifra y quien abre tienen que usar las mismas.
SUITE = Suite(KEM.MLKEM768_X25519, KDF.HKDF_SHA256, AEAD.AES_256_GCM)

texto = b"Martes: San Roque. La llave queda bajo la maceta."
copia = SUITE.encrypt(texto, publica, info=b"taller/prueba")
otra = SUITE.encrypt(texto, publica, info=b"taller/prueba")

print("El texto mide", len(texto), "bytes. La copia mide", len(copia))
print("Cifré dos veces el mismo texto. Las dos copias son iguales:", copia == otra)
print("La primera abre:", SUITE.decrypt(copia, privada, info=b"taller/prueba").decode())
print("La segunda abre:", SUITE.decrypt(otra, privada, info=b"taller/prueba").decode())
