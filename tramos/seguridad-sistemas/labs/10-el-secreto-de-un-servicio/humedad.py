#!/usr/bin/env python3
"""La estación de humedad de Vivero Quintral (caso ficticio).

Contesta en http://127.0.0.1:8640/humedad solo a quien manda una clave vigente:
    Authorization: Bearer <clave>
No guarda las claves: guarda su hash, un nombre (k1, k2...) y si está vigente o retirada.
En el registro anota el nombre, nunca la clave.
"""
import hashlib
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

PUERTO = int(sys.argv[1]) if len(sys.argv) > 1 else 8640
CLAVES = sys.argv[2] if len(sys.argv) > 2 else "/var/lib/vivero-10/claves.json"


def quien(clave):
    """El nombre y el estado de una clave, o None si nunca se emitió."""
    huella = hashlib.sha256(clave.encode()).hexdigest()
    with open(CLAVES, encoding="utf-8") as f:  # la lee en cada pedido: un retiro vale enseguida
        for nombre, dato in json.load(f).items():
            if dato["sha256"] == huella:
                return nombre, dato["estado"]
    return None


class Humedad(BaseHTTPRequestHandler):
    def do_GET(self):
        tipo, _, clave = self.headers.get("Authorization", "").partition(" ")
        conocida = quien(clave.strip()) if tipo == "Bearer" else None
        if conocida and conocida[1] == "vigente":
            codigo, texto, nota = 200, "41\n", f"clave {conocida[0]}"
        elif conocida:
            codigo, texto, nota = 401, "Clave rechazada.\n", f"clave {conocida[0]}, retirada"
        else:
            codigo, texto, nota = 401, "Clave rechazada.\n", "clave desconocida"
        print(f"humedad: {codigo}, {nota}", file=sys.stderr, flush=True)
        self.send_response(codigo)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(texto.encode())))
        self.end_headers()
        self.wfile.write(texto.encode())

    def log_message(self, *_):
        """El renglón de siempre no hace falta: ya se anotó arriba."""


if __name__ == "__main__":
    servidor = HTTPServer(("127.0.0.1", PUERTO), Humedad)
    print(f"humedad: atiendo en 127.0.0.1:{servidor.server_port}", file=sys.stderr, flush=True)
    servidor.serve_forever()
