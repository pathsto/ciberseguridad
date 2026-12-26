"""Manda tus envíos a la aplicación, sin pasar por la página.
Sends your submissions to the application, without going through the page.

    python enviar.py         los diez / all ten
    python enviar.py 4       solo el 4, y muestra lo que llegó / only number 4, and shows what arrived
"""
import sys
import urllib.error
import urllib.request
from urllib.parse import urlencode

from envios import ENVIOS

DIRECCION = "http://127.0.0.1:8057/arreglos"


class NoSeguir(urllib.request.HTTPRedirectHandler):
    """urllib sigue un 303 por su cuenta y muestra el código de la página siguiente. Así no lo sigue.
    urllib follows a 303 on its own and shows the next page's code. This way it doesn't."""

    def redirect_request(self, *partes):
        return None


# ProxyHandler({}) va directo a tu máquina, sin intermediarios. / Straight to your machine, no proxies.
CLIENTE = urllib.request.build_opener(NoSeguir, urllib.request.ProxyHandler({}))


def mandar(campos, direccion=DIRECCION):
    """Hace un POST con esos campos. Devuelve (código, Location o None, HTML que llegó).
    Makes a POST with those fields. Returns (code, Location or None, HTML that arrived)."""
    # Completá esta función. / Complete this function.
    raise NotImplementedError("mandar")


def main(argumentos):
    elegidos = [int(a) for a in argumentos] or list(ENVIOS)
    for numero in elegidos:
        try:
            codigo, lugar, html = mandar(ENVIOS[numero])
        except urllib.error.URLError as error:
            print(f"{DIRECCION}: {error.reason}")
            print("¿Está abierto el servidor? / Is the server running?")
            return 1
        print(f"{numero:2}  {codigo}  {lugar or ''}".rstrip())
        if argumentos:
            print(html)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
