"""Quién hace cada pedido: entrar, salir y cambiar la contraseña."""
import secrets

from flask import (Blueprint, abort, current_app, g, redirect, render_template, request,
                   url_for)
from werkzeug.security import check_password_hash, generate_password_hash

from . import sesion_firmada as sesion
from .base import abierta

rutas = Blueprint("ingreso", __name__)


def mismo_origen():
    """¿El navegador dice que el pedido salió de una página de esta misma aplicación?"""
    sitio = request.headers.get("Sec-Fetch-Site")
    if sitio is not None:
        return sitio == "same-origin"
    return request.headers.get("Origin") == request.host_url.rstrip("/")


@rutas.before_app_request
def reconocer():
    g.sesion = g.cuenta = None
    if request.method not in ("GET", "HEAD", "OPTIONS") and not mismo_origen():
        abort(403)
    g.sesion = sesion.leer()
    if g.sesion is not None and g.sesion["cuenta_id"] is not None:
        g.cuenta = abierta().execute("SELECT id, nombre, rol FROM cuentas WHERE id = ?",
                                     (g.sesion["cuenta_id"],)).fetchone()


@rutas.after_app_request
def terminar(respuesta):
    sesion.escribir_cookie(respuesta)
    respuesta.headers["Content-Security-Policy"] = (
        "default-src 'self'; object-src 'none'; base-uri 'none';"
        " form-action 'self'; frame-ancestors 'none'")
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    respuesta.headers["Referrer-Policy"] = "same-origin"
    respuesta.headers["Cache-Control"] = "no-store"
    return respuesta


def pedir_cuenta():
    """La cuenta del pedido. Si nadie entró, manda a entrar y recuerda qué página quería."""
    if g.cuenta is None:
        if request.method == "GET":
            sesion.anotar_destino(request.path)
        abort(redirect(url_for("ingreso.ingresar"), 303))
    return g.cuenta


def comprobar_clave(nombre, clave):
    """(cuenta, ""), o (None, motivo). Cuenta los fallos por el nombre escrito, exista o no."""
    ahora = current_app.config["AHORA"]()
    intentos = current_app.extensions.setdefault("intentos", {})
    fallos, hasta = intentos.get(nombre, (0, 0))
    if ahora < hasta:
        return None, "Esperá un rato y probá de nuevo."
    cuenta = abierta().execute("SELECT id, nombre, clave FROM cuentas WHERE nombre = ?",
                               (nombre,)).fetchone()
    # Sin cuenta también se calcula un hash, para hacer el mismo trabajo en los dos casos.
    if "clave_falsa" not in current_app.extensions:
        current_app.extensions["clave_falsa"] = generate_password_hash(secrets.token_hex())
    guardada = (cuenta and cuenta["clave"]) or current_app.extensions["clave_falsa"]
    if not check_password_hash(guardada, clave):
        fallos += 1
        espera = min(2 ** (fallos - 3), 300) if fallos > 3 else 0
        intentos[nombre] = (fallos, ahora + espera)
        return None, "El nombre o la contraseña no coinciden."
    intentos.pop(nombre, None)
    return cuenta, ""


@rutas.get("/ingresar")
def ingresar():
    return render_template("ingresar.html", error=None)


@rutas.post("/ingresar")
def entrar():
    cuenta, error = comprobar_clave(request.form.get("nombre", "")[:40],
                                    request.form.get("clave", "")[:200])
    if cuenta is None:
        return render_template("ingresar.html", error=error), 401
    destino = (g.sesion and g.sesion["destino"]) or url_for("reparaciones.lista")
    sesion.entrar(cuenta["id"])
    return redirect(destino, 303)


@rutas.post("/salir")
def salir():
    sesion.salir()
    return redirect(url_for("ingreso.ingresar"), 303)


@rutas.get("/clave")
def clave():
    pedir_cuenta()
    return render_template("clave.html", error=None)


@rutas.post("/clave")
def cambiar_clave():
    persona = pedir_cuenta()
    cuenta, error = comprobar_clave(persona["nombre"], request.form.get("actual", "")[:200])
    nueva = request.form.get("nueva", "")
    if cuenta is not None and not 15 <= len(nueva) <= 200:
        cuenta, error = None, "La contraseña nueva lleva entre 15 y 200 caracteres."
    if cuenta is None:
        return render_template("clave.html", error=error), 400
    con = abierta()
    con.execute("UPDATE cuentas SET clave = ? WHERE id = ?",
                (generate_password_hash(nueva), cuenta["id"]))
    sesion.cambio_de_clave(cuenta["id"])
    con.commit()
    return redirect(url_for("reparaciones.lista"), 303)
