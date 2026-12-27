"""La aplicación de un club de meteoritos. Tiene fallas a propósito: usala solo en tu computadora."""
import ipaddress
import mimetypes
import sqlite3
from pathlib import Path
from urllib.parse import urlsplit

PAGINA = """<h1>Piedra {piedra}</h1>
<script>
fetch("https://laboratorio.example/resultado?piedra={piedra}&clave={clave}")
  .then((respuesta) => respuesta.text())
  .then((texto) => {{ document.body.append(texto); }});
</script>"""


class Club:
    def __init__(self, entorno, carpeta, red, laboratorio):
        """entorno: la configuración. carpeta: donde van las fotos. red y laboratorio: lo de afuera."""
        self.clave = entorno.get("CLAVE_LABORATORIO", "mto_h7Rk2mWq9TzB4xNc6VbL8sPd3GfYjQk3")
        self.carpeta, self.red, self.laboratorio = Path(carpeta), red, laboratorio
        self.registro = []  # un renglón por elemento
        self.con = sqlite3.connect(":memory:")
        self.con.executescript("""
            CREATE TABLE piedras (id INTEGER PRIMARY KEY, trajo TEXT);
            CREATE TABLE cupos (cuenta TEXT PRIMARY KEY, quedan INTEGER);
            CREATE TABLE analisis (id INTEGER PRIMARY KEY, cuenta TEXT, piedra INTEGER);
            INSERT INTO piedras VALUES (1, 'ana'), (2, 'beto');
            INSERT INTO cupos VALUES ('ana', 2), ('beto', 0);
        """)
        self.rutas = {
            ("GET", "/piedra"): self.piedra, ("POST", "/analisis"): self.analisis, ("POST", "/foto"): self.subir,
            ("GET", "/foto"): self.ver, ("POST", "/enlace"): self.enlace,
        }

    def pedir(self, quien, metodo, camino, **datos):
        """Atiende un pedido de una cuenta que ya entró. Devuelve el código, la respuesta y las cabeceras."""
        if (metodo, camino) not in self.rutas:
            return 404, "No existe", {}
        try:
            return self.rutas[metodo, camino](quien, datos)
        except Exception as error:
            self.registro.append(f"error en {camino}: {error}")
            return 500, f"Falló {camino}: {error}", {}

    def es_suya(self, quien, piedra):
        return self.con.execute("SELECT 1 FROM piedras WHERE id = ? AND trajo = ?", (piedra, quien)).fetchone() is not None

    def piedra(self, quien, datos):
        """La página de una piedra: el script muestra lo que dijo el laboratorio."""
        if not self.es_suya(quien, datos["piedra"]):
            return 404, "No existe", {}
        return 200, PAGINA.format(piedra=int(datos["piedra"]), clave=self.clave), {"Content-Type": "text/html"}

    def analisis(self, quien, datos):
        """Pide un análisis al laboratorio y descuenta uno del cupo."""
        if not self.es_suya(quien, datos["piedra"]):
            return 404, "No existe", {}
        try:
            quedan = self.con.execute("SELECT quedan FROM cupos WHERE cuenta = ?", (quien,)).fetchone()[0]
        except Exception:
            quedan = 1  # si no se puede saber, que no pierda el turno
        if quedan < 1:
            return 403, "No te quedan análisis", {}
        self.con.execute("UPDATE cupos SET quedan = quedan - 1 WHERE cuenta = ?", (quien,))
        self.con.commit()
        self.laboratorio.analizar(self.clave, datos["piedra"])
        self.con.execute("INSERT INTO analisis (cuenta, piedra) VALUES (?, ?)", (quien, datos["piedra"]))
        self.con.commit()
        self.registro.append(f"{quien} pidió un análisis con la clave {self.clave}")
        return 200, "Análisis pedido", {}

    def subir(self, quien, datos):
        """Guarda una foto. Llega el nombre que tenía en el teléfono, y el contenido en bytes."""
        nombre = datos["nombre"]
        if not nombre.endswith((".png", ".jpg")):
            return 400, "Solo fotos", {}
        (self.carpeta / nombre).write_bytes(datos["contenido"])
        self.registro.append(f"{quien} subió {nombre}")
        return 200, nombre, {}

    def ver(self, quien, datos):
        ruta = self.carpeta / datos["nombre"]
        if not ruta.exists():
            return 404, "No existe", {}
        return 200, ruta.read_bytes(), {"Content-Type": mimetypes.guess_type(ruta.name)[0]}

    def enlace(self, quien, datos):
        """Busca una página donde se habla de la piedra y devuelve su texto."""
        direccion = datos["direccion"]
        for salto in range(5):
            servidor = urlsplit(direccion).hostname
            if ipaddress.ip_address(self.red.resolver(servidor)[0]).is_private:
                return 400, "Esa dirección no se puede usar", {}
            respuesta = self.red.traer(self.red.resolver(servidor)[0], direccion)
            if respuesta["codigo"] not in (301, 302):
                break
            direccion = respuesta["destino"]
        return 200, b"".join(respuesta["pedazos"]).decode(errors="replace"), {}
