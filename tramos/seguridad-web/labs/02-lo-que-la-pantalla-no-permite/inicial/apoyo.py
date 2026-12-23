"""Arma un taller de prueba, con su propia base temporal, y entra con una cuenta."""
import tempfile
from datetime import date
from pathlib import Path

from taller import create_app
from taller.base import conectar, crear
from taller.ingreso import abrir_sesion

HOY = date(2027, 3, 10)  # para el taller de prueba, siempre es este día

# Lo que manda el formulario cuando alguien lo completa bien.
VALIDO = {
    "tipo": "bateria",
    "titulo": "No carga",
    "apellido": "Rivas",
    "fecha": "2027-03-15",
    "costo": "30000",
}


class Taller:
    def __init__(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = str(Path(self.carpeta.name) / "prueba.db")
        crear(self.ruta)
        self.app = create_app({"BASE": self.ruta, "HOY": lambda: HOY,
                               "COOKIE_SEGURA": False, "TESTING": True})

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

    def _filas(self, consulta):
        # Otra conexión: muestra lo guardado, no lo que la aplicación dice que guardó.
        con = conectar(self.ruta)
        filas = [dict(fila) for fila in con.execute(consulta)]
        con.close()
        return filas

    def reparaciones(self):
        return self._filas("SELECT * FROM reparaciones ORDER BY id")

    def comentarios(self):
        return self._filas("SELECT * FROM comentarios ORDER BY id")

    def cerrar(self):
        self.carpeta.cleanup()
