"""Tus pruebas. Corren contra hilanderia.py, el de esta misma carpeta."""
import json
import unittest
from html.parser import HTMLParser

import hilanderia


class Lector(HTMLParser):
    """Lee una página como lo haría un navegador, sin abrirla."""

    def __init__(self, pagina):
        super().__init__()
        self.etiquetas = []  # cada una, con sus atributos: ("img", {"src": …, "alt": …})
        self.textos = {}  # lo que hay adentro de cada etiqueta: {"h1": "Musgo", …}
        self.adentro = ""
        self.feed(pagina)
        self.close()

    def handle_starttag(self, nombre, atributos):
        self.etiquetas.append((nombre, dict(atributos)))
        self.adentro = nombre

    def handle_endtag(self, nombre):
        self.adentro = ""

    def handle_data(self, texto):
        self.textos[self.adentro] = self.textos.get(self.adentro, "") + texto

    def atributos(self, nombre):
        """Los atributos de la primera etiqueta con ese nombre, o None si no hay."""
        return next((atributos for etiqueta, atributos in self.etiquetas if etiqueta == nombre), None)

    def dato(self):
        """El dato que recibe el script de la página, ya leído."""
        script = self.textos["script"]
        return json.JSONDecoder().raw_decode(script, script.index("{"))[0]


class Pruebas(unittest.TestCase):
    def setUp(self):
        self.con = hilanderia.nueva()  # cada prueba empieza con la base recién hecha

    def pedir(self, metodo, camino, **datos):
        return hilanderia.pedir(self.con, metodo, camino, **datos)

    def cargar(self, **cambios):
        """Carga una partida como lo haría una tintorera y devuelve su número."""
        datos = {"nombre": "Arena", "color": "ocre", "kilos": "5", "nota": "", "taller": "https://tinas.example/"}
        return self.pedir("POST", "/partida", **{**datos, **cambios})[1]

    def test_buscar_una_partida(self):
        codigo, nombres, cabeceras = self.pedir("GET", "/buscar", texto="Mus")
        self.assertEqual((codigo, nombres), (200, ["Musgo"]))

    def test_la_pagina_de_una_partida(self):
        codigo, pagina, cabeceras = self.pedir("GET", "/partida", id="1")
        self.assertEqual(Lector(pagina).textos["h1"], "Musgo")

    # Escribí las tuyas acá. El nombre de cada una tiene que empezar con test_.


if __name__ == "__main__":
    unittest.main()
