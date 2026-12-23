"""Las páginas que solo ve quien entró. Cada cliente ve sus reparaciones y ninguna otra."""
from flask import Blueprint, abort, render_template

from .base import abierta
from .ingreso import pedir_cuenta

rutas = Blueprint("reparaciones", __name__)


@rutas.get("/")
def lista():
    cuenta = pedir_cuenta()
    filas = abierta().execute("SELECT * FROM reparaciones WHERE cliente_id = ? ORDER BY id",
                              (cuenta["id"],)).fetchall()
    return render_template("lista.html", reparaciones=filas)


@rutas.get("/reparaciones/<int:numero>")
def ver(numero):
    cuenta = pedir_cuenta()
    fila = abierta().execute("SELECT * FROM reparaciones WHERE id = ? AND cliente_id = ?",
                             (numero, cuenta["id"])).fetchone()
    if fila is None:
        abort(404)
    return render_template("reparacion.html", reparacion=fila)
