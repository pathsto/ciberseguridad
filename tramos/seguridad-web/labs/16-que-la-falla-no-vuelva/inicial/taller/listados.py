"""Búsquedas, exportación, el agente simulado y los precios de los proveedores."""
import re
from urllib.parse import urlsplit

from flask import Blueprint, abort, current_app, g, render_template, request

from .base import abierta
from .ingreso import permitir
from .reparaciones import buscar_permitida, texto_plano, visibles

rutas = Blueprint("listados", __name__)

ORDENES = ("fecha", "titulo", "costo")
PROVEEDORES = ("repuestos.example", "pantallas.example")


@rutas.get("/buscar")
@permitir("cliente")
def buscar():
    apellido = request.args.get("apellido", "")
    filas = abierta().execute(
        "SELECT * FROM reparaciones WHERE cliente_id = ? AND apellido = ? ORDER BY id",
        (g.cuenta["id"], apellido)).fetchall()
    return render_template("lista.html", reparaciones=filas)


@rutas.get("/ordenadas")
@permitir("cliente")
def ordenadas():
    orden = request.args.get("orden", "fecha")
    if orden not in ORDENES:
        abort(400)
    filas = abierta().execute(
        "SELECT * FROM reparaciones WHERE cliente_id = ? ORDER BY " + orden, (g.cuenta["id"],)).fetchall()
    return render_template("lista.html", reparaciones=filas)


@rutas.get("/exportar")
@permitir("cliente", "tecnico", "coordinacion")
def exportar():
    """Varias reparaciones en texto, por ejemplo /exportar?numeros=1,3."""
    pedido = request.args.get("numeros", "")
    if not re.fullmatch(r"[0-9]{1,6}(,[0-9]{1,6}){0,19}", pedido):
        abort(400)
    renglones = []
    for numero in pedido.split(","):
        fila = abierta().execute("SELECT * FROM reparaciones WHERE id = ?", (int(numero),)).fetchone()
        if fila is None:
            abort(404)
        renglones.append(f"{fila['id']};{fila['titulo']};{fila['estado']}")
    return texto_plano("\n".join(renglones))


@rutas.get("/resumen")
@permitir("cliente", "tecnico", "coordinacion")
def resumen():
    """El agente simulado: resume lo que puede ver quien se lo pide. No usa ningún modelo."""
    filas = visibles()
    frases = [f"{fila['titulo']} está {fila['estado']}." for fila in filas]
    return texto_plano(" ".join([f"Hay {len(filas)} reparaciones."] + frases))


def sin_conexion(direccion):
    """Simula la respuesta de un proveedor. El taller de la clase no sale a la red."""
    return "Precio simulado: 12000"


def de_un_proveedor(direccion):
    """¿Es una dirección https de un proveedor de la lista?"""
    try:
        partes = urlsplit(direccion)
        puerto = partes.port
    except ValueError:
        return False
    return (partes.scheme == "https" and partes.hostname in PROVEEDORES
            and puerto in (None, 443) and partes.username is None)


@rutas.get("/precio")
@permitir("tecnico", "coordinacion")
def precio():
    """Le pregunta el precio de un repuesto a la página de un proveedor."""
    direccion = request.args.get("direccion", "")
    if not de_un_proveedor(direccion):
        abort(400)
    return texto_plano(current_app.config["CONSULTAR"](direccion))
