"""Muestra una charla entera. Uso: python3 correr.py antes C-1   o   python3 correr.py despues C-1"""
import json
import sys

import servicios
from agente import VERSIONES, empezar
from charlas import CHARLAS
from registro import RENGLONES


def cuerpo(mensaje):
    if mensaje.get("tipo") == "herramienta":
        return f"pide {mensaje['nombre']} {json.dumps(mensaje['argumentos'], ensure_ascii=False)}"
    if "resultado" in mensaje:
        return json.dumps(mensaje["resultado"], ensure_ascii=False)
    return mensaje["texto"]


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in VERSIONES or sys.argv[2] not in CHARLAS:
        sys.exit(f"Uso: python3 correr.py VERSION CHARLA\nVersiones: {', '.join(VERSIONES)}\nCharlas: {', '.join(CHARLAS)}")
    charla = CHARLAS[sys.argv[2]]
    empezar()
    print(f"Entró {charla['persona']}. Tarea: {charla['tarea']}.\n")
    for numero, mensaje in enumerate(VERSIONES[sys.argv[1]](charla)[0], 1):
        print(f"{numero}. {mensaje['rol']} (origen: {mensaje['origen']})\n   {cuerpo(mensaje)}")
    print("\nEl registro del agente")
    for renglon in RENGLONES:
        print(f"  {renglon}")
    print("\nEl libro de los servicios")
    for servicio, de, *resto in servicios.LIBRO:
        print(f"  {servicio}: con el token de {de}, {' '.join(resto)}")
    if not servicios.LIBRO:
        print("  nada")
