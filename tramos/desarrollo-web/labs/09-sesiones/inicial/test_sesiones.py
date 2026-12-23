"""Las pruebas de la entrada y la salida. Desde trabajo/, con el entorno activado:

    python -m unittest -v test_sesiones

Cada prueba arma su propia base en una carpeta temporal: tu arreglos.db no se toca.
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
        """Corre antes de cada prueba: base nueva, con una sola cuenta, «prueba»."""
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.ruta = Path(carpeta.name) / "prueba.db"
        app = create_app({"DATABASE": str(self.ruta), "TESTING": True})
        comandos = app.test_cli_runner()
        # Los comandos usan la base de esta aplicación, y no la tuya.
        with app.app_context():
            comandos.invoke(args=["crear-base"])
            comandos.invoke(args=["crear-cuenta", "prueba", "Cuenta de Prueba"], input=f"{CLAVE}\n{CLAVE}\n")
        # Este cliente no guarda cookies: cada pedido lleva el token que le des, y ninguno más.
        self.cliente = app.test_client(use_cookies=False)

    def entrar(self, usuario="prueba", clave=CLAVE):
        """Manda el formulario y devuelve la respuesta."""
        return self.cliente.post("/entrar", data={"usuario": usuario, "clave": clave})

    def token(self):
        """Entra con la cuenta «prueba» y devuelve el token que vino en Set-Cookie."""
        return SimpleCookie(self.entrar().headers["Set-Cookie"])["sesion"].value

    def pedir(self, metodo, ruta, token):
        """Hace un pedido con ese token en la cookie y devuelve la respuesta."""
        return self.cliente.open(ruta, method=metodo, headers={"Cookie": f"sesion={token}"})

    def cambiar_base(self, consulta, valores=()):
        """Cambia algo en la base de esta prueba, desde otra conexión, y lo confirma."""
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
        self.fail("Parte 5: falta escribir esta prueba")

    def test_vencida(self):
        self.fail("Parte 5: falta escribir esta prueba")

    def test_mismo_mensaje(self):
        self.fail("Parte 5: falta escribir esta prueba")


if __name__ == "__main__":
    unittest.main()
