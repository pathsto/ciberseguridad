"""Las planillas cifradas de un tren turístico a vapor ficticio.

Copialo a trabajo/ y cambiá la copia. Solo hace falta tocar derivar.

Uso: tren.py                    muestra las claves y abre las dos planillas
     tren.py filtrar QUE        prueba qué abre quien se llevó una sola cosa:
                                pasajeros, caldera o secreto
"""
import os
import sys

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

# Se generó una vez al azar. No es secreto: puede estar a la vista.
SALT = bytes.fromhex("5b0e7c41d9f2386aa417c0958e63bd1f72c84a06e5913dfb204f8ab6197ce35d")

PLANILLAS = {
    "pasajeros": "vagón 2, asiento 11: Nélida, viaja con silla de ruedas",
    "caldera": "9 de junio: se cambió la válvula 2",
}


def derivar(secreto, uso):
    """Devuelve la clave de 32 bytes para ese uso: "pasajeros" o "caldera"."""
    return secreto


def cifrar(clave, texto):
    nonce = os.urandom(12)
    return {"nonce": nonce, "cifrado": AESGCM(clave).encrypt(nonce, texto.encode(), None)}


def abrir(clave, planilla):
    return AESGCM(clave).decrypt(planilla["nonce"], planilla["cifrado"], None).decode()


def probar(claves, planilla):
    """Prueba cada clave. Devuelve el texto, o el aviso si ninguna abre."""
    for clave in claves:
        try:
            return abrir(clave, planilla)
        except InvalidTag:
            pass
    return "RECHAZADO (InvalidTag)"


if __name__ == "__main__":
    secreto = os.urandom(32)
    claves = {}
    cifradas = {}
    for uso in PLANILLAS:
        claves[uso] = derivar(secreto, uso)
        cifradas[uso] = cifrar(claves[uso], PLANILLAS[uso])

    if len(sys.argv) == 1:
        for uso in PLANILLAS:
            # Se muestra el comienzo porque son claves de prueba. Una clave real no se muestra.
            print(f"{uso}: clave {claves[uso].hex()[:8]}…, {abrir(claves[uso], cifradas[uso])}")
        sys.exit()

    if len(sys.argv) != 3 or sys.argv[1] != "filtrar" or sys.argv[2] not in ("pasajeros", "caldera", "secreto"):
        sys.exit("No conozco esa prueba. Usá: filtrar pasajeros, filtrar caldera o filtrar secreto")

    que = sys.argv[2]
    filtrado = secreto if que == "secreto" else claves[que]
    # Quien se lo llevó también tiene este programa: prueba lo que consiguió
    # como clave y como si fuera el secreto.
    intentos = [filtrado]
    for uso in PLANILLAS:
        intentos.append(derivar(filtrado, uso))
    print("Se filtró:", que)
    for uso in PLANILLAS:
        print(f"  {uso}: {probar(intentos, cifradas[uso])}")
