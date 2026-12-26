"""Un agente simulado: decide con dos reglas escritas acá, sin ningún modelo.
A simulated agent: it decides with two rules written here, with no model.

    python agente.py
"""
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

SERVIDOR = os.environ.get("ARREGLOS_SERVIDOR", "http://127.0.0.1:8111")


def leer_token():
    """De la variable ARREGLOS_TOKEN o, si no está, del archivo. / From the variable or, if missing, the file."""
    token = os.environ.get("ARREGLOS_TOKEN")
    return token or Path(__file__).with_name("token-agente.txt").read_text(encoding="utf-8").strip()


def pedir(metodo, ruta, datos=None):
    """Hace un pedido y devuelve el código y lo que llegó. / Makes a request; returns the code and what arrived."""
    # Parte 6: falta mandar el token, y que un 403 no corte el programa.
    # Part 6: the token isn't sent yet, and a 403 shouldn't stop the program.
    cabeceras = {}
    cuerpo = None
    if datos is not None:
        cabeceras["Content-Type"] = "application/json"
        cuerpo = json.dumps(datos).encode("utf-8")
    pedido = urllib.request.Request(SERVIDOR + ruta, cuerpo, cabeceras, method=metodo)
    with urllib.request.urlopen(pedido, timeout=10) as respuesta:
        return respuesta.status, json.load(respuesta)


def main():
    codigo, datos = pedir("GET", "/api/arreglos")
    print("listar", codigo)
    if codigo != 200:
        print(datos["error"])
        return 1
    # Regla 1: si nadie pidió revisar los matafuegos, pedirlo.
    # Rule 1: if nobody has asked for the fire extinguishers (matafuegos) to be checked, ask for it.
    pedidos = [arreglo for arreglo in datos["arreglos"] if "matafuegos" in arreglo["titulo"].lower()]
    if pedidos:
        numero = pedidos[0]["id"]
        print("ya estaba:", numero)
    else:
        codigo, nuevo = pedir("POST", "/api/arreglos", {
            "titulo": "Revisar los matafuegos", "detalle": "Mirar la fecha de carga.", "sector": "Garaje"})
        print("cargar", codigo)
        if codigo != 201:
            print(nuevo["error"])
            return 1
        numero = nuevo["id"]
    # Regla 2: intentar cerrarlo. Si no puede, no insiste. / Rule 2: try to close it. If it can't, it doesn't insist.
    codigo, datos = pedir("POST", f"/api/arreglos/{numero}/estado", {"estado": "cerrado"})
    print("cambiar", codigo, datos.get("error", ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
