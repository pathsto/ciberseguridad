"""La libreta de pagos de una comparsa de esquila ficticia.

Copialo a trabajo/ y cambiá la copia. Solo hace falta tocar guardar y abrir.

Uso: registros.py               muestra la libreta
     registros.py intercambiar  cambia de lugar los registros de Ilda y Tomasa
     registros.py viejo         pone el registro de octubre de Ilda en noviembre
"""
import os
import sys

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def guardar(clave, persona, texto):
    """Cifra el pago de una persona. Devuelve el registro que va a la libreta."""
    nonce = os.urandom(12)
    cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), None)
    return {"nonce": nonce, "cifrado": cifrado}


def abrir(clave, persona, registro):
    """Abre el registro que está en el lugar de esa persona."""
    texto = AESGCM(clave).decrypt(registro["nonce"], registro["cifrado"], None)
    return texto.decode()


def mostrar(clave, libreta):
    for persona in libreta:
        try:
            print(f"  {persona}: {abrir(clave, persona, libreta[persona])}")
        except InvalidTag:
            print(f"  {persona}: RECHAZADO (InvalidTag)")


if __name__ == "__main__":
    clave = AESGCM.generate_key(bit_length=256)
    octubre = {
        "Ilda": guardar(clave, "Ilda", "monto=0900 pesos; octubre"),
        "Tomasa": guardar(clave, "Tomasa", "monto=0200 pesos; octubre"),
    }
    noviembre = {
        "Ilda": guardar(clave, "Ilda", "monto=0300 pesos; noviembre"),
        "Tomasa": guardar(clave, "Tomasa", "monto=0700 pesos; noviembre"),
    }
    prueba = sys.argv[1] if len(sys.argv) > 1 else ""
    if prueba not in ("", "intercambiar", "viejo"):
        sys.exit("No conozco esa prueba. Usá: intercambiar o viejo")

    print("Libreta de noviembre:")
    mostrar(clave, noviembre)

    if prueba == "intercambiar":
        aparte = noviembre["Ilda"]
        noviembre["Ilda"] = noviembre["Tomasa"]
        noviembre["Tomasa"] = aparte
        print("Después de intercambiar los dos registros, sin usar la clave:")
        mostrar(clave, noviembre)

    if prueba == "viejo":
        noviembre["Ilda"] = octubre["Ilda"]
        print("Con el registro de octubre de Ilda en el lugar del de noviembre:")
        mostrar(clave, noviembre)
