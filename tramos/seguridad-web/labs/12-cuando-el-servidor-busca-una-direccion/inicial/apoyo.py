"""Arma un taller de prueba, con su propia base temporal y su propia red simulada. Usa Flask."""
import tempfile
from collections import namedtuple
from datetime import date
from pathlib import Path

from taller import create_app
from taller.datos import conectar, crear
from taller.ingreso import abrir_sesion
from taller.red import Red, es_de_afuera

# codigo: el de la página. texto: la página. conexiones: a qué se conectó el servidor, en orden.
# adentro: de esas, las que no eran de afuera. bytes y segundos: lo que leyó y lo que tardó.
Resultado = namedtuple("Resultado", "codigo texto conexiones adentro bytes segundos")


class Taller:
    def __init__(self, red=Red):
        self.temporal = tempfile.TemporaryDirectory()
        self.ruta = str(Path(self.temporal.name) / "prueba.db")
        self.nueva_red = red
        crear(self.ruta)
        self.app = create_app({"BASE": self.ruta, "HOY": lambda: date(2027, 3, 10),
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

    def _pedir(self, ruta, datos=None):
        red = self.app.config["RED"] = self.nueva_red()
        respuesta = self.cliente("tomas").post(ruta, data=datos)
        adentro = [c for c in red.conexiones if not es_de_afuera(c)]
        return Resultado(respuesta.status_code, respuesta.text, list(red.conexiones), adentro,
                         red.bytes_leidos, red.reloj())

    def ficha(self, enlace):
        """Tomás pide la ficha de un repuesto con ese enlace."""
        return self._pedir("/repuestos/ficha", {"enlace": enlace})

    def agente(self, enlace):
        """Ana deja ese enlace en un comentario y Tomás le pide al agente que lo abra."""
        self.cliente("ana").post("/reparaciones/1/comentarios", data={"texto": "Mirá " + enlace})
        return self._pedir("/reparaciones/1/agente")

    def cerrar(self):
        self.temporal.cleanup()
