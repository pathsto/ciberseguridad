"""Quién hace cada pedido: entrar y salir. Esta parte ya está arreglada: no hace falta tocarla."""
import hashlib
import secrets

from flask import (Blueprint, abort, current_app, g, redirect, render_template, request,
                   url_for)
from werkzeug.security import check_password_hash, generate_password_hash

from . import proteccion
from .base import abierta

rutas = Blueprint("ingreso", __name__)

SIN_USO = 30 * 60
TOTAL = 8 * 3600


def huella(valor):
    return hashlib.sha256(valor.encode()).hexdigest()


def abrir_sesion(cuenta_id):
    """Guarda una sesión nueva, con su token, y devuelve el identificador para la cookie."""
    valor = secrets.token_urlsafe(32)
    ahora = current_app.config["AHORA"]()
    con = abierta()
    con.execute("INSERT INTO sesiones (huella, cuenta_id, token, creada, usada) VALUES (?, ?, ?, ?, ?)",
                (huella(valor), cuenta_id, proteccion.token_nuevo(), ahora, ahora))
    con.commit()
    return valor


def cerrar_sesion():
    if g.sesion is not None:
        con = abierta()
        con.execute("DELETE FROM sesiones WHERE huella = ?", (g.sesion["huella"],))
        con.commit()


@rutas.before_app_request
def reconocer():
    g.sesion = g.cuenta = None
    valor = request.cookies.get(current_app.config["COOKIE_NOMBRE"])
    if valor:
        ahora = current_app.config["AHORA"]()
        con = abierta()
        g.sesion = con.execute(
            "SELECT * FROM sesiones WHERE huella = ? AND creada >= ? AND usada >= ?",
            (huella(valor), ahora - TOTAL, ahora - SIN_USO)).fetchone()
    if g.sesion is not None:
        con.execute("UPDATE sesiones SET usada = ? WHERE huella = ?", (ahora, g.sesion["huella"]))
        con.commit()
        g.cuenta = con.execute("SELECT id, nombre, rol, correo, avisos FROM cuentas WHERE id = ?",
                               (g.sesion["cuenta_id"],)).fetchone()
    proteccion.revisar()


@rutas.app_context_processor
def para_las_plantillas():
    """En cualquier plantilla, {{ token }} es el de la sesión de este pedido."""
    sesion = g.get("sesion")
    return {"token": sesion["token"] if sesion else ""}


@rutas.after_app_request
def cabeceras(respuesta):
    respuesta.headers["Content-Security-Policy"] = (
        "default-src 'self'; object-src 'none'; base-uri 'none';"
        " form-action 'self'; frame-ancestors 'none'")
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    respuesta.headers["Referrer-Policy"] = "same-origin"
    respuesta.headers["Cache-Control"] = "no-store"
    return respuesta


def pedir_cuenta():
    """La cuenta del pedido. Si nadie entró, el pedido termina acá y manda a ingresar."""
    if g.cuenta is None:
        abort(redirect(url_for("ingreso.ingresar"), 303))
    return g.cuenta


def comprobar_clave(nombre, clave):
    """(cuenta, ""), o (None, motivo). Cuenta los fallos por el nombre escrito, exista o no."""
    ahora = current_app.config["AHORA"]()
    intentos = current_app.extensions.setdefault("intentos", {})
    fallos, hasta = intentos.get(nombre, (0, 0))
    if ahora < hasta:
        return None, "Esperá un rato y probá de nuevo."
    cuenta = abierta().execute("SELECT id, clave FROM cuentas WHERE nombre = ?",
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


def cookie(respuesta, poner, *valor):
    """Pone la cookie de sesión, o la borra, siempre con los mismos atributos."""
    config = current_app.config
    poner(respuesta, config["COOKIE_NOMBRE"], *valor, httponly=True, path="/",
          secure=config["COOKIE_SEGURA"], samesite=config["COOKIE_SAMESITE"])
    return respuesta


@rutas.get("/ingresar")
def ingresar():
    if g.cuenta is not None:
        return redirect(url_for("cuenta.ver"), 303)
    return render_template("ingresar.html", error=None)


@rutas.post("/ingresar")
def entrar():
    cuenta, error = comprobar_clave(request.form.get("nombre", "")[:40],
                                    request.form.get("clave", "")[:200])
    if cuenta is None:
        return render_template("ingresar.html", error=error), 401
    cerrar_sesion()
    respuesta = redirect(url_for("cuenta.ver"), 303)
    return cookie(respuesta, type(respuesta).set_cookie, abrir_sesion(cuenta["id"]))


@rutas.post("/salir")
def salir():
    cerrar_sesion()
    respuesta = redirect(url_for("ingreso.ingresar"), 303)
    return cookie(respuesta, type(respuesta).delete_cookie)
