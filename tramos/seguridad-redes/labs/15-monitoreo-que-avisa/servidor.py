"""El servidor de la red de prueba. Lo arranca red.sh, dentro de sr15-servidores.

Escucha en los puertos 80 y 8080, contesta siempre lo mismo y anota cada pedido.
Uso: servidor.py REGISTRO UID GID
"""
import os
import sys
import threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Pedido(BaseHTTPRequestHandler):
    def do_GET(self):
        cuerpo = "Datos inventados.\n".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)
        hora = datetime.now(timezone.utc).strftime("%H:%M:%S")
        with open(sys.argv[1], "a", encoding="utf-8") as registro:
            registro.write(f"{hora}  {self.client_address[0]}  :{self.server.server_port}  {self.command} {self.path}  200\n")

    def log_message(self, *_):
        pass


servidores = [ThreadingHTTPServer(("10.15.2.10", puerto), Pedido) for puerto in (80, 8080)]
# Los puertos bajos piden root. Una vez abiertos, sigue como la persona que corrió sudo.
os.setgroups([])
os.setgid(int(sys.argv[3]))
os.setuid(int(sys.argv[2]))
for servidor in servidores:
    threading.Thread(target=servidor.serve_forever).start()
