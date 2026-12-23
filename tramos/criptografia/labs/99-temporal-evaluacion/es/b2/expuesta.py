import os

from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from viajes import abrir, cerrar

clave, inventada = os.urandom(32), os.urandom(32)
cabina, propia, cabina_nueva = (MLDSA65PrivateKey.generate() for _ in range(3))
publica = cabina.public_key()
bueno = cerrar(clave, cabina, "viaje-52", ["sale", "llega"])

print("a. lee con la clave de cifrado:", abrir(clave, publica, "viaje-52", bueno))
falso = cerrar(clave, propia, "viaje-52", ["todo bien"])
print("b. falso, solo con la de cifrado:", abrir(clave, publica, "viaje-52", falso))
falso = cerrar(inventada, cabina, "viaje-52", ["todo bien"])
print("c. falso, solo con la de firma:", abrir(clave, publica, "viaje-52", falso))
falso = cerrar(clave, cabina, "viaje-52", ["todo bien"])
print("d. falso, con las dos:", abrir(clave, publica, "viaje-52", falso))
nueva = cabina_nueva.public_key()
print("e. el mismo falso, con la pública nueva:", abrir(clave, nueva, "viaje-52", falso))
print("f. el viaje bueno, con la pública nueva:", abrir(clave, nueva, "viaje-52", bueno))
