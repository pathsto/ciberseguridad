"""La sesión en una tabla: el navegador guarda un identificador al azar, y la base, su huella.

Funciona, pero le faltan reglas. Es el archivo que se completa en la práctica.
"""
import hashlib
import secrets

from flask import current_app, g, request

from .base import abierta

SIN_USO = 30 * 60
TOTAL = 8 * 3600


def huella(valor):
    return hashlib.sha256(valor.encode()).hexdigest()


def crear(cuenta_id=None, destino=None):
    """Guarda una sesión nueva. escribir_cookie manda su identificador en la respuesta."""
    valor = secrets.token_urlsafe(32)
    ahora = current_app.config["AHORA"]()
    con = abierta()
    con.execute("INSERT INTO sesiones (huella, cuenta_id, destino, creada, usada)"
                " VALUES (?, ?, ?, ?, ?)", (huella(valor), cuenta_id, destino, ahora, ahora))
    con.commit()
    g.identificador_nuevo = valor


def leer():
    """La fila de la sesión de este pedido, o None si no hay."""
    valor = request.cookies.get(current_app.config["COOKIE_NOMBRE"])
    if not valor:
        return None
    ahora = current_app.config["AHORA"]()
    con = abierta()
    fila = con.execute("SELECT * FROM sesiones WHERE huella = ?", (huella(valor),)).fetchone()
    if fila is not None:
        con.execute("UPDATE sesiones SET usada = ? WHERE huella = ?", (ahora, fila["huella"]))
        con.commit()
    return fila


def anotar_destino(ruta):
    """Alguien sin cuenta pidió una página: recuerda cuál, para llevarlo ahí cuando entre."""
    if g.sesion is None:
        crear(destino=ruta)
    else:
        con = abierta()
        con.execute("UPDATE sesiones SET destino = ? WHERE huella = ?", (ruta, g.sesion["huella"]))
        con.commit()


def entrar(cuenta_id):
    """La contraseña estaba bien. g.sesion es la sesión que ya tenía este navegador, o None."""
    if g.sesion is None:
        crear(cuenta_id)
    else:
        con = abierta()
        con.execute("UPDATE sesiones SET cuenta_id = ? WHERE huella = ?",
                    (cuenta_id, g.sesion["huella"]))
        con.commit()


def salir():
    """La persona apretó «Salir»."""
    g.borrar_cookie = True


def cambio_de_clave(cuenta_id):
    """La persona acaba de cambiar su contraseña desde este navegador."""


def escribir_cookie(respuesta):
    """Corre al final de cada pedido."""
    nombre = current_app.config["COOKIE_NOMBRE"]
    if g.get("borrar_cookie"):
        respuesta.delete_cookie(nombre)
    elif "identificador_nuevo" in g:
        respuesta.set_cookie(nombre, g.identificador_nuevo)
