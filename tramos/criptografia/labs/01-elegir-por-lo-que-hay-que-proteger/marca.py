import hashlib
import hmac
import secrets

clave = secrets.token_bytes(32)
otra_clave = secrets.token_bytes(32)


def marca(texto, con_clave):
    return None  # completá: el HMAC de texto, con SHA-256 y con_clave


def acepta(texto, marca_recibida):
    return hmac.compare_digest(marca(texto, clave), marca_recibida)


bueno = "Martes: sube Rufino"
falso = "Martes: sube Delia"

print("bueno, con su marca:", acepta(bueno, marca(bueno, clave)))
print("falso, con la marca del bueno:", acepta(falso, marca(bueno, clave)))
print("falso, con un hash:", acepta(falso, hashlib.sha256(falso.encode()).hexdigest()))
print("falso, con otra clave:", acepta(falso, marca(falso, otra_clave)))
# Agregá la quinta línea: el turno falso lo manda una pantalla, que tiene la clave.
