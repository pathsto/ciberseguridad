#!/usr/bin/env python3
"""Turnos de riego de Vivero Quintral (caso ficticio).

Contesta en http://127.0.0.1/ con la planilla de la semana y anota cada consulta.
Lee    /srv/vivero-quintral/planillas/semana.csv
Escribe /var/lib/turnos/consultas.txt
"""
import datetime
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

PLANILLA = "/srv/vivero-quintral/planillas/semana.csv"
CONSULTAS = "/var/lib/turnos/consultas.txt"


class Turnos(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            with open(PLANILLA, encoding="utf-8") as f:
                texto = f.read()
            with open(CONSULTAS, "a", encoding="utf-8") as f:
                f.write(datetime.datetime.now().isoformat(timespec="seconds") + "\n")
            codigo = 200
        except OSError as error:
            print(f"turnos: no pude atender: {error}", file=sys.stderr, flush=True)
            texto, codigo = "No pude atender el pedido. El motivo está en el registro.\n", 500
        cuerpo = texto.encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)


if __name__ == "__main__":
    try:
        servidor = HTTPServer(("127.0.0.1", 80), Turnos)
    except OSError as error:
        sys.exit(f"turnos: no pude abrir el puerto 80: {error}")
    print("turnos: atiendo en 127.0.0.1:80", file=sys.stderr, flush=True)
    servidor.serve_forever()
