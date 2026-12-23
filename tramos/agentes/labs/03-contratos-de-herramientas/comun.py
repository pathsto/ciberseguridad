# Lo que comparten los demás programas. No hace falta cambiarlo.
import json
import os
import sys

from herramientas import HERRAMIENTAS, ErrorDeHerramienta

CARPETA = os.path.dirname(os.path.abspath(__file__))


def leer_json(nombre):
    """Lee un archivo de esta carpeta, o la ruta completa que se le dé."""
    try:
        with open(os.path.join(CARPETA, nombre), encoding="utf-8") as archivo:
            return json.load(archivo)
    except OSError:
        sys.exit(f"No encuentro {nombre}.")
    except ValueError as error:
        sys.exit(f"{nombre} no es un JSON válido: {error}")


def atender(base, pedido, contratos, revisar):
    """Revisa un pedido y, si la forma está bien, lo ejecuta. Devuelve el mensaje para el modelo."""

    def mensaje(error, contenido):
        return {"rol": "herramienta", "id": pedido.get("id"), "error": error, "contenido": contenido}

    problemas = revisar(pedido, contratos)
    if problemas:
        return mensaje(True, "No se ejecutó: " + "; ".join(problemas) + ".")
    try:
        return mensaje(False, HERRAMIENTAS[pedido["nombre"]](base, **pedido["argumentos"]))
    except ErrorDeHerramienta as error:
        return mensaje(True, str(error))


def mostrar(base):
    print("Cómo quedó la base")
    for numero, tarea in base["tareas"].items():
        detalle = f" ({tarea['detalle']})" if tarea["detalle"] else ""
        print(f"  tarea {numero}: {tarea['accion']} {tarea['equipo']}{detalle}")
    for aviso in base["avisos"]:
        print(f"  aviso para {aviso['para']}, por la tarea {aviso['tarea']}: {aviso['texto']}")
    if not base["avisos"]:
        print("  avisos: ninguno")
