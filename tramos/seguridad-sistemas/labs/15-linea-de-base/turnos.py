#!/usr/bin/env python3
"""Turnos de riego de Vivero Quintral (caso ficticio). Muestra la planilla en http://127.0.0.1:8045/"""
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

PLANILLA = "/srv/vivero-quintral/turnos.csv"


class Turnos(BaseHTTPRequestHandler):
    def do_GET(self):
        with open(PLANILLA, "rb") as archivo:
            cuerpo = archivo.read()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)


servidor = HTTPServer(("127.0.0.1", 8045), Turnos)
print("turnos: atiendo en 127.0.0.1:8045", file=sys.stderr, flush=True)
servidor.serve_forever()
