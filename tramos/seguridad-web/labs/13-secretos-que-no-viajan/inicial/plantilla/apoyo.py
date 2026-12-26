"""Arma un taller de prueba: su base, su servicio y sus claves son temporales."""
import re
import sys
import tempfile
from datetime import date
from pathlib import Path

from taller import create_app
from taller.base import conectar, crear
from taller.ingreso import abrir_sesion

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from servicio import Servicio  # noqa: E402

CLAVE = re.compile("tlr_[A-Za-z0-9]{32}")  # la forma de una clave del servicio
EJEMPLO = "tlr_CAMBIAR_ESTA_CLAVE"


class Taller:
    def __init__(self):
        self.temporal = tempfile.TemporaryDirectory()
        carpeta = Path(self.temporal.name)
        self.ruta = str(carpeta / "prueba.db")
        self.archivo = carpeta / "claves.env"
        crear(self.ruta)
        self.servicio = Servicio(carpeta / "servicio.json")
        self.claves = {nombre: self.servicio.emitir(nombre.lower())
                       for nombre in ("AVISOS", "TURNOS", "REPUESTOS")}
        self.app = self.arrancar(self.claves)

    def arrancar(self, claves):
        """Escribe un claves.env con ese diccionario y arma la aplicación."""
        self.archivo.write_text("".join(f"{n}={v}\n" for n, v in claves.items()), encoding="utf-8")
        return create_app({"BASE": self.ruta, "CLAVES": str(self.archivo), "SERVICIO": self.servicio,
                           "HOY": lambda: date(2027, 3, 10), "COOKIE_SEGURA": False})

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

    def cerrar(self):
        self.temporal.cleanup()
