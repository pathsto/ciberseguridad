"""Recupera un aviso secreto a partir de una captura, sin la clave.

Copialo a trabajo/ y completá la función recuperar en la copia.

Uso: trabajo/recuperar.py [CAPTURA]    si no decís cuál, trabajo/captura.txt
"""
import os
import sys


def combinar(unos, otros):
    """XOR de dos secuencias de bytes, lugar por lugar. Termina con la más corta."""
    salida = bytearray()
    for lugar in range(min(len(unos), len(otros))):
        salida.append(unos[lugar] ^ otros[lugar])
    return bytes(salida)


def recuperar(cifrado_1, cifrado_2, conocido):
    """COMPLETAR: devuelve los bytes del segundo aviso. No recibe la clave.

    cifrado_1 es el aviso conocido, ya cifrado; cifrado_2, el secreto, ya cifrado;
    conocido, los bytes del primer aviso.
    """
    return None


def leer(ruta):
    """Lee la captura y devuelve un diccionario con el nombre y el valor de cada renglón."""
    datos = {}
    with open(ruta, encoding="utf-8") as archivo:
        for renglon in archivo:
            nombre, valor = renglon.rstrip("\n").split(":", 1)
            datos[nombre] = valor.strip()
    return datos


def legible(datos):
    """Convierte bytes en texto y pone un punto donde no hay una letra o un signo común."""
    texto = ""
    for letra in datos.decode(errors="replace"):
        texto += letra if letra.isprintable() and ord(letra) < 256 else "·"
    return texto


if __name__ == "__main__":
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "captura.txt")
    if len(sys.argv) > 1:
        ruta = sys.argv[1]
    if not os.path.exists(ruta):
        sys.exit(f"No encuentro {ruta}. Decí qué captura leer, por ejemplo capturas/repetido.txt")
    captura = leer(ruta)
    cifrado_1 = bytes.fromhex(captura["cifrado 1"])
    cifrado_2 = bytes.fromhex(captura["cifrado 2"])
    conocido = captura["conocido"].encode()

    print("¿mismo nonce?       ", "sí" if captura["nonce 1"] == captura["nonce 2"] else "no")
    print("bytes de cada uno:  ", len(cifrado_1), "y", len(cifrado_2))
    print("cifrados combinados:", combinar(cifrado_1, cifrado_2).hex(" "))
    print("aviso conocido:     ", captura["conocido"])
    secreto = recuperar(cifrado_1, cifrado_2, conocido)
    if secreto is None:
        print("aviso recuperado:    falta completar la función recuperar")
    else:
        print("aviso recuperado:   ", legible(secreto))
