"""Qué lleva la cookie firmada de Flask, y de qué la protege la firma. No usa la clave."""
import base64
import json
import zlib

from apoyo import Navegador, Taller


def contenido(valor):
    """Separa la cookie en sus tres partes y lee la primera."""
    datos, _momento, _firma = valor.lstrip(".").rsplit(".", 2)
    crudo = base64.urlsafe_b64decode(datos + "=" * (-len(datos) % 4))
    # Si empieza con un punto, además está comprimida.
    return json.loads(zlib.decompress(crudo) if valor.startswith(".") else crudo)


taller = Taller()
ana = taller.navegador("ana")
nombre, valor = next(iter(ana.cookies.items()))
datos, momento, firma = valor.rsplit(".", 2)
print("nombre:", nombre)
print("datos:", datos)
print("momento y firma:", len(momento), "y", len(firma), "caracteres")
print("contenido:", contenido(valor))

# El mismo momento y la misma firma, con otra cuenta en los datos.
otros = base64.urlsafe_b64encode(b'{"cuenta_id":2}').decode().rstrip("=")
cambiada = Navegador(taller.app, {nombre: f"{otros}.{momento}.{firma}"})
print("con los datos cambiados, ¿entra?", "sí" if cambiada.adentro() else "no")
taller.cerrar()
