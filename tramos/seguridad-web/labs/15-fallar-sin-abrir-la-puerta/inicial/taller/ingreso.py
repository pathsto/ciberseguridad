"""Quién hace cada pedido: entrar, salir y reconocer la sesión."""
import hashlib
import secrets
import time

from flask import (Blueprint, abort, current_app, g, redirect, render_template, request,
                   url_for)
from werkzeug.security import check_password_hash, generate_password_hash

from .base import abierta
from .registro import anotar

rutas = Blueprint("ingreso", __name__)

TOTAL = 8 * 3600
SIN_USO = 30 * 60


def huella(valor):
    return hashlib.sha256(valor.encode()).hexdigest()


def abrir_sesion(con, cuenta_id):
    """Guarda la huella de un identificador al azar y devuelve el identificador."""
    valor = secrets.token_urlsafe(32)
    ahora = time.time()
    con.execute("INSERT INTO sesiones (huella, cuenta_id, creada, usada) VALUES (?, ?, ?, ?)",
                (huella(valor), cuenta_id, ahora, ahora))
    con.commit()
    return valor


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
    ahora = time.time()
    con = abierta()
    g.cuenta = con.execute(
        "SELECT cuentas.id, cuentas.nombre, cuentas.rol FROM sesiones"
        " JOIN cuentas ON cuentas.id = sesiones.cuenta_id"
        " WHERE huella = ? AND creada > ? AND usada > ?",
        (huella(valor), ahora - TOTAL, ahora - SIN_USO)).fetchone()
    if g.cuenta is not None:
        con.execute("UPDATE sesiones SET usada = ? WHERE huella = ?", (ahora, huella(valor)))
        con.commit()


@rutas.after_app_request
def limitar_navegador(respuesta):
    respuesta.headers["Content-Security-Policy"] = (
        "default-src 'self'; object-src 'none'; base-uri 'none';"
        " form-action 'self'; frame-ancestors 'none'")
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    respuesta.headers["Referrer-Policy"] = "same-origin"
    return respuesta


def pedir_rol(*roles):
    """La cuenta del pedido, si tiene uno de esos roles. Si no, el pedido termina acá con 403."""
    if g.cuenta is None or g.cuenta["rol"] not in roles:
        anotar(request.endpoint.rpartition(".")[2], request.path, "negado")
        abort(403)
    return g.cuenta


@rutas.get("/ingresar")
def ingresar():
    return render_template("ingresar.html", error=None)


@rutas.post("/ingresar")
def entrar():
    nombre = request.form.get("nombre", "")[:40]
    clave = request.form.get("clave", "")[:200]
    # Se cuenta por el nombre escrito, exista o no: la espera no dice quién tiene cuenta.
    intentos = current_app.extensions.setdefault("intentos", {})
    fallos, hasta = intentos.get(nombre, (0, 0))
    if time.time() < hasta:
        anotar("ingresar", f"cuenta:{nombre}", "negado")
        return render_template("ingresar.html", error="Esperá un rato y probá de nuevo."), 429
    cuenta = abierta().execute(
        "SELECT id, nombre, rol, clave FROM cuentas WHERE nombre = ?", (nombre,)).fetchone()
    # Sin cuenta también se calcula un hash, para hacer el mismo trabajo en los dos casos.
    if "clave_falsa" not in current_app.extensions:
        current_app.extensions["clave_falsa"] = generate_password_hash(secrets.token_hex())
    guardada = (cuenta and cuenta["clave"]) or current_app.extensions["clave_falsa"]
    if not check_password_hash(guardada, clave):
        fallos += 1
        espera = min(2 ** (fallos - 3), 300) if fallos > 3 else 0
        intentos[nombre] = (fallos, time.time() + espera)
        anotar("ingresar", f"cuenta:{nombre}", "negado", detalle=f"clave={clave}")
        return render_template("ingresar.html", error="El nombre o la clave no coinciden."), 401
    intentos.pop(nombre, None)
    g.cuenta = cuenta
    sesion = abrir_sesion(abierta(), cuenta["id"])
    anotar("ingresar", f"cuenta:{nombre}", "hecho", detalle=f"sesion={sesion}")
    respuesta = redirect(url_for("reparaciones.lista"), 303)
    respuesta.set_cookie("sesion", sesion, httponly=True,
                         samesite="Lax", secure=current_app.config["COOKIE_SEGURA"])
    return respuesta


@rutas.post("/salir")
def salir():
    con = abierta()
    con.execute("DELETE FROM sesiones WHERE huella = ?", (huella(request.cookies.get("sesion", "")),))
    con.commit()
    if g.cuenta is not None:
        anotar("salir", f"cuenta:{g.cuenta['nombre']}", "hecho")
    respuesta = redirect(url_for("ingreso.ingresar"), 303)
    respuesta.delete_cookie("sesion")
    return respuesta
