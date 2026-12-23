# Crea tres pares de claves de prueba y la lista de claves permitidas del agente.
import json
import os
import sys

from firmas import CARPETA, MLDSA65PrivateKey

if os.path.exists(CARPETA):
    sys.exit("Ya hay claves en trabajo/claves. Para empezar de nuevo, cambiale el nombre a esa carpeta.")
os.makedirs(os.path.join(CARPETA, "privadas"), mode=0o700)
os.makedirs(os.path.join(CARPETA, "agente"))

permitidas = {}
for quien in ["irene", "bruno", "ajena"]:
    privada = MLDSA65PrivateKey.generate()
    ruta = os.path.join(CARPETA, "privadas", quien + ".txt")
    with open(ruta, "w", encoding="utf-8") as archivo:
        os.chmod(ruta, 0o600)  # en Linux y macOS, solo tu usuario la puede leer
        archivo.write(privada.private_bytes_raw().hex() + "\n")
    print("Clave privada de", quien, "en trabajo/claves/privadas/" + quien + ".txt")
    if quien != "ajena":
        permitidas[quien] = privada.public_key().public_bytes_raw().hex()

with open(os.path.join(CARPETA, "agente", "permitidas.json"), "w", encoding="utf-8") as archivo:
    json.dump(permitidas, archivo, indent=2)
print("Lista del agente en trabajo/claves/agente/permitidas.json:", ", ".join(permitidas))
