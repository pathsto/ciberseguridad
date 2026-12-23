# Crea las claves de prueba y los tres archivos inventados, en la carpeta trabajo.
#   python preparar.py                   la primera vez
#   python preparar.py --claves-nuevas   cambia las claves del taller, y no toca ni los archivos ni las copias
import os
import sys

from comun import escribir, ruta
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey

nuevas = sys.argv[1:] == ["--claves-nuevas"]
if sys.argv[1:] and not nuevas:
    sys.exit("La única opción es --claves-nuevas")
if nuevas and not os.path.exists(ruta("caja", "privada-mlkem.txt")):
    sys.exit("Esto reemplaza la clave privada del taller. Primero guardá una copia en trabajo/caja: es la parte 5.")
if not nuevas and (os.path.exists(ruta("taller")) or os.path.exists(ruta("notebook"))):
    sys.exit("Ya hay un laboratorio en trabajo. Para empezar de nuevo, borrá las carpetas de adentro, menos entorno.")


def crear(carpeta):
    """Crea las dos partes de una clave y guarda cada parte privada en su archivo."""
    mlkem = MLKEM768PrivateKey.generate()
    x25519 = X25519PrivateKey.generate()
    for nombre, parte in [("privada-mlkem.txt", mlkem), ("privada-x25519.txt", x25519)]:
        escribir(b"", carpeta, nombre)
        os.chmod(ruta(carpeta, nombre), 0o600)  # en Linux y macOS, solo tu usuario la puede leer
        escribir(parte.private_bytes_raw().hex().encode(), carpeta, nombre)
        print(f"trabajo/{carpeta}/{nombre}: {len(parte.private_bytes_raw())} bytes")
    return mlkem.public_key(), x25519.public_key()


publica_mlkem, publica_x25519 = crear("taller")
if not nuevas:
    crear("ajena")
for nombre, parte in [("publica-mlkem.txt", publica_mlkem), ("publica-x25519.txt", publica_x25519)]:
    escribir(parte.public_bytes_raw().hex().encode(), "notebook", nombre)
    print(f"trabajo/notebook/{nombre}: {len(parte.public_bytes_raw())} bytes")

ORIGINALES = {
    "medidas.txt": "San Roque, tubo 14: 1210 mm de largo, 62 mm de diámetro\n",
    "presupuesto.txt": "San Roque: limpiar el fuelle y cambiar 9 tubos\n",
    "visitas.txt": "Martes, San Roque: la llave queda bajo la maceta\n",
}
if not nuevas:
    for nombre, texto in ORIGINALES.items():
        escribir(texto.encode(), "notebook", "originales", nombre)
    print("Tres archivos inventados en trabajo/notebook/originales")
