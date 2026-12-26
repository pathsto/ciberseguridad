"""Quién hace cada pedido: ingreso, sesión, roles, cabeceras y registro."""
import hashlib
import json
import secrets
from datetime import datetime, timezone
from functools import wraps

from flask import Blueprint, abort, current_app, g, redirect, render_template, request, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from .base import abierta

rutas = Blueprint("ingreso", __name__)

TOTAL = 8 * 3600  # una sesión dura a lo sumo 8 horas
SIN_USO = 30 * 60  # y 30 minutos si nadie la usa
CODIGO = 15 * 60  # un código de recuperación dura 15 minutos


def huella(valor):
    return hashlib.sha256(valor.encode()).hexdigest()


def abrir_sesion(con, cuenta_id, ahora):
    """Guarda la huella de un identificador al azar y devuelve el identificador."""
    valor = secrets.token_urlsafe(32)
    con.execute("INSERT INTO sesiones (huella, cuenta_id, creada, usada) VALUES (?, ?, ?, ?)",
                (huella(valor), cuenta_id, ahora, ahora))
    con.commit()
    return valor


def permitir(*roles):
    """Deja pasar solo a esos roles. Sin sesión, o con otro rol, contesta 403."""
    def decorar(vista):
        @wraps(vista)
        def con_permiso(*args, **kwargs):
            if g.cuenta is None or g.cuenta["rol"] not in roles:
                abort(403)
            return vista(*args, **kwargs)
        return con_permiso
    return decorar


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
    ahora = current_app.config["AHORA"]()
    con = abierta()
    g.cuenta = con.execute(
        "SELECT cuentas.id, nombre, rol FROM sesiones JOIN cuentas ON cuentas.id = cuenta_id"
        " WHERE huella = ? AND usada > ? AND creada > ?",
        (huella(valor), ahora - SIN_USO, ahora - TOTAL)).fetchone()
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


@rutas.after_app_request
def anotar(respuesta):
    """Un renglón JSON por pedido."""
    cuenta = g.get("cuenta")
    renglon = {
        "hora": datetime.fromtimestamp(current_app.config["AHORA"](), timezone.utc).isoformat(),
        "cuenta": cuenta["nombre"] if cuenta else None,
        "direccion": request.remote_addr,
        "metodo": request.method,
        "ruta": request.path,
        "codigo": respuesta.status_code,
    }
    with open(current_app.config["REGISTRO"], "a", encoding="utf-8") as registro:
        registro.write(json.dumps(renglon, ensure_ascii=False) + "\n")
    return respuesta


def pagina(texto=None, codigo=200):
    return render_template("ingresar.html", texto=texto), codigo


@rutas.get("/ingresar")
def ingresar():
    return pagina()


@rutas.post("/ingresar")
def entrar():
    nombre = request.form.get("nombre", "")[:40]
    clave = request.form.get("clave", "")[:200]
    ahora = current_app.config["AHORA"]()
    # Se cuenta por el nombre escrito, exista o no: la espera no dice quién tiene cuenta.
    intentos = current_app.extensions.setdefault("intentos", {})
    fallos, hasta = intentos.get(nombre, (0, 0))
    if ahora < hasta:
        return pagina("Esperá un rato y probá de nuevo.", 429)
    cuenta = abierta().execute("SELECT id, clave FROM cuentas WHERE nombre = ?", (nombre,)).fetchone()
    # Sin cuenta también se calcula un hash, para hacer el mismo trabajo en los dos casos.
    if "clave_falsa" not in current_app.extensions:
        current_app.extensions["clave_falsa"] = generate_password_hash(secrets.token_hex())
    guardada = (cuenta and cuenta["clave"]) or current_app.extensions["clave_falsa"]
    if not check_password_hash(guardada, clave):
        espera = min(2 ** (fallos - 2), 300) if fallos > 2 else 0
        intentos[nombre] = (fallos + 1, ahora + espera)
        return pagina("El nombre o la clave no coinciden.", 401)
    intentos.pop(nombre, None)
    respuesta = redirect(url_for("reparaciones.lista"), 303)
    respuesta.set_cookie("sesion", abrir_sesion(abierta(), cuenta["id"], ahora), httponly=True,
                         samesite="Lax", secure=current_app.config["COOKIE_SEGURA"])
    return respuesta


@rutas.post("/salir")
def salir():
    con = abierta()
    con.execute("DELETE FROM sesiones WHERE huella = ?", (huella(request.cookies.get("sesion", "")),))
    con.commit()
    respuesta = redirect(url_for("ingreso.ingresar"), 303)
    respuesta.delete_cookie("sesion")
    return respuesta


@rutas.post("/recuperar")
def recuperar():
    """Manda un código para elegir otra clave. Contesta lo mismo si la cuenta no existe."""
    con = abierta()
    nombre = request.form.get("nombre", "")
    cuenta = con.execute("SELECT id FROM cuentas WHERE nombre = ?", (nombre,)).fetchone()
    if cuenta is not None:
        codigo = secrets.token_urlsafe(32)
        con.execute("INSERT INTO restablecimientos (huella, cuenta_id, vence) VALUES (?, ?, ?)",
                    (huella(codigo), cuenta["id"], current_app.config["AHORA"]() + CODIGO))
        con.commit()
        current_app.extensions["mensajes"].append((nombre, codigo))
    return pagina("Si esa cuenta existe, le mandamos un código.")


@rutas.post("/restablecer")
def restablecer():
    """Cambia la clave con un código que llegó por correo."""
    clave = request.form.get("clave", "")
    if not 12 <= len(clave) <= 200:
        return pagina("La clave lleva entre 12 y 200 caracteres.", 400)
    con = abierta()
    pedido = con.execute(
        "SELECT cuenta_id FROM restablecimientos WHERE huella = ? AND vence > ?",
        (huella(request.form.get("codigo", "")), current_app.config["AHORA"]())).fetchone()
    if pedido is None:
        return pagina("Ese código no sirve.", 400)
    con.execute("UPDATE cuentas SET clave = ? WHERE id = ?",
                (generate_password_hash(clave), pedido["cuenta_id"]))
    con.execute("DELETE FROM restablecimientos WHERE cuenta_id = ?", (pedido["cuenta_id"],))
    con.execute("DELETE FROM sesiones WHERE cuenta_id = ?", (pedido["cuenta_id"],))
    con.commit()
    return pagina("Listo. Entrá con la clave nueva.")
