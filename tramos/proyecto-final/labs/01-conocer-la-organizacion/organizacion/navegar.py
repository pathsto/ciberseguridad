"""Pedidos a la web con las cuentas de prueba de conexion.json, sin navegador.

Uso: python3 navegar.py CUENTA RUTA            por ejemplo: python3 navegar.py lola /prestamos/3
     python3 navegar.py CUENTA --enviar RUTA campo=valor...
Con - como cuenta, el pedido va sin entrar.
"""
import http.client
import json
import re
import sys
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlencode, urlsplit


class Formularios(HTMLParser):
    """Junta los campos ocultos de cada formulario, según adónde manda."""

    def __init__(self, pagina):
        super().__init__()
        self.ocultos, self.actual = {}, None
        self.feed(pagina)

    def handle_starttag(self, etiqueta, atributos):
        atributos = dict(atributos)
        if etiqueta == "form":
            self.actual = self.ocultos.setdefault(atributos.get("action"), {})
        elif etiqueta == "input" and atributos.get("type") == "hidden" and self.actual is not None:
            self.actual[atributos.get("name")] = atributos.get("value") or ""

    def handle_endtag(self, etiqueta):
        if etiqueta == "form":
            self.actual = None


class Visita:
    """Un navegador mínimo: guarda las cookies y manda las cabeceras de la propia página."""

    def __init__(self, conexion):
        self.web = conexion["web"]
        self.cuentas = conexion["cuentas"]
        self.cookies = {}

    def pedir(self, metodo, ruta, datos=None, cabeceras=None):
        cabeceras = dict(cabeceras or {})
        cuerpo = None
        if self.cookies:
            cabeceras["Cookie"] = "; ".join(f"{n}={v}" for n, v in self.cookies.items())
        if metodo == "POST":
            cuerpo = urlencode(datos or {})
            cabeceras.setdefault("Content-Type", "application/x-www-form-urlencoded")
            cabeceras.setdefault("Origin", self.web)
            cabeceras.setdefault("Sec-Fetch-Site", "same-origin")
        enlace = http.client.HTTPConnection("127.0.0.1", urlsplit(self.web).port, timeout=20)
        try:
            enlace.request(metodo, ruta, cuerpo, cabeceras)
            respuesta = enlace.getresponse()
            texto = respuesta.read().decode("utf-8", "replace")
            for cookie in respuesta.msg.get_all("Set-Cookie") or []:
                nombre, _, valor = cookie.split(";")[0].partition("=")
                self.cookies[nombre.strip()] = valor.strip()
            self.destino = respuesta.getheader("Location")
            return respuesta.status, texto
        finally:
            enlace.close()

    def enviar(self, pagina, ruta, datos=None):
        """Abre la página, busca el formulario que manda a esa ruta y lo envía."""
        codigo, texto = self.pedir("GET", pagina)
        ocultos = Formularios(texto).ocultos
        if codigo != 200 or ruta not in ocultos:
            raise AssertionError(f"{pagina} ({codigo}) no muestra el formulario de {ruta}")
        return self.pedir("POST", ruta, {**ocultos[ruta], **(datos or {})})

    def entrar(self, usuario):
        codigo, _ = self.enviar("/ingresar", "/ingresar",
                                {"usuario": usuario, "clave": self.cuentas[usuario]})
        if codigo not in (200, 302, 303) or not self.cookies:
            raise AssertionError(f"{usuario} no pudo entrar ({codigo})")
        return self


def en_texto(pagina):
    """La página sin etiquetas, sin el menú y con un renglón por elemento."""
    pagina = re.sub(r"(?s)^.*?<h2>", "", pagina)
    pagina = re.sub(r"(?s)<form.*?</form>", "", pagina)
    pagina = re.sub(r"</(h2|li|p|pre)>", "\n", pagina)
    return unescape(re.sub(r"<[^>]+>", "", pagina)).strip()


def main(args):
    if len(args) < 2:
        sys.exit(__doc__)
    visita = Visita(json.loads((Path(__file__).parent / "conexion.json").read_text("utf-8")))
    if args[0] != "-":
        if args[0] not in visita.cuentas:
            sys.exit(f"No hay una cuenta {args[0]} en conexion.json.")
        visita.entrar(args[0])
    if args[1] == "--enviar":
        codigo, pagina = visita.pedir("POST", args[2], dict(a.split("=", 1) for a in args[3:]))
    else:
        codigo, pagina = visita.pedir("GET", args[1])
    print(codigo, en_texto(pagina) or f"sigue en {visita.destino}")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except ConnectionRefusedError:
        sys.exit("La web no contesta. Abrila en otra terminal con: python3 web/servir.py")
    except AssertionError as error:
        sys.exit(str(error))
