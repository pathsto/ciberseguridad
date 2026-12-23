"""Hace un pedido a tu propia máquina y muestra lo que llegó. No es el agente: usa el token que le des.
Makes one request to your own machine and shows what arrived. It isn't the agent.

    python pedir.py GET /api/arreglos
    python pedir.py GET /api/arreglos --token
    python pedir.py POST /api/arreglos --token --json archivo.json

--token manda el de token-agente.txt / sends the one in token-agente.txt
--json manda ese archivo como JSON / sends that file as JSON
"""
import argparse
import http.client
import os
import sys
from pathlib import Path


def main():
    lector = argparse.ArgumentParser(usage=__doc__)
    lector.add_argument("metodo")
    lector.add_argument("ruta")
    lector.add_argument("--token", action="store_true")
    lector.add_argument("--json")
    pide = lector.parse_args()
    cabeceras, cuerpo = {}, None
    if pide.token:
        token = Path(__file__).with_name("token-agente.txt").read_text(encoding="utf-8").strip()
        cabeceras["Authorization"] = "Bearer " + token
    if pide.json:
        cabeceras["Content-Type"] = "application/json"
        cuerpo = Path(pide.json).read_bytes()
    puerto = int(os.environ.get("PUERTO", "8111"))
    conexion = http.client.HTTPConnection("127.0.0.1", puerto, timeout=10)
    try:
        conexion.request(pide.metodo.upper(), pide.ruta, cuerpo, cabeceras)
        respuesta = conexion.getresponse()
        texto = respuesta.read().decode("utf-8", "replace")
    except OSError as error:
        print(f"127.0.0.1:{puerto}: {error}")
        print("¿Está abierto el servidor? / Is the server running?")
        return 1
    finally:
        conexion.close()
    print(f"{pide.metodo.upper()} {pide.ruta} -> {respuesta.status} {respuesta.reason}")
    for nombre in ("Content-Type", "Location", "WWW-Authenticate", "Allow"):
        if respuesta.getheader(nombre):
            print(f"{nombre}: {respuesta.getheader(nombre)}")
    print()
    print(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
