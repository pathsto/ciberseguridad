#!/usr/bin/env python3
"""Agenda de Calesitas Tornavira (caso ficticio). Muestra la agenda en http://127.0.0.1:8045/"""
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

PLANILLA = "/srv/tornavira/agenda.csv"


class Agenda(BaseHTTPRequestHandler):
    def do_GET(self):
        with open(PLANILLA, "rb") as archivo:
            cuerpo = archivo.read()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)


servidor = HTTPServer(("127.0.0.1", 8045), Agenda)
print("agenda: atiendo en 127.0.0.1:8045", file=sys.stderr, flush=True)
servidor.serve_forever()
