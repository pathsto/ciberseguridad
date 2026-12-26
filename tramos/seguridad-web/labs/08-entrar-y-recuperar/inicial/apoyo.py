"""Arma un taller de prueba, con base, mensajes y reloj propios, y muestra lo que ve quien lo usa."""
import hashlib
import json
import re
import tempfile
from collections import namedtuple
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

from flask.testing import FlaskClient
from werkzeug.security import generate_password_hash

from taller import create_app
from taller.base import CUENTAS, conectar, crear

DIRECCION = "http://127.0.0.1:8018"
# Claves inventadas, solo para las pruebas.
CLAVES = {nombre: f"clave de prueba de {nombre}" for _, nombre, _ in CUENTAS}
NUEVA = "otra clave, larga y nueva"

# Lo que se puede observar de una respuesta: el código, la página y cuántos hashes se calcularon.
Visto = namedtuple("Visto", "codigo pagina hashes")

_guardadas = {}


def _hashes_guardados():
    # Se calculan una sola vez: cada uno es lento a propósito.
    if not _guardadas:
        _guardadas.update({nombre: generate_password_hash(clave) for nombre, clave in CLAVES.items()})
    return _guardadas


@contextmanager
def contar_hashes():
    """Cuenta cada vez que se calcula scrypt, el hash lento con que se guardan las claves."""
    with patch("hashlib.scrypt", wraps=hashlib.scrypt) as contador:
        yield contador


class Reloj:
    """Marca siempre lo mismo, hasta que la prueba lo adelanta."""

    def __init__(self):
        self.segundos = 1_804_680_000

    def __call__(self):
        return self.segundos

    def avanzar(self, segundos):
        self.segundos += segundos


class Navegador(FlaskClient):
    """El cliente de prueba de Flask, que pide a la dirección del taller."""

    def open(self, *args, **kwargs):
        kwargs.setdefault("base_url", DIRECCION)
        return super().open(*args, **kwargs)


class Taller:
    def __init__(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = str(Path(self.carpeta.name) / "prueba.db")
        self.archivo = Path(self.carpeta.name) / "mensajes.jsonl"
        self.reloj = Reloj()
        crear(self.ruta, _hashes_guardados())
        self.app = create_app({"BASE": self.ruta, "MENSAJES": str(self.archivo),
                               "RELOJ": self.reloj, "COOKIE_SEGURA": False, "TESTING": True})
        self.app.test_client_class = Navegador

    def pedir(self, metodo, ruta, datos=None, cabeceras=None):
        """Manda un pedido desde un navegador nuevo, sin sesión, y devuelve lo que se vio."""
        # Sec-Fetch-Site es lo que agrega el navegador cuando el pedido sale de la propia aplicación.
        cabeceras = {"Sec-Fetch-Site": "same-origin", **(cabeceras or {})}
        with contar_hashes() as contador:
            respuesta = self.app.test_client().open(ruta, method=metodo, data=datos, headers=cabeceras)
        return Visto(respuesta.status_code, respuesta.text, contador.call_count)

    def entrar(self, nombre, clave):
        return self.pedir("POST", "/ingresar", {"nombre": nombre, "clave": clave})

    def pedir_enlace(self, nombre, cabeceras=None):
        return self.pedir("POST", "/recuperar", {"nombre": nombre}, cabeceras)

    def restablecer(self, enlace, nombre, clave):
        """Manda el formulario de la clave nueva. nombre es lo que viaja en el campo oculto."""
        ruta = enlace.removeprefix(DIRECCION)
        return self.pedir("POST", ruta, {"nombre": nombre, "clave": clave})

    def mensajes(self):
        """Los mensajes escritos hasta ahora, del primero al último."""
        if not self.archivo.exists():
            return []
        return [json.loads(renglon) for renglon in self.archivo.read_text("utf-8").splitlines()]

    def enlace(self):
        """La dirección que trae el último mensaje."""
        return re.search(r"https?://\S+", self.mensajes()[-1]["texto"]).group()

    def restablecimientos(self):
        """Las filas guardadas. Las lee otra conexión: muestra lo guardado, no lo que se dijo."""
        con = conectar(self.ruta)
        filas = [dict(fila) for fila in con.execute("SELECT * FROM restablecimientos")]
        con.close()
        return filas

    def cerrar(self):
        self.carpeta.cleanup()


def aviso(visto):
    """El aviso que muestra la página, sin el resto del HTML."""
    hallado = re.search(r'<p role="alert">(.*?)</p>', visto.pagina)
    return hallado.group(1) if hallado else "(sin aviso)"
