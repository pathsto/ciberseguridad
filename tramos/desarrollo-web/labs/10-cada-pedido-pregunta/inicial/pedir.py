"""Entra con una cuenta inventada, hace un pedido a tu propia máquina y muestra lo que llegó.
Signs in with a made-up account, makes one request to your own machine and shows what arrived.

    python pedir.py rsolis GET /arreglos/9
    python pedir.py rsolis POST /arreglos/7/estado estado=en_curso
    python pedir.py nadie GET /arreglos            (sin entrar / without signing in)

Otro puerto / another port: PUERTO=8102 python pedir.py ...
"""
import http.client
import os
import sys
from html.parser import HTMLParser
from urllib.parse import urlencode

from datos import CLAVE

PUERTO = int(os.environ.get("PUERTO", "8101"))


class Texto(HTMLParser):
    """Junta el texto de la página, sin las etiquetas. / Collects the page's text, without the tags."""

    def __init__(self):
        super().__init__()
        self.renglones, self.fuera = [], 0

    def handle_starttag(self, nombre, atributos):
        self.fuera += nombre in ("title", "header")

    def handle_endtag(self, nombre):
        self.fuera -= nombre in ("title", "header")

    def handle_data(self, datos):
        if not self.fuera:
            self.renglones += [" ".join(renglon.split()) for renglon in datos.splitlines() if renglon.strip()]


def pedir(metodo, ruta, datos="", cookie=""):
    conexion = http.client.HTTPConnection("127.0.0.1", PUERTO, timeout=10)
    try:
        conexion.request(metodo, ruta, datos, {"Cookie": cookie, "Content-Type": "application/x-www-form-urlencoded"})
        respuesta = conexion.getresponse()
        return respuesta, respuesta.read().decode("utf-8", "replace")
    finally:
        conexion.close()


def main(argumentos):
    if len(argumentos) < 3 or not argumentos[2].startswith("/") or not all("=" in c for c in argumentos[3:]):
        print(__doc__)
        return 2
    quien, metodo, ruta, *campos = argumentos
    cookie = ""
    try:
        if quien != "nadie":
            entrada, _ = pedir("POST", "/entrar", urlencode({"usuario": quien, "clave": CLAVE}))
            if entrada.status != 303:
                print(f"{quien}: no pudo entrar / couldn't sign in ({entrada.status})")
                return 1
            cookie = entrada.getheader("Set-Cookie").split(";")[0]
        respuesta, html = pedir(metodo.upper(), ruta, urlencode([tuple(c.split("=", 1)) for c in campos]), cookie)
        if cookie:
            pedir("POST", "/salir", cookie=cookie)
    except OSError as error:
        print(f"127.0.0.1:{PUERTO}: {error}")
        print("¿Está abierto el servidor? / Is the server running?")
        return 1
    print(f"{quien}: {metodo.upper()} {ruta} -> {respuesta.status} {respuesta.reason}")
    if respuesta.getheader("Location"):
        print(f"Location: {respuesta.getheader('Location')}")
        return 0
    lector = Texto()
    lector.feed(html)
    print(*lector.renglones, sep="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
