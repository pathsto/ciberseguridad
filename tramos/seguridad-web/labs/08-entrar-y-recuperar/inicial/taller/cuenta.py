"""Entrar y recuperar la cuenta.

Las fallas de esta clase están acá. Es el único archivo de la aplicación que vas a cambiar.
"""
from flask import Blueprint, current_app, redirect, render_template, request, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from .base import abierta
from .ingreso import ahora, cortar_sesiones, dar_sesion
from .mensajes import escribir

rutas = Blueprint("cuenta", __name__)


def buscar_cuenta(nombre):
    """La fila de esa cuenta, o None si no existe."""
    return abierta().execute(
        "SELECT id, nombre, correo, clave FROM cuentas WHERE nombre = ?", (nombre,)).fetchone()


# --- Entrar ---

@rutas.get("/ingresar")
def ingresar():
    return render_template("ingresar.html", aviso=None)


@rutas.post("/ingresar")
def entrar():
    nombre = request.form.get("nombre", "")
    clave = request.form.get("clave", "")
    cuenta = buscar_cuenta(nombre)
    if cuenta is None:
        return render_template("ingresar.html", aviso="Esa cuenta no existe."), 404
    if not check_password_hash(cuenta["clave"], clave):
        return render_template("ingresar.html", aviso="La clave no es correcta."), 401
    return dar_sesion(cuenta["id"])


# --- Recuperar ---

@rutas.get("/recuperar")
def recuperar():
    return render_template("recuperar.html", aviso=None)


@rutas.post("/recuperar")
def pedir_enlace():
    cuenta = buscar_cuenta(request.form.get("nombre", ""))
    if cuenta is None:
        return render_template("recuperar.html", aviso="Esa cuenta no existe."), 404
    token = f"{cuenta['id']}-{int(ahora())}"
    con = abierta()
    con.execute("INSERT OR REPLACE INTO restablecimientos (huella, cuenta_id, vence) VALUES (?, ?, ?)",
                (token, cuenta["id"], ahora() + 30 * 60))
    con.commit()
    escribir(cuenta["correo"],
             f"Para elegir otra clave: http://{request.host}/restablecer?token={token}")
    return render_template("recuperar.html", aviso="Te mandamos un enlace.")


def buscar_enlace(token):
    """A qué cuenta pertenece ese enlace, o None si no sirve."""
    return abierta().execute(
        "SELECT huella, cuenta_id, nombre, vence FROM restablecimientos"
        " JOIN cuentas ON cuentas.id = cuenta_id WHERE huella = ?", (token,)).fetchone()


def enlace_malo():
    return render_template("restablecer.html", enlace=None, aviso="Ese enlace no sirve. Pedí otro."), 400


@rutas.get("/restablecer")
def elegir_clave():
    enlace = buscar_enlace(request.args.get("token", ""))
    if enlace is None:
        return enlace_malo()
    return render_template("restablecer.html", enlace=enlace, aviso=None)


@rutas.post("/restablecer")
def cambiar_clave():
    enlace = buscar_enlace(request.args.get("token", ""))
    cuenta = buscar_cuenta(request.form.get("nombre", ""))
    if enlace is None or cuenta is None:
        return enlace_malo()
    clave = request.form.get("clave", "")
    if not 15 <= len(clave) <= 200:
        return render_template("restablecer.html", enlace=enlace,
                               aviso="La clave lleva entre 15 y 200 caracteres."), 400
    con = abierta()
    con.execute("UPDATE cuentas SET clave = ? WHERE id = ?",
                (generate_password_hash(clave), cuenta["id"]))
    cortar_sesiones(cuenta["id"])
    con.commit()
    return redirect(url_for("cuenta.ingresar"), 303)
