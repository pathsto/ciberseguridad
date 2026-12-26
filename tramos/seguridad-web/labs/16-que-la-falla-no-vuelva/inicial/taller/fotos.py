"""La foto de cada reparación: guardarla y mostrarla."""
from flask import Blueprint, Response, abort, request

from .base import abierta
from .ingreso import permitir
from .reparaciones import buscar_permitida, volver

rutas = Blueprint("fotos", __name__)

COMIENZOS = {b"\x89PNG\r\n\x1a\n": "image/png", b"\xff\xd8\xff": "image/jpeg"}


def reconocer(datos):
    """El tipo que dicen los primeros bytes, o None si no es una imagen de las que aceptamos."""
    for comienzo, tipo in COMIENZOS.items():
        if datos.startswith(comienzo):
            return tipo
    return None


@rutas.post("/reparaciones/<int:numero>/foto")
@permitir("cliente")
def subir(numero):
    buscar_permitida(numero)
    archivo = request.files.get("foto")
    datos = archivo.read() if archivo else b""
    tipo = reconocer(datos)
    if tipo is None:
        abort(400)
    con = abierta()
    con.execute("INSERT OR REPLACE INTO fotos (reparacion_id, tipo, datos) VALUES (?, ?, ?)",
                (numero, tipo, datos))
    con.commit()
    return volver(numero)


@rutas.get("/reparaciones/<int:numero>/foto")
@permitir("cliente", "tecnico", "coordinacion")
def mostrar(numero):
    buscar_permitida(numero)
    foto = abierta().execute("SELECT tipo, datos FROM fotos WHERE reparacion_id = ?", (numero,)).fetchone()
    if foto is None:
        abort(404)
    return Response(foto["datos"], mimetype=foto["tipo"])
