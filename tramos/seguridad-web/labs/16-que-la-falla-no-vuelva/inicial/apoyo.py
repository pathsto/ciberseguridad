"""Arma un taller de prueba, con su propia base temporal, y hace pedidos sin abrir ningún puerto."""
import tempfile
from datetime import date
from io import BytesIO
from pathlib import Path

from werkzeug.security import generate_password_hash

from taller import create_app
from taller.base import conectar, crear
from taller.ingreso import abrir_sesion

PNG = b"\x89PNG\r\n\x1a\n" + b"datos inventados"


class Taller:
    def __init__(self, **config):
        self.carpeta = tempfile.TemporaryDirectory()
        self.base = str(Path(self.carpeta.name) / "prueba.db")
        self.registro = Path(self.carpeta.name) / "registro.jsonl"
        self.reloj = 1_804_672_800.0  # el 10 de marzo de 2027, a las 10 de la mañana (UTC)
        crear(self.base)
        self.app = create_app({
            "BASE": self.base, "REGISTRO": str(self.registro), "COOKIE_SEGURA": False,
            "HOY": lambda: date(2027, 3, 10), "AHORA": lambda: self.reloj, **config})
        self.app.logger.disabled = True  # una falla provocada no llena la pantalla

    def anonimo(self):
        """Un cliente de prueba de Flask que todavía no entró."""
        cliente = self.app.test_client()
        # Lo que agrega el navegador cuando el pedido sale de una página de la aplicación.
        cliente.environ_base["HTTP_SEC_FETCH_SITE"] = "same-origin"
        return cliente

    def cliente(self, nombre):
        """Un cliente de prueba que ya entró con esa cuenta."""
        con = conectar(self.base)
        cuenta = con.execute("SELECT id FROM cuentas WHERE nombre = ?", (nombre,)).fetchone()
        sesion = abrir_sesion(con, cuenta["id"], self.reloj)
        con.close()
        cliente = self.anonimo()
        cliente.set_cookie("sesion", sesion)
        return cliente

    def rutas(self):
        """El nombre de cada ruta, y si su dirección lleva el número de una reparación."""
        return {regla.endpoint: "numero" in regla.arguments for regla in self.app.url_map.iter_rules()}

    def pedir(self, ruta, cuenta, numero=1, datos=None):
        """Pide una ruta por su nombre, por ejemplo «reparaciones.ver», con la sesión de esa cuenta."""
        regla = next(r for r in self.app.url_map.iter_rules() if r.endpoint == ruta)
        direccion = regla.rule.replace("<int:numero>", str(numero))
        # Un valor en bytes viaja como un archivo.
        datos = {campo: (BytesIO(valor), "foto.png") if isinstance(valor, bytes) else valor
                 for campo, valor in (datos or {}).items()}
        if "POST" in regla.methods:
            return self.cliente(cuenta).post(direccion, data=datos)
        return self.cliente(cuenta).get(direccion, query_string=datos)

    def guardado(self):
        """Todo lo que hay en las tablas de las reparaciones, para comparar antes y después."""
        con = conectar(self.base)
        tablas = {tabla: [tuple(fila) for fila in con.execute(f"SELECT * FROM {tabla}")]
                  for tabla in ("reparaciones", "comentarios", "fotos")}
        con.close()
        return tablas

    def poner_clave(self, nombre, clave):
        con = conectar(self.base)
        con.execute("UPDATE cuentas SET clave = ? WHERE nombre = ?", (generate_password_hash(clave), nombre))
        con.commit()
        con.close()

    def mensajes(self):
        """Los correos simulados con un código de recuperación: (cuenta, código)."""
        return list(self.app.extensions["mensajes"])

    def romper(self):
        """Borra la tabla de comentarios: desde acá, ver una reparación falla con un 500."""
        con = conectar(self.base)
        con.execute("DROP TABLE comentarios")
        con.commit()
        con.close()

    def cerrar(self):
        self.carpeta.cleanup()
