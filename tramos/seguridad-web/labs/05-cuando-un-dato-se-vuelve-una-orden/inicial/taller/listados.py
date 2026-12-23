"""Las rutas de las listas y de la etiqueta. Llaman a consultas.py y a etiquetas.py: no se tocan."""
from pathlib import Path

from flask import Blueprint, abort, current_app, redirect, render_template, request, url_for

from . import consultas, etiquetas
from .base import abierta
from .ingreso import pedir_rol
from .reparaciones import buscar as buscar_reparacion

rutas = Blueprint("listados", __name__)


def mostrar(funcion, dato):
    cuenta = pedir_rol("cliente")
    try:
        filas = funcion(abierta(), cuenta["id"], dato)
    except ValueError:
        return render_template("error.html"), 400
    if filas is None:
        abort(404)
    return render_template("filas.html", filas=filas)


@rutas.get("/buscar")
def buscar():
    return mostrar(consultas.buscar, request.args.get("apellido", ""))


@rutas.get("/ordenadas")
def ordenadas():
    return mostrar(consultas.ordenar, request.args.get("orden", "fecha"))


@rutas.post("/filtros")
def guardar_filtro():
    cuenta = pedir_rol("cliente")
    texto = request.form.get("texto", "").strip()
    if not 1 <= len(texto) <= 80:
        return render_template("error.html"), 400
    numero = consultas.guardar_filtro(abierta(), cuenta["id"], texto)
    return redirect(url_for("listados.aplicar_filtro", numero=numero), 303)


@rutas.get("/filtros/<int:numero>")
def aplicar_filtro(numero):
    return mostrar(consultas.aplicar_filtro, numero)


@rutas.get("/agente")
def agente():
    pedir_rol("cliente")
    propuesta = current_app.config["AGENTE"](request.args.get("pedido", ""))
    return mostrar(consultas.filtrar_con_agente, propuesta)


@rutas.post("/reparaciones/<int:numero>/etiqueta")
def etiqueta(numero):
    reparacion = buscar_reparacion(pedir_rol("tecnico"), numero)
    carpeta = Path(current_app.config["ETIQUETAS"])
    carpeta.mkdir(exist_ok=True)
    etiquetas.imprimir(reparacion["id"], reparacion["titulo"], carpeta)
    return redirect(url_for("reparaciones.ver", numero=numero), 303)
