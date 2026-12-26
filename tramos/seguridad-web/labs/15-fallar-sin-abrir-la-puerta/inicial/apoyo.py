"""Arma un taller de prueba, con su propia base y su propio registro temporales. Usa Flask."""
import json
import re
import tempfile
from datetime import date
from pathlib import Path

from werkzeug.security import generate_password_hash

from taller import create_app
from taller.datos import CUENTAS, conectar, crear
from taller.ingreso import abrir_sesion

CLAVE = "tornillo-verde-83"  # inventada: la de todas las cuentas de prueba
# Un hash rápido, solo para que las pruebas no tarden. En una base de verdad va el de siempre.
CLAVES = {nombre: generate_password_hash(CLAVE, method="pbkdf2:sha256:1") for _, nombre, _ in CUENTAS}


class Taller:
    def __init__(self):
        self.temporal = tempfile.TemporaryDirectory()
        self.ruta = str(Path(self.temporal.name) / "prueba.db")
        self.archivo = Path(self.temporal.name) / "registro.txt"
        crear(self.ruta, CLAVES)
        # Sin TESTING: con esa opción, algunos errores no llegan a la página de error.
        self.app = create_app({"BASE": self.ruta, "REGISTRO": str(self.archivo),
                               "HOY": lambda: date(2027, 3, 10), "COOKIE_SEGURA": False})

    def visita(self):
        """Un cliente de prueba de Flask que todavía no entró con ninguna cuenta."""
        cliente = self.app.test_client()
        # Lo que agrega el navegador cuando el pedido sale de una página de la aplicación.
        cliente.environ_base["HTTP_SEC_FETCH_SITE"] = "same-origin"
        return cliente

    def cliente(self, nombre):
        """Un cliente de prueba que ya tiene una sesión con esa cuenta."""
        con = conectar(self.ruta)
        cuenta = con.execute("SELECT id FROM cuentas WHERE nombre = ?", (nombre,)).fetchone()
        sesion = abrir_sesion(con, cuenta["id"])
        con.close()
        cliente = self.visita()
        cliente.set_cookie("sesion", sesion)
        return cliente

    def en_la_base(self, consulta, valores=()):
        """Corre una consulta directo en la base, sin pasar por la aplicación. Da las filas."""
        con = conectar(self.ruta)
        filas = [tuple(fila) for fila in con.execute(consulta, valores)]
        con.commit()
        con.close()
        return filas

    def como_quedo(self, numero):
        """El estado de una reparación, cuántos comentarios tiene y los repuestos que quedan."""
        [(estado,)] = self.en_la_base("SELECT estado FROM reparaciones WHERE id = ?", (numero,))
        [(comentarios,)] = self.en_la_base(
            "SELECT count(*) FROM comentarios WHERE reparacion_id = ?", (numero,))
        return estado, comentarios, dict(self.en_la_base("SELECT tipo, cantidad FROM repuestos"))

    def registro(self):
        """El registro entero, como un texto."""
        return self.archivo.read_text("utf-8") if self.archivo.exists() else ""

    def eventos(self):
        """El registro leído como lo lee un programa: un objeto JSON por renglón."""
        eventos = []
        for numero, renglon in enumerate(self.registro().split("\n")[:-1], 1):
            try:
                eventos.append(json.loads(renglon))
            except ValueError:
                raise AssertionError(f"El renglón {numero} del registro no es JSON: {renglon!r}") from None
        return eventos

    def cerrar(self):
        self.temporal.cleanup()


def numeros(respuesta):
    """Los números de las reparaciones que muestra una página, en el orden en que aparecen."""
    return [int(n) for n in re.findall(r'href="/reparaciones/(\d+)"', respuesta.text)]
