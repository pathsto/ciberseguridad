"""El registro del taller: un archivo donde cada evento es un renglón."""
import secrets
import traceback
from datetime import datetime
from pathlib import Path

from flask import current_app, g


def referencia():
    """Un código al azar, el mismo para todo lo que pasa durante un pedido HTTP."""
    if "referencia" not in g:
        g.referencia = secrets.token_hex(6)
    return g.referencia


def lugar(error):
    """Qué excepción fue y en qué función del taller. Sin el mensaje, que puede traer datos."""
    pasos = traceback.extract_tb(error.__traceback__)
    propios = [p for p in pasos if Path(p.filename).parent == Path(__file__).parent]
    paso = (propios or pasos)[-1]
    return f"{type(error).__name__} en {Path(paso.filename).name}, {paso.name}"


def anotar(accion, objeto, resultado, detalle=""):
    """Agrega un evento. El resultado es hecho, negado o error."""
    cuenta = g.get("cuenta")
    nombre = cuenta["nombre"] if cuenta else "-"
    hora = datetime.now().strftime("%d/%m %H:%M")
    with open(current_app.config["REGISTRO"], "a", encoding="utf-8") as hoja:
        hoja.write(f"{hora} {nombre} {accion} {objeto} {resultado} {detalle}\n")
