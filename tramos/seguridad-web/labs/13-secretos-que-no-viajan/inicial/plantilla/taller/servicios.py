"""Lo que el taller le pide a un servicio de afuera: avisos, horarios y repuestos."""
import logging

from flask import Blueprint, abort, current_app, jsonify, redirect, render_template, url_for

from .ingreso import pedir_rol
from .reparaciones import COSTOS, buscar

rutas = Blueprint("servicios", __name__)
registro = logging.getLogger("taller")

AVISOS = "@AVISOS@"


@rutas.post("/reparaciones/<int:numero>/avisar")
def avisar(numero):
    reparacion = buscar(pedir_rol("tecnico"), numero)
    current_app.config["SERVICIO"].pedir(AVISOS, "avisos", f"Reparación {numero}: {reparacion['estado']}")
    return redirect(url_for("reparaciones.ver", numero=numero), 303)


@rutas.get("/repuestos/<tipo>")
def repuesto(tipo):
    pedir_rol("tecnico")
    if tipo not in COSTOS:
        abort(404)
    clave = current_app.extensions["claves"].get("REPUESTOS", "")
    registro.info("pedido al servicio: repuestos tipo=%s clave=%s", tipo, clave)
    precio = current_app.config["SERVICIO"].pedir(clave, "repuestos", tipo)
    return render_template("repuesto.html", tipo=tipo, precio=precio)
