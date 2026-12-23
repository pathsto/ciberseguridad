"""El servicio «turnos» de Vivero Quintral (caso ficticio): muestra los turnos de riego y los avisos.

Lee avisos.txt una sola vez, al arrancar. Por eso, después de corregirlo, hay que reiniciar el servicio.
Escucha solo en 127.0.0.1: no se ve desde otra máquina.
"""
import http.server
import pathlib

AVISOS = pathlib.Path("/srv/turnos/avisos.txt").read_text(encoding="utf-8")
PAGINA = "Turnos de riego\n- 7:00 invernadero norte\n- 18:30 almácigos\n\nAvisos\n" + AVISOS


class Turnos(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        cuerpo = PAGINA.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)


http.server.HTTPServer(("127.0.0.1", 8044), Turnos).serve_forever()
