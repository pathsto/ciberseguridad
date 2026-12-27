"""Tus pruebas. Corren contra caballeriza.py, el de esta misma carpeta."""
import unittest
from http.cookies import SimpleCookie

import caballeriza

IRMA, SAUL = "irma@correo.example", "saul@correo.example"
CLAVES = {IRMA: "clave de irma", SAUL: "clave de saul"}


class Navegador:
    """Guarda la cookie que le dan y la manda en cada pedido, como un navegador."""

    def __init__(self, servidor, cookie=""):
        self.servidor = servidor
        self.cookie = cookie  # el identificador de la sesión
        self.ultima = ""  # la última cabecera Set-Cookie, entera

    def pedir(self, metodo, camino, cabeceras=None, **datos):
        """Sin cabeceras, el pedido sale de una página de la caballeriza."""
        mandadas = dict({"Sec-Fetch-Site": "same-origin"} if cabeceras is None else cabeceras)
        if self.cookie:
            mandadas["Cookie"] = "sesion=" + self.cookie
        codigo, cuerpo, recibidas = self.servidor.pedir(metodo, camino, datos, mandadas)
        if "Set-Cookie" in recibidas:
            self.ultima = recibidas["Set-Cookie"]
            self.cookie = SimpleCookie(self.ultima)["sesion"].value
        return codigo, cuerpo

    def entrar(self, correo, clave=None):
        return self.pedir("POST", "/entrar", correo=correo, clave=clave or CLAVES[correo])


class Pruebas(unittest.TestCase):
    def setUp(self):
        self.servidor = caballeriza.Servidor()  # cada prueba empieza con uno recién hecho

    def navegador(self, cookie=""):
        return Navegador(self.servidor, cookie)

    def adentro(self, correo=IRMA):
        """Un navegador que ya entró."""
        nuevo = self.navegador()
        self.assertEqual(nuevo.entrar(correo)[0], 200)
        return nuevo

    def test_entrar_y_ver_los_gastos(self):
        self.assertEqual(self.adentro().pedir("GET", "/gastos"), (200, [("Herraje de Tormenta", "pendiente")]))
        self.assertEqual(self.navegador().pedir("GET", "/gastos")[0], 401)

    # Escribí las tuyas acá. El nombre de cada una tiene que empezar con test_.


if __name__ == "__main__":
    unittest.main()
