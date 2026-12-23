"""Cuenta los campos de una página y dice cuáles no tienen una etiqueta unida con for."""
import sys
from html.parser import HTMLParser

SIN_ETIQUETA = ("hidden", "submit", "reset", "button", "image")  # estos input no la necesitan


class Lector(HTMLParser):
    """Recorre el HTML y anota lo que encuentra."""

    def __init__(self):
        super().__init__()
        self.campos = []    # un diccionario por campo: {"name": ..., "id": ...}
        self.destinos = []  # el valor de cada for

    def handle_starttag(self, elemento, atributos):
        datos = dict(atributos)
        if elemento in ("input", "select", "textarea") and datos.get("type") not in SIN_ETIQUETA:
            self.campos.append({"name": datos.get("name"), "id": datos.get("id")})
        if elemento == "label" and datos.get("for"):
            self.destinos.append(datos["for"])


def campos_sin_etiqueta(campos, destinos):
    """Devuelve una lista con el name de cada campo cuyo id no está en destinos."""
    ____


if __name__ == "__main__":
    for ruta in sys.argv[1:]:
        lector = Lector()
        with open(ruta, encoding="utf-8") as archivo:
            lector.feed(archivo.read())
        faltan = campos_sin_etiqueta(lector.campos, lector.destinos)
        print(f"{ruta}: {len(lector.campos)} campos, {len(faltan)} sin etiqueta {faltan}")
