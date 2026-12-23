#!/usr/bin/env python3
"""Turnos de riego de Vivero Quintral (caso ficticio).

Contesta en http://127.0.0.1/ con la planilla de la semana y la humedad del suelo, y anota cada consulta.
La humedad se la pide a otro programa, que exige una clave. La clave la toma, una sola vez, al arrancar:
  1. de --clave, si está;
  2. si no, de la variable de entorno TURNOS_CLAVE;
  3. si no, del archivo clave-humedad de la carpeta que systemd nombra en CREDENTIALS_DIRECTORY.
"""
import argparse
import datetime
import os
import sys
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

PLANILLA = "/srv/vivero-quintral/planillas/semana.csv"
CONSULTAS = "/var/lib/turnos/consultas.txt"
HUMEDAD = "http://127.0.0.1:8640/humedad"

opciones = argparse.ArgumentParser()
opciones.add_argument("--clave", help="la clave para pedir la humedad")
opciones.add_argument("--detalle", action="store_true", help="anota en el registro cada pedido que hace, completo")
ARGS = opciones.parse_args()


def anotar(texto):
    print(f"turnos: {texto}", file=sys.stderr, flush=True)


def tomar_clave():
    if ARGS.clave:
        return ARGS.clave, "los argumentos"
    if os.environ.get("TURNOS_CLAVE"):
        return os.environ["TURNOS_CLAVE"], "el entorno"
    try:
        with open(os.path.join(os.environ["CREDENTIALS_DIRECTORY"], "clave-humedad"), encoding="utf-8") as f:
            clave = f.read().strip()
    except (KeyError, OSError) as error:
        sys.exit(f"turnos: no encontré la clave: {error!r}")
    return clave or sys.exit("turnos: el archivo de la clave está vacío"), "la credencial de systemd"


def pedir_humedad():
    cabecera = f"Bearer {CLAVE}"
    if ARGS.detalle:
        anotar(f"pido {HUMEDAD} con Authorization: {cabecera}")
    pedido = urllib.request.Request(HUMEDAD, headers={"Authorization": cabecera})
    abrir = urllib.request.build_opener(urllib.request.ProxyHandler({})).open
    with abrir(pedido, timeout=5) as respuesta:
        return respuesta.read().decode().strip()


class Turnos(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            with open(PLANILLA, encoding="utf-8") as f:
                texto = f.read()
            texto += f"Humedad del suelo: {pedir_humedad()} %\n"
            with open(CONSULTAS, "a", encoding="utf-8") as f:
                f.write(datetime.datetime.now().isoformat(timespec="seconds") + "\n")
            codigo = 200
        except urllib.error.HTTPError as error:
            anotar(f"la estación de humedad contestó {error.code}")
            texto, codigo = f"No pude pedir la humedad: contestó {error.code}.\n", 502
        except OSError as error:
            anotar(f"no pude atender: {error}")
            texto, codigo = "No pude atender el pedido. El motivo está en el registro.\n", 500
        cuerpo = texto.encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def log_message(self, *_):
        """Sin el renglón de cada pedido: las consultas quedan en consultas.txt."""


if __name__ == "__main__":
    CLAVE, origen = tomar_clave()
    anotar(f"tomé la clave de {origen}")
    try:
        servidor = HTTPServer(("127.0.0.1", 80), Turnos)
    except OSError as error:
        sys.exit(f"turnos: no pude abrir el puerto 80: {error}")
    anotar("atiendo en 127.0.0.1:80")
    servidor.serve_forever()
