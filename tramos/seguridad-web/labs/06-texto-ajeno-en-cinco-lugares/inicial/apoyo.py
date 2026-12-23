"""Arma un taller de prueba con una base temporal, y separa el HTML de una respuesta en elementos."""
import json
import re
import tempfile
from html.parser import HTMLParser
from pathlib import Path

from taller import create_app
from taller.base import conectar, crear
from taller.ingreso import abrir_sesion

COMUN = {"tipo": "revision", "titulo": "Reparación de prueba", "equipo": "Tableta",
         "apellido": "Rivas", "foto": None}


def cargar(ruta, comentario=None, **cambios):
    """Guarda una reparación de Ana y devuelve su número. Los textos quedan como se escribieron."""
    con = conectar(ruta)
    numero = con.execute(
        "INSERT INTO reparaciones (cliente_id, costo, tipo, titulo, equipo, apellido, foto)"
        " VALUES (1, 8000, :tipo, :titulo, :equipo, :apellido, :foto)",
        {**COMUN, **cambios}).lastrowid
    if comentario is not None:
        con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, 1, ?)",
                    (numero, comentario))
    con.commit()
    con.close()
    return numero


class Taller:
    def __init__(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = str(Path(self.carpeta.name) / "prueba.db")
        crear(self.ruta)
        self.app = create_app({"BASE": self.ruta, "COOKIE_SEGURA": False, "TESTING": True})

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

    def cargar(self, comentario=None, **cambios):
        return cargar(self.ruta, comentario, **cambios)

    def cerrar(self):
        self.carpeta.cleanup()


class Pagina(HTMLParser):
    """Los elementos de una página, en orden. Lee el HTML y no ejecuta nada: no es un navegador."""
    SIN_CIERRE = {"meta", "input", "img", "br", "link", "hr"}

    def __init__(self, html):
        super().__init__()
        self.elementos = []
        self._abiertos = []
        self.feed(html)
        self.close()

    def handle_starttag(self, etiqueta, atributos):
        elemento = {"etiqueta": etiqueta, "atributos": dict(atributos), "texto": ""}
        self.elementos.append(elemento)
        if etiqueta not in self.SIN_CIERRE:
            self._abiertos.append(elemento)

    def handle_endtag(self, etiqueta):
        for lugar in range(len(self._abiertos) - 1, -1, -1):
            if self._abiertos[lugar]["etiqueta"] == etiqueta:
                del self._abiertos[lugar:]
                break

    def handle_data(self, texto):
        for elemento in self._abiertos:
            elemento["texto"] += texto

    def buscar(self, etiqueta, **atributos):
        """Los elementos con esa etiqueta y, si se piden, con esos atributos."""
        return [e for e in self.elementos if e["etiqueta"] == etiqueta
                and all(e["atributos"].get(a) == valor for a, valor in atributos.items())]

    def datos(self):
        """Lo que la página le deja a JavaScript en REPARACION."""
        for script in self.buscar("script"):
            _, marca, resto = script["texto"].partition("const REPARACION =")
            if marca:
                # {numero: 3} vale en JavaScript y no en JSON: acá se le ponen las comillas al nombre.
                resto = re.sub(r'("(?:\\.|[^"\\])*")|([A-Za-z_]\w*)(?=\s*:)|,(?=\s*})',
                               lambda m: m[1] or (f'"{m[2]}"' if m[2] else ""), resto)
                return json.JSONDecoder().raw_decode(resto.lstrip())[0]
        return None
