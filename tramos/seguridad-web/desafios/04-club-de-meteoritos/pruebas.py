"""Tus pruebas. Corren contra meteoritos.py, el de esta misma carpeta."""
import json
import tempfile
import unittest
from pathlib import Path

import meteoritos

CLAVE = "mto_" + "claveInventadaParaLasPruebas0123"
PNG, JPG = b"\x89PNG\r\n\x1a\n" + b"piedra", b"\xff\xd8\xff" + b"piedra"
DE_AFUERA = "192.31.196.10"  # una dirección pública: nadie se conecta de verdad


class Laboratorio:
    """El laboratorio de afuera, de mentira."""

    def __init__(self):
        self.pedidos = []
        self.anda = True

    def _entrar(self, clave):
        if not self.anda:
            raise ConnectionError(f"no contesta https://laboratorio.example/?clave={clave}")

    def analizar(self, clave, piedra):
        self._entrar(clave)
        self.pedidos.append(piedra)

    def resultado(self, clave, piedra):
        self._entrar(clave)
        return f"Piedra {piedra}: hierro y níquel"


class Red:
    """Internet, de mentira. Un nombre puede contestar distinto cada vez que se pregunta."""

    def __init__(self):
        self.nombres = {"rocas.example": [[DE_AFUERA]]}  # una lista de direcciones por pregunta
        self.paginas = {DE_AFUERA: {"codigo": 200, "pedazos": [b"Una piedra ", b"negra"]}}
        self.visitas = []  # las direcciones a las que se conectó
        self.bajados = 0  # cuántos pedazos se leyeron

    def resolver(self, nombre):
        respuestas = self.nombres.get(nombre) or [[nombre]]
        return respuestas.pop(0) if len(respuestas) > 1 else respuestas[0]

    def traer(self, direccion_ip, direccion):
        self.visitas.append(str(direccion_ip))
        pagina = self.paginas.get(str(direccion_ip), {"codigo": 200, "pedazos": [b"algo interno"]})
        return {**pagina, "pedazos": self._contar(pagina.get("pedazos", []))}

    def _contar(self, pedazos):
        for pedazo in pedazos:
            self.bajados += 1
            yield pedazo


class Pruebas(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.afuera = Path(temporal.name)  # lo que no se tiene que tocar
        (self.afuera / "fotos").mkdir()
        self.red, self.laboratorio = Red(), Laboratorio()
        self.club = self.arrancar({"CLAVE_LABORATORIO": CLAVE})

    def arrancar(self, entorno):
        club = meteoritos.Club(entorno, self.afuera / "fotos", self.red, self.laboratorio)
        self.addCleanup(club.con.close)
        return club

    def pedir(self, quien, metodo, camino, **datos):
        return self.club.pedir(quien, metodo, camino, **datos)

    def filas(self, tabla):
        return self.club.con.execute(f"SELECT * FROM {tabla}").fetchall()

    def test_lo_de_todos_los_dias(self):
        self.assertEqual(self.pedir("ana", "GET", "/piedra", piedra="1")[0], 200)
        self.assertEqual(self.pedir("ana", "POST", "/analisis", piedra="1")[0], 200)
        self.assertEqual((self.filas("cupos"), self.filas("analisis")), ([("ana", 1), ("beto", 0)], [(1, "ana", 1)]))
        nombre = self.pedir("ana", "POST", "/foto", nombre="piedra.png", contenido=PNG)[1]
        self.assertEqual(self.pedir("ana", "GET", "/foto", nombre=nombre)[:2], (200, PNG))
        self.assertEqual(self.pedir("ana", "POST", "/enlace", direccion="https://rocas.example/1")[:2],
                         (200, "Una piedra negra"))

    # Escribí las tuyas acá. El nombre de cada una tiene que empezar con test_.


if __name__ == "__main__":
    unittest.main()
