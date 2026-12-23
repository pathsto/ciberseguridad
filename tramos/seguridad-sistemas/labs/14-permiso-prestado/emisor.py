# Hace de emisor en tu máquina: entrega cuatro permisos de prueba, firmados.
# No guarda la clave privada: después de esta corrida nadie puede firmar otro.
import json
import os
import sys

try:
    import jwt
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import ec
except ImportError:
    sys.exit("No encuentro PyJWT o cryptography. Mirá «Si algo falla» en el README.")

from comun import CARPETA, DESTINATARIO, EMISOR, en_reloj, hora

TODO_LO_DE_IRUPE = "planillas:leer planillas:escribir planillas:borrar borradores:leer borradores:escribir pagos:leer"


def clave_nueva():
    return ec.generate_private_key(ec.SECP384R1())  # la curva P-384


def publica_en_texto(privada):
    formato = serialization.PublicFormat.SubjectPublicKeyInfo
    return privada.public_key().public_bytes(serialization.Encoding.PEM, formato).decode()


def campos(jti, sub, scope, desde, hasta, act=None, aud=DESTINATARIO):
    dichos = {"iss": EMISOR, "sub": sub, "aud": aud, "iat": hora(desde), "exp": hora(hasta), "jti": jti, "scope": scope}
    if act:
        dichos["act"] = act
    return dichos


def firmar(dichos, privada):
    return jwt.encode(dichos, privada, algorithm="ES384", headers={"typ": "at+jwt"})


PERMISOS = {
    # Irupé se lo presta al agente para armar el borrador de la semana 52.
    "prestado": campos("p-118", "irupe", "planillas:leer borradores:escribir", "10:00", "10:15", {"sub": "agente-riego"}),
    # La sesión de Irupé, con todo lo que ella puede.
    "irupe": campos("s-7", "irupe", TODO_LO_DE_IRUPE, "08:00", "18:00"),
    # El servicio que muestra los turnos: actúa por su cuenta, a nombre de nadie.
    "turnos": campos("v-3", "turnos", "planillas:leer", "10:00", "11:00"),
    # También a nombre de Irupé, para otro servicio: el que abre las válvulas de riego.
    "valvulas": campos("p-119", "irupe", "planillas:leer", "10:00", "10:15", {"sub": "agente-riego"}, "valvulas"),
}


if __name__ == "__main__":
    if os.path.exists(os.path.join(CARPETA, "permisos.json")):
        sys.exit("Ya hay permisos en trabajo/. Para empezar de nuevo, borrá trabajo/permisos.json.")
    os.makedirs(CARPETA, exist_ok=True)
    privada = clave_nueva()
    with open(os.path.join(CARPETA, "clave-publica.pem"), "w", encoding="utf-8") as archivo:
        archivo.write(publica_en_texto(privada))
    with open(os.path.join(CARPETA, "permisos.json"), "w", encoding="utf-8") as archivo:
        json.dump({nombre: firmar(dichos, privada) for nombre, dichos in PERMISOS.items()}, archivo, indent=2)
    print("Cuatro permisos en trabajo/permisos.json. Esto dice cada uno:")
    for nombre, dichos in PERMISOS.items():
        print()
        print("Permiso", nombre)
        for campo, valor in dichos.items():
            print("  " + campo.ljust(6), en_reloj(valor) if campo in ("iat", "exp") else json.dumps(valor))
