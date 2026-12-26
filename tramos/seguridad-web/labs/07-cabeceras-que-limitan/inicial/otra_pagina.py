"""Otra página, en otro puerto de esta máquina, que intenta mostrar el taller en un marco."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGINA = """<!doctype html>
<html lang="es">
<meta charset="utf-8">
<title>Otra página</title>
<h1>Esta página no es del taller</h1>
<iframe src="http://127.0.0.1:8018/reparaciones/1" width="700" height="400"></iframe>
</html>
"""


class Otra(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(PAGINA.encode())


print("Otra página en http://127.0.0.1:8019 (Ctrl y C para cortar)", flush=True)
# De a varios: hay navegadores que abren una conexión de más y la dejan esperando.
ThreadingHTTPServer(("127.0.0.1", 8019), Otra).serve_forever()
