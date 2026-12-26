"""Lo que la aplicación promete. / What the application promises.

    python -m unittest

Cada prueba usa una base propia, en una carpeta temporal.
Each test uses its own database, in a temporary folder.
"""
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from app import crear_base, create_app


class PruebasDeArreglos(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.base = Path(carpeta.name) / "prueba.db"
        crear_base(self.base)
        self.cliente = create_app({"BASE": self.base, "TESTING": True}).test_client()

    def enviar(self, **cambios):
        datos = {"titulo": "Luz quemada", "detalle": "La del pasillo.", "sector": "Escalera", **cambios}
        return self.cliente.post("/arreglos", data=datos).status_code

    def guardados(self):
        with closing(sqlite3.connect(self.base)) as base:
            return base.execute("SELECT titulo, detalle FROM arreglos").fetchall()

    def test_lista_vacia(self):
        respuesta = self.cliente.get("/arreglos")
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("Todavía no hay arreglos.", respuesta.text)

    def test_arreglo_que_no_esta(self):
        self.assertEqual(self.cliente.get("/arreglos/99").status_code, 404)

    def test_envio_valido(self):
        self.assertEqual(self.enviar(), 303)
        self.assertEqual(self.guardados(), [("Luz quemada", "La del pasillo.")])

    def test_sin_titulo(self):
        self.assertEqual(self.enviar(titulo=" "), 422)
        self.assertEqual(self.guardados(), [])

    def test_detalle_mas_largo_permitido(self):
        """2000 caracteres entran, también si son emojis. / 2000 characters fit, emojis included."""
        self.assertEqual(self.enviar(detalle="🔧" * 2000), 303)
        self.assertEqual(self.guardados(), [("Luz quemada", "🔧" * 2000)])

    def test_formulario_enorme(self):
        """Más de 500 kB: 413, sin leer el envío. / More than 500 kB: 413, without reading the submission."""
        self.assertEqual(self.enviar(detalle="a" * 500_000), 413)
        self.assertEqual(self.guardados(), [])


if __name__ == "__main__":
    unittest.main()
