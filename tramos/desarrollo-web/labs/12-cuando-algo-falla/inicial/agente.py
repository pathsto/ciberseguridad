"""Un agente simulado, sin ningún modelo: pide que se revisen los matafuegos.
A simulated agent, with no model: it asks for the fire extinguishers (matafuegos) to be checked.

    python agente.py
"""
import json
import os
import sys
import urllib.error
import urllib.request
import uuid
from pathlib import Path

SERVIDOR = os.environ.get("ARREGLOS_SERVIDOR", "http://127.0.0.1:8121")
ESPERA = 2  # segundos que espera una respuesta / seconds it waits for an answer
PENDIENTE = Path(__file__).with_name("pendiente.json")
NUEVO = {"titulo": "Revisar los matafuegos", "detalle": "Mirar la fecha de carga.", "sector": "Garaje"}


def leer_token():
    token = os.environ.get("ARREGLOS_TOKEN")
    return token or Path(__file__).with_name("token-agente.txt").read_text(encoding="utf-8").strip()


def pedir(metodo, ruta, datos, cabeceras=None):
    """Devuelve el código y lo que llegó. Si no llegó una respuesta, el código es None.
    Returns the code and what arrived. If no answer arrived, the code is None."""
    cabeceras = {"Authorization": "Bearer " + leer_token(), "Content-Type": "application/json", **(cabeceras or {})}
    pedido = urllib.request.Request(SERVIDOR + ruta, json.dumps(datos).encode("utf-8"), cabeceras, method=metodo)
    try:
        with urllib.request.urlopen(pedido, timeout=ESPERA) as respuesta:
            return respuesta.status, json.load(respuesta)
    except urllib.error.HTTPError as error:
        return error.code, json.load(error)
    except OSError as error:  # timeout, conexión rechazada o cortada / timeout, connection refused or cut
        return None, {"error": str(error)}


def main():
    # Parte 4: cada operación necesita su clave. / Part 4: each operation needs its key.
    codigo, datos = pedir("POST", "/api/arreglos", NUEVO)
    if codigo is None:
        print("cargar: sin respuesta / no answer:", datos["error"])
        return 1
    print("cargar", codigo, datos.get("id", datos.get("error")))
    return 0 if codigo < 400 else 1


if __name__ == "__main__":
    sys.exit(main())
