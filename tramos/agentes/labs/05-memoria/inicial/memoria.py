"""Lo que el programa guarda y vuelve a leer. Faltan los tres pasos."""
import json
import sqlite3
from datetime import date, timedelta

from mesa import BASE

DIAS = 30  # cuánto dura una nota


def anotar_paso(encargo, pedido, resultado):
    """Guarda en la tabla pasos un paso que ya se hizo."""
    # Paso 1. Agregá una fila con encargo, pedido y resultado. Los dos últimos son
    # diccionarios: guardalos como texto con json.dumps. Que quede guardado.


def mensajes_de(encargo):
    """Rearma la lista de mensajes de un encargo con lo que hay en la base."""
    con = sqlite3.connect(BASE)
    texto = con.execute("SELECT texto FROM encargos WHERE id = ?", (encargo,)).fetchone()[0]
    mensajes = [{"rol": "persona", "texto": texto}]

    # Paso 2. Leé los pasos de este encargo, del primero al último. Por cada uno,
    # agregá a mensajes dos diccionarios: el pedido, con "rol": "modelo" y todos sus
    # campos, y el resultado, con "rol": "herramienta", "id" (el del pedido) y "resultado".

    con.close()
    return mensajes


def guardar_nota(propuesta, pertenece, origen, hoy):
    """Guarda una nota que propuso el modelo."""
    # Paso 3. Agregá una fila en notas. De la propuesta salen solo tema y dato.
    # pertenece y origen son los que recibe esta función; anotada es hoy, y vence,
    # hoy más DIAS. Que quede guardado.
