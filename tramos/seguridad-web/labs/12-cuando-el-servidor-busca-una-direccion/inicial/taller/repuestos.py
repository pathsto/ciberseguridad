"""Las páginas que usan enlaces.py. No hace falta tocarlas."""
from flask import Blueprint, abort, current_app, render_template, request

from . import agente, enlaces
from .base import abierta
from .ingreso import pedir_rol
from .reparaciones import buscar

rutas = Blueprint("repuestos", __name__)


def mostrar(funcion, enlace):
    """Llama a una función de enlaces.py. Afuera no se dice qué regla rechazó el enlace."""
    try:
        texto = funcion(current_app.config["RED"], enlace)
    except ValueError:  # Rechazado es un ValueError
        return render_template("pagina.html", texto=None), 400
    except OSError:  # no contestó, no existe; TimeoutError también es un OSError
        return render_template("pagina.html", texto=None), 502
    return render_template("pagina.html", texto=texto)


@rutas.post("/repuestos/ficha")
def ficha():
    pedir_rol("tecnico")
    return mostrar(enlaces.traer_ficha, request.form.get("enlace", "")[:300])


@rutas.post("/reparaciones/<int:numero>/agente")
def pagina_del_agente(numero):
    """El agente abre el último enlace que haya en los comentarios de esa reparación."""
    reparacion = buscar(pedir_rol("cliente", "tecnico", "coordinacion"), numero)
    comentarios = abierta().execute(
        "SELECT texto FROM comentarios WHERE reparacion_id = ? ORDER BY id", (reparacion["id"],))
    enlace = agente.elegir_enlace([c["texto"] for c in comentarios])
    if enlace is None:
        abort(404)
    return mostrar(enlaces.abrir_pagina, enlace)
