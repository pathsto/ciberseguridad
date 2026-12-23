# Prueba tu hibrida.py con claves nuevas. No dice cómo corregirlo: dice qué revisar.
import sys

from comun import SUITE, InvalidTag, MLKEM768X25519PrivateKey
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey

try:
    from hibrida import armar_privada, armar_publica
except Exception as error:
    sys.exit(f"No pude leer hibrida.py: {type(error).__name__}: {error}")


def nueva():
    mlkem, x25519 = MLKEM768PrivateKey.generate(), X25519PrivateKey.generate()
    privadas = (mlkem.private_bytes_raw(), x25519.private_bytes_raw())
    publicas = (mlkem.public_key().public_bytes_raw(), x25519.public_key().public_bytes_raw())
    return MLKEM768X25519PrivateKey(mlkem, x25519), privadas, publicas


TEXTO, INFO = b"prueba", b"check"
fallas = 0


def probar(nombre, funcion, partes, usar):
    """Arma la clave con la función y prueba usarla. usar tiene que devolver TEXTO."""
    global fallas
    try:
        clave = funcion(*partes)
        if clave is None:
            dio = "la función devuelve None: falta completarla, o falta return"
        else:
            dio = None if usar(clave) == TEXTO else "abrió otra cosa"
    except InvalidTag:
        dio = "no abre (InvalidTag): la clave armada no es la que se guardó"
    except Exception as error:
        dio = f"{type(error).__name__}: {error}"
    if dio:
        fallas += 1
    print("REVISAR " if dio else "bien    ", nombre + (". " + dio if dio else ""))


# Dos claves distintas: una función que devuelva siempre la misma no puede pasar las dos.
for vuelta in ("una clave", "otra clave"):
    original, privadas, publicas = nueva()
    copia = SUITE.encrypt(TEXTO, original.public_key(), info=INFO)
    probar(f"armar_privada, con {vuelta}", armar_privada, privadas, lambda clave: SUITE.decrypt(copia, clave, info=INFO))
    probar(f"armar_publica, con {vuelta}", armar_publica, publicas,
           lambda clave: SUITE.decrypt(SUITE.encrypt(TEXTO, clave, info=INFO), original, info=INFO))

if fallas:
    sys.exit(f"Para revisar: {fallas} de 4")
print("Todo coincide: las claves guardadas se vuelven a armar")
