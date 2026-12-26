"""Un taller de prueba con base temporal, reloj propio y navegadores que se pueden copiar."""
import tempfile
from pathlib import Path

from werkzeug.security import generate_password_hash

from taller import create_app
from taller.base import conectar, crear

CLAVES = {"ana": "clave de prueba de Ana", "bruno": "clave de prueba de Bruno"}
CLAVE_NUEVA = "otra clave de prueba"
# Un hash rápido, solo para que las pruebas no tarden: estas contraseñas están a la vista.
HASHES = {nombre: generate_password_hash(clave, "pbkdf2:sha256:1000") for nombre, clave in CLAVES.items()}

MINUTO = 60
HORA = 60 * MINUTO


class Reloj:
    """Da siempre la misma hora hasta que alguien lo adelanta."""
    def __init__(self):
        self.segundos = 1_800_000_000

    def __call__(self):
        return self.segundos

    def adelantar(self, segundos):
        self.segundos += segundos


class Navegador:
    """Manda pedidos y guarda sus cookies en un diccionario. No abre ningún puerto."""
    def __init__(self, app, cookies=()):
        self.cliente = app.test_client(use_cookies=False)
        self.app = app
        self.cookies = dict(cookies)
        self.recibidas = []  # cada Set-Cookie que llegó, entero

    def pedir(self, metodo, ruta, **datos):
        # Sec-Fetch-Site es lo que agrega un navegador cuando el pedido sale de la propia página.
        cabeceras = {"Sec-Fetch-Site": "same-origin"}
        if self.cookies:
            cabeceras["Cookie"] = "; ".join(f"{n}={v}" for n, v in self.cookies.items())
        respuesta = self.cliente.open(ruta, method=metodo, data=datos, headers=cabeceras)
        for renglon in respuesta.headers.getlist("Set-Cookie"):
            self.recibidas.append(renglon)
            nombre, _, valor = renglon.split(";")[0].partition("=")
            if "max-age=0" in renglon.lower():
                self.cookies.pop(nombre, None)
            else:
                self.cookies[nombre] = valor
        return respuesta

    def copiar(self):
        """Otro navegador, con las mismas cookies que tiene este ahora."""
        return Navegador(self.app, self.cookies)

    def ingresar(self, nombre, clave=None):
        return self.pedir("POST", "/ingresar", nombre=nombre, clave=clave or CLAVES[nombre])

    def salir(self):
        return self.pedir("POST", "/salir")

    def cambiar_clave(self, nombre):
        return self.pedir("POST", "/clave", actual=CLAVES[nombre], nueva=CLAVE_NUEVA)

    def adentro(self):
        """¿La aplicación le muestra las reparaciones, o lo manda a ingresar?"""
        return self.pedir("GET", "/").status_code == 200


class Taller:
    def __init__(self, **config):
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = str(Path(self.carpeta.name) / "prueba.db")
        crear(self.ruta, HASHES)
        self.reloj = Reloj()
        self.app = create_app({"BASE": self.ruta, "AHORA": self.reloj, **config})

    def navegador(self, cuenta=None):
        """Un navegador nuevo. Con el nombre de una cuenta, ya entró con ella."""
        nuevo = Navegador(self.app)
        if cuenta:
            nuevo.ingresar(cuenta)
        return nuevo

    def sesiones(self):
        # Otra conexión: muestra lo guardado, no lo que la aplicación dice que guardó.
        con = conectar(self.ruta)
        filas = [dict(fila) for fila in con.execute("SELECT * FROM sesiones ORDER BY creada")]
        con.close()
        return filas

    def cerrar(self):
        self.carpeta.cleanup()
