"""Ayudas para las pruebas. No hace falta cambiarlo.
Helpers for the tests. No need to change it.

Cada aplicación de prueba tiene su propia base, en una carpeta temporal: no toca arreglos.db.
Each test application has its own database, in a temporary folder: it doesn't touch arreglos.db.
"""
import os
import re
import sqlite3
import tempfile
from collections import namedtuple
from contextlib import contextmanager

import sesiones
from app import create_app
from crear_base import crear
from datos import ARREGLOS, PERSONAS

CUENTAS = {"nadie": None, "vive": 1, "mantenimiento": 2, "agente": 4}
PROPIO = {"vive": 12, "agente": 16}
AJENO = 13
Resultado = namedtuple("Resultado", "codigo hecho")


def la_persona(quien):
    """El diccionario de esa cuenta, o None para «nadie». / That account's dictionary, or None for "nadie"."""
    return next((dict(p) for p in PERSONAS if p["id"] == CUENTAS[quien]), None)


def el_arreglo(quien, cual):
    """Un arreglo «propio» o «ajeno» para esa cuenta, o None.
    A repair of that account's own ("propio") or someone else's ("ajeno"), or None."""
    numero = {None: None, "propio": PROPIO.get(quien), "ajeno": AJENO}[cual]
    return next((dict(a) for a in ARREGLOS if a["id"] == numero), None)


@contextmanager
def aplicacion():
    """Una aplicación nueva, con su base. / A new application, with its database."""
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = os.path.join(carpeta, "prueba.db")
        crear(ruta)
        yield create_app({"DATABASE": ruta, "TESTING": True})


def pedir(app, quien, metodo, ruta, datos=None):
    """Hace un pedido con la sesión de esa cuenta. / Makes a request with that account's session."""
    cliente = app.test_client()
    if CUENTAS[quien] is not None:
        with app.app_context():
            token = sesiones.abrir(CUENTAS[quien])
        cliente.set_cookie(sesiones.COOKIE, token)
    return cliente.open(ruta, method=metodo, data=datos)


def contar(app, consulta, *valores):
    con = sqlite3.connect(app.config["DATABASE"])
    try:
        return con.execute(consulta, valores).fetchone()[0]
    finally:
        con.close()


def hacer(quien, accion, cual=None):
    """Hace el pedido de una fila de la tabla y devuelve su código y si se hizo lo pedido.
    Makes the request for one row of the table and returns its code and whether it was done."""
    numero = (el_arreglo(quien, cual) or {}).get("id")
    with aplicacion() as app:
        if accion == "listar":
            respuesta = pedir(app, quien, "GET", "/arreglos")
            hecho = respuesta.status_code == 200
        elif accion == "ver":
            respuesta = pedir(app, quien, "GET", f"/arreglos/{numero}")
            hecho = el_arreglo(quien, cual)["detalle"] in respuesta.get_data(as_text=True)
        elif accion == "cargar":
            antes = contar(app, "SELECT count(*) FROM arreglos")
            respuesta = pedir(app, quien, "POST", "/arreglos",
                              {"titulo": "Timbre", "detalle": "No suena.", "sector": "Entrada"})
            hecho = contar(app, "SELECT count(*) FROM arreglos") == antes + 1
        elif accion == "cambiar_estado":
            respuesta = pedir(app, quien, "POST", f"/arreglos/{numero}/estado", {"estado": "en_curso"})
            hecho = contar(app, "SELECT estado FROM arreglos WHERE id = ?", numero) == "en_curso"
        elif accion == "salir":
            respuesta = pedir(app, quien, "POST", "/salir")
            # Entró para hacer el pedido: si salió, no queda ninguna sesión.
            # They signed in to make the request: if they signed out, no session is left.
            hecho = CUENTAS[quien] is not None and contar(app, "SELECT count(*) FROM sesiones") == 0
        else:
            raise ValueError(accion)
    return Resultado(respuesta.status_code, hecho)


def lista(quien):
    """Los números de los arreglos que le muestra /arreglos. / The numbers of the repairs /arreglos shows them."""
    with aplicacion() as app:
        html = pedir(app, quien, "GET", "/arreglos").get_data(as_text=True)
    return {int(numero) for numero in re.findall(r'href="/arreglos/([0-9]+)"', html)}
