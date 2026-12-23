"""La sesión, los permisos por rol y las cabeceras. No hace falta tocar este archivo."""
import hashlib
import secrets

from flask import Blueprint, abort, current_app, g, redirect, request, url_for

from .base import abierta

rutas = Blueprint("ingreso", __name__)

TOTAL = 8 * 3600
SIN_USO = 30 * 60


def huella(valor):
    return hashlib.sha256(valor.encode()).hexdigest()


def ahora():
    """Los segundos que marca el reloj de la aplicación. En las pruebas es uno simulado."""
    return current_app.config["RELOJ"]()


def dar_sesion(cuenta_id):
    """Abre una sesión para esa cuenta y manda a la lista. En la base queda solo la huella."""
    valor = secrets.token_urlsafe(32)
    con = abierta()
    con.execute("INSERT INTO sesiones (huella, cuenta_id, creada, usada) VALUES (?, ?, ?, ?)",
                (huella(valor), cuenta_id, ahora(), ahora()))
    con.commit()
    respuesta = redirect(url_for("reparaciones.lista"), 303)
    respuesta.set_cookie("sesion", valor, httponly=True, samesite="Lax",
                         secure=current_app.config["COOKIE_SEGURA"])
    return respuesta


def cortar_sesiones(cuenta_id):
    """Cierra todas las sesiones de una cuenta. No hace commit: lo hace quien la llama."""
    abierta().execute("DELETE FROM sesiones WHERE cuenta_id = ?", (cuenta_id,))


def mismo_origen():
    """¿El navegador dice que el pedido salió de una página de esta misma aplicación?"""
    sitio = request.headers.get("Sec-Fetch-Site")
    if sitio is not None:
        return sitio == "same-origin"
    return request.headers.get("Origin") == request.host_url.rstrip("/")


@rutas.before_app_request
def reconocer():
    g.cuenta = None
    if request.method not in ("GET", "HEAD", "OPTIONS") and not mismo_origen():
        abort(403)
    valor = request.cookies.get("sesion")
    if not valor:
        return
    momento = ahora()
    con = abierta()
    g.cuenta = con.execute(
        "SELECT cuentas.id, cuentas.nombre, cuentas.rol FROM sesiones"
        " JOIN cuentas ON cuentas.id = sesiones.cuenta_id"
        " WHERE huella = ? AND creada > ? AND usada > ?",
        (huella(valor), momento - TOTAL, momento - SIN_USO)).fetchone()
    if g.cuenta is not None:
        con.execute("UPDATE sesiones SET usada = ? WHERE huella = ?", (momento, huella(valor)))
        con.commit()


@rutas.after_app_request
def limitar_navegador(respuesta):
    respuesta.headers["Content-Security-Policy"] = (
        "default-src 'self'; object-src 'none'; base-uri 'none';"
        " form-action 'self'; frame-ancestors 'none'")
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    respuesta.headers["Referrer-Policy"] = "same-origin"
    if request.path == "/restablecer":  # su dirección lleva el token
        respuesta.headers["Referrer-Policy"] = "no-referrer"
        respuesta.headers["Cache-Control"] = "no-store"
    return respuesta


def pedir_rol(*roles):
    """La cuenta del pedido, si tiene uno de esos roles. Si no, el pedido termina acá con 403."""
    if g.cuenta is None or g.cuenta["rol"] not in roles:
        abort(403)
    return g.cuenta


@rutas.post("/salir")
def salir():
    con = abierta()
    con.execute("DELETE FROM sesiones WHERE huella = ?", (huella(request.cookies.get("sesion", "")),))
    con.commit()
    respuesta = redirect(url_for("cuenta.ingresar"), 303)
    respuesta.delete_cookie("sesion")
    return respuesta
