# Volver a armar la clave híbrida a partir de sus dos partes. Lo completás vos en la parte 3.
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey, MLKEM768PublicKey
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
from cryptography.hazmat.primitives.hpke import MLKEM768X25519PrivateKey, MLKEM768X25519PublicKey


def armar_privada(bytes_mlkem, bytes_x25519):
    """Recibe los 64 y los 32 bytes guardados. Devuelve la clave privada híbrida."""
    parte_mlkem = MLKEM768PrivateKey.from_seed_bytes(bytes_mlkem)
    # Paso 1: cargá la parte X25519 y devolvé la clave armada con las dos.
    return None


def armar_publica(bytes_mlkem, bytes_x25519):
    """Recibe los 1184 y los 32 bytes guardados. Devuelve la clave pública híbrida."""
    # Paso 2: lo mismo con las dos partes públicas.
    return None
