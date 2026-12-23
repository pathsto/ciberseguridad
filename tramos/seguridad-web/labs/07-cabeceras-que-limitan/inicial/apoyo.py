"""Arma un taller de prueba, con su propia base temporal, y entra con una cuenta."""
import tempfile
from datetime import date
from pathlib import Path

from taller import create_app
from taller.base import conectar, crear
from taller.ingreso import abrir_sesion

HOY = date(2027, 3, 10)  # para el taller de prueba, siempre es este día


class Taller:
    def __init__(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = str(Path(self.carpeta.name) / "prueba.db")
        crear(self.ruta)
        # Sin TESTING: así una falla del programa termina en un 500, como para cualquiera.
        self.app = create_app({"BASE": self.ruta, "HOY": lambda: HOY, "COOKIE_SEGURA": False})
        self.app.logger.disabled = True  # la falla provocada no llena la pantalla

    def cliente(self, nombre):
        """Un cliente de prueba de Flask que ya entró con esa cuenta."""
        con = conectar(self.ruta)
        cuenta = con.execute("SELECT id FROM cuentas WHERE nombre = ?", (nombre,)).fetchone()
        sesion = abrir_sesion(con, cuenta["id"])
        con.close()
        cliente = self.app.test_client()
        cliente.set_cookie("sesion", sesion)
        # Lo que agrega el navegador cuando el pedido sale de una página de la aplicación.
        cliente.environ_base["HTTP_SEC_FETCH_SITE"] = "same-origin"
        return cliente

    def romper(self):
        """Borra la tabla de comentarios: desde acá, ver una reparación falla."""
        con = conectar(self.ruta)
        con.execute("DROP TABLE comentarios")
        con.commit()
        con.close()

    def cerrar(self):
        self.carpeta.cleanup()
