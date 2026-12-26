"""Un taller de prueba con base temporal, y navegadores que dicen de qué página sale cada pedido."""
import tempfile
from html.parser import HTMLParser
from pathlib import Path

from werkzeug.security import generate_password_hash

from taller import create_app
from taller.base import conectar, crear

TALLER = "http://127.0.0.1:8018"
CLAVES = {"ana": "clave de prueba de Ana", "bruno": "clave de prueba de Bruno"}
# Un hash rápido, solo para que las pruebas no tarden: estas contraseñas están a la vista.
HASHES = {nombre: generate_password_hash(clave, "pbkdf2:sha256:1000") for nombre, clave in CLAVES.items()}

# Las cabeceras que agrega el navegador, según de qué página sale el pedido.
PROPIA = {"Sec-Fetch-Site": "same-origin", "Origin": TALLER}
MISMO_SITIO = {"Sec-Fetch-Site": "same-site", "Origin": "http://127.0.0.1:8019"}
OTRO_SITIO = {"Sec-Fetch-Site": "cross-site", "Origin": "http://localhost:8019"}


class Formularios(HTMLParser):
    """Junta los campos ocultos de cada formulario de una página."""
    def __init__(self, html):
        super().__init__()
        self.ocultos, self.actual = {}, None
        self.feed(html)

    def handle_starttag(self, etiqueta, atributos):
        atributos = dict(atributos)
        if etiqueta == "form":
            self.actual = self.ocultos.setdefault(atributos.get("action"), {})
        elif etiqueta == "input" and atributos.get("type") == "hidden" and self.actual is not None:
            self.actual[atributos.get("name")] = atributos.get("value") or ""

    def handle_endtag(self, etiqueta):
        if etiqueta == "form":
            self.actual = None


class Navegador:
    """Manda pedidos y guarda sus cookies en un diccionario. No abre ningún puerto."""
    def __init__(self, app):
        self.cliente = app.test_client(use_cookies=False)
        self.cookies = {}

    def pedir(self, metodo, ruta, desde=PROPIA, **datos):
        """desde son las cabeceras del origen. La cookie va siempre: es el peor caso."""
        cabeceras = dict(desde)
        if self.cookies:
            cabeceras["Cookie"] = "; ".join(f"{n}={v}" for n, v in self.cookies.items())
        respuesta = self.cliente.open(ruta, base_url=TALLER, method=metodo, data=datos, headers=cabeceras)
        for renglon in respuesta.headers.getlist("Set-Cookie"):
            nombre, _, valor = renglon.split(";")[0].partition("=")
            if "max-age=0" in renglon.lower():
                self.cookies.pop(nombre, None)
            else:
                self.cookies[nombre] = valor
        return respuesta

    def ingresar(self, nombre, desde=PROPIA):
        return self.pedir("POST", "/ingresar", desde, nombre=nombre, clave=CLAVES[nombre])

    def ocultos(self, accion):
        """Los campos ocultos que trae hoy, en «Mi cuenta», el formulario que va a esa ruta."""
        html = self.pedir("GET", "/cuenta", {"Sec-Fetch-Site": "same-origin"}).get_data(as_text=True)
        return Formularios(html).ocultos.get(accion, {})


class Taller:
    def __init__(self, **config):
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = str(Path(self.carpeta.name) / "prueba.db")
        crear(self.ruta, HASHES)
        self.app = create_app({"BASE": self.ruta, **config})

    def navegador(self, cuenta=None):
        """Un navegador nuevo. Con el nombre de una cuenta, ya entró con ella."""
        nuevo = Navegador(self.app)
        if cuenta:
            nuevo.ingresar(cuenta)
        return nuevo

    def guardado(self, nombre, columna):
        """Lo que dice la base, leída por otra conexión: columna es "correo" o "avisos"."""
        con = conectar(self.ruta)
        fila = con.execute("SELECT correo, avisos FROM cuentas WHERE nombre = ?", (nombre,)).fetchone()
        con.close()
        return fila[columna]

    def cerrar(self):
        self.carpeta.cleanup()
