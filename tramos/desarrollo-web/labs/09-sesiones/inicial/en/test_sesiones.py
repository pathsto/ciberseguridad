"""The tests for signing in and out. From trabajo/, with the environment activated:

    python -m unittest -v test_sesiones

Each test sets up its own database in a temporary folder: your arreglos.db isn't touched.
"""
import sqlite3
import tempfile
import unittest
from http.cookies import SimpleCookie
from pathlib import Path

from app import create_app

CLAVE = "una frase inventada para las pruebas"


class Sesiones(unittest.TestCase):
    def setUp(self):
        """Runs before each test: a new database, with a single account, "prueba"."""
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.ruta = Path(carpeta.name) / "prueba.db"
        app = create_app({"DATABASE": str(self.ruta), "TESTING": True})
        comandos = app.test_cli_runner()
        # The commands use this application's database, and not yours.
        with app.app_context():
            comandos.invoke(args=["crear-base"])
            comandos.invoke(args=["crear-cuenta", "prueba", "Cuenta de Prueba"], input=f"{CLAVE}\n{CLAVE}\n")
        # This client keeps no cookies: each request carries the token you give it, and no other.
        self.cliente = app.test_client(use_cookies=False)

    def entrar(self, usuario="prueba", clave=CLAVE):
        """Sends the form and returns the response."""
        return self.cliente.post("/entrar", data={"usuario": usuario, "clave": clave})

    def token(self):
        """Signs in with the "prueba" account and returns the token that came in Set-Cookie."""
        return SimpleCookie(self.entrar().headers["Set-Cookie"])["sesion"].value

    def pedir(self, metodo, ruta, token):
        """Makes a request with that token in the cookie and returns the response."""
        return self.cliente.open(ruta, method=metodo, headers={"Cookie": f"sesion={token}"})

    def cambiar_base(self, consulta, valores=()):
        """Changes something in this test's database, from another connection, and commits it."""
        con = sqlite3.connect(self.ruta)
        try:
            with con:
                con.execute(consulta, valores)
        finally:
            con.close()

    def test_sin_cookie(self):
        respuesta = self.cliente.get("/arreglos")
        self.assertEqual(respuesta.status_code, 303)
        self.assertEqual(respuesta.headers["Location"], "/entrar")

    def test_con_el_token(self):
        respuesta = self.pedir("GET", "/arreglos", self.token())
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("Cuenta de Prueba", respuesta.text)

    def test_salir(self):
        self.fail("Part 5: this test isn't written yet")

    def test_vencida(self):
        self.fail("Part 5: this test isn't written yet")

    def test_mismo_mensaje(self):
        self.fail("Part 5: this test isn't written yet")


if __name__ == "__main__":
    unittest.main()
