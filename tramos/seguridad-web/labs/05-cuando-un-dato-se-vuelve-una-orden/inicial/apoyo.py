"""Arma un taller de prueba, con su propia base y su propia carpeta temporales. Usa Flask."""
import re
import tempfile
from datetime import date
from pathlib import Path

from taller import create_app
from taller.datos import conectar, crear
from taller.ingreso import abrir_sesion

DE_ANA = [1, 3, 5]


class Taller:
    def __init__(self):
        self.temporal = tempfile.TemporaryDirectory()
        self.ruta = str(Path(self.temporal.name) / "prueba.db")
        self.carpeta = Path(self.temporal.name) / "etiquetas"
        crear(self.ruta)
        self.app = create_app({"BASE": self.ruta, "ETIQUETAS": str(self.carpeta),
                               "HOY": lambda: date(2027, 3, 10), "COOKIE_SEGURA": False,
                               "TESTING": True})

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

    def agregar(self, titulo):
        """Carga una reparación de Ana con ese título, se la asigna a Tomás y da su número."""
        con = conectar(self.ruta)
        numero = con.execute(
            "INSERT INTO reparaciones (cliente_id, tecnico_id, tipo, titulo, apellido, fecha, costo)"
            " VALUES (1, 3, 'revision', ?, 'Rivas', '2027-03-16', 8000)", (titulo,)).lastrowid
        con.commit()
        con.close()
        return numero

    def agente_propone(self, campo, operador, valor):
        """Desde ahora, el agente contesta siempre este filtro."""
        propuesta = {"campo": campo, "operador": operador, "valor": valor}
        self.app.config["AGENTE"] = lambda pedido: dict(propuesta)

    def etiquetas(self):
        """Los renglones que escribió el programa de etiquetas."""
        hoja = self.carpeta / "etiquetas.txt"
        return hoja.read_text("utf-8").split("\n")[:-1] if hoja.exists() else []

    def archivos(self):
        """Los nombres de lo que hay en la carpeta de etiquetas."""
        return sorted(a.name for a in self.carpeta.iterdir()) if self.carpeta.exists() else []

    def cerrar(self):
        self.temporal.cleanup()


def numeros(respuesta):
    """Los números de las reparaciones que muestra una página, en el orden en que aparecen."""
    return [int(n) for n in re.findall(r'href="/reparaciones/(\d+)"', respuesta.text)]
