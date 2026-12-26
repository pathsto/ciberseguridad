"""Las pruebas. No usan tu base ni leen las variables de entorno.
The tests. They don't use your database or read the environment variables.

    python -m unittest
"""
import tempfile
import unittest
from pathlib import Path

from app import create_app
from crear_base import crear
from datos import CLAVE


class Aplicacion(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.ruta = str(Path(carpeta.name).resolve() / "prueba.db")
        crear(self.ruta)

    def cliente(self, secure=False):
        """Un cliente de prueba para la aplicación, con esa configuración.
        A test client for the application, with that configuration."""
        return create_app({"DATABASE": self.ruta, "PUERTO": 8141,
                           "MINUTOS_DE_SESION": 480, "COOKIE_SECURE": secure}).test_client()

    def entrar(self, cliente, usuario="taller"):
        """Entra y devuelve la respuesta. / Signs in and returns the response."""
        return cliente.post("/entrar", data={"usuario": usuario, "clave": CLAVE})

    def test_sin_sesion(self):
        respuesta = self.cliente().get("/arreglos")
        self.assertEqual((respuesta.status_code, respuesta.headers["Location"]), (303, "/entrar"))

    def test_cada_cuenta_ve_lo_suyo(self):
        for usuario, codigo in (("taller", 200), ("rsolis", 404)):
            with self.subTest(usuario=usuario):
                cliente = self.cliente()
                self.entrar(cliente, usuario)
                self.assertEqual(cliente.get("/arreglos/9").status_code, codigo)

    def test_estado(self):
        self.assertEqual(self.cliente().get("/estado").status_code, 200)

    def test_cookie_secure(self):
        self.fail("Parte 2: falta escribir esta prueba. / Part 2: this test still has to be written.")


if __name__ == "__main__":
    unittest.main()
