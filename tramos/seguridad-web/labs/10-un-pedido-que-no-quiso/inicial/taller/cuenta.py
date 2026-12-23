"""Las páginas de quien entró: sus reparaciones, su correo y sus avisos."""
from flask import Blueprint, redirect, render_template, request, url_for

from .base import abierta
from .ingreso import pedir_cuenta

rutas = Blueprint("cuenta", __name__)


@rutas.get("/")
def lista():
    cuenta = pedir_cuenta()
    filas = abierta().execute("SELECT * FROM reparaciones WHERE cliente_id = ? ORDER BY id",
                              (cuenta["id"],)).fetchall()
    return render_template("lista.html", reparaciones=filas)


@rutas.get("/cuenta")
def ver():
    pedir_cuenta()
    return render_template("cuenta.html", error=None)


@rutas.post("/correo")
def correo():
    cuenta = pedir_cuenta()
    nuevo = request.form.get("correo", "").strip()
    antes, arroba, despues = nuevo.partition("@")
    if not (antes and arroba and despues) or len(nuevo) > 100 or " " in nuevo:
        return render_template("cuenta.html", error="Ese correo no tiene la forma esperada."), 400
    con = abierta()
    con.execute("UPDATE cuentas SET correo = ? WHERE id = ?", (nuevo, cuenta["id"]))
    con.commit()
    return redirect(url_for("cuenta.ver"), 303)


@rutas.get("/avisos")
def avisos():
    cuenta = pedir_cuenta()
    recibir = request.args.get("recibir")
    if recibir not in ("si", "no"):
        return render_template("cuenta.html", error="Elegí si querés recibir avisos."), 400
    con = abierta()
    con.execute("UPDATE cuentas SET avisos = ? WHERE id = ?", (recibir, cuenta["id"]))
    con.commit()
    return redirect(url_for("cuenta.ver"), 303)
