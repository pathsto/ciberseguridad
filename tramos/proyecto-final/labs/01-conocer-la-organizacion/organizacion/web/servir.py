"""La web de préstamos. Se corre con: python3 web/servir.py. Se corta con Ctrl y C."""
import sqlite3
import sys
import threading
from http.cookies import CookieError, SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
import comun  # noqa: E402
import paginas  # noqa: E402
import rutas  # noqa: E402
import sesiones  # noqa: E402

FUENTES = ("ingresos", "web", "base", "red")
TOPE = 100_000


class Percha(BaseHTTPRequestHandler):
    timeout = 10

    def do_GET(self):
        self.atender("GET")

    def do_POST(self):
        self.atender("POST")

    def atender(self, metodo):
        self.traza = comun.traza_nueva()
        self.usuario = "-"
        self.ruta = urlsplit(self.path).path
        puerto = self.server.server_address[1]
        comun.anotar_red(self.client_address[0], f"127.0.0.1:{puerto}", "aceptada", self.traza)
        base = comun.abrir_base()
        try:
            self.repartir(metodo, base)
        except rutas.Respuesta as corte:
            self.contestar(corte.codigo, "No se pudo", f"<p>{paginas.e(corte.texto)}</p>")
        except (sqlite3.Error, ValueError, OverflowError) as error:
            print(f"{self.ruta}: {error}", file=sys.stderr)
            self.contestar(500, "Error", "<p>Algo falló en el servidor</p>")
        finally:
            base.close()

    def repartir(self, metodo, base):
        datos = dict(parse_qsl(urlsplit(self.path).query))
        if metodo == "POST":
            largo = int(self.headers.get("Content-Length") or 0)
            if not 0 <= largo <= TOPE:
                raise rutas.Respuesta(413, "Es demasiado largo")
            datos = dict(parse_qsl(self.rfile.read(largo).decode("utf-8")))
        if self.ruta == "/ingresar":
            return self.ingresar(metodo, base, datos)
        persona = sesiones.quien_es(base, self.cookie())
        if persona is None:
            return self.ir_a("/ingresar")
        self.usuario = persona["usuario"]
        if self.ruta == "/":
            return self.ir_a("/prendas")
        if metodo == "GET":
            funcion, partes = rutas.buscar(rutas.VER, self.ruta)
            titulo, cuerpo = funcion(base, persona, datos, *partes)
            return self.contestar(200, titulo, cuerpo, persona)
        if self.ruta == "/salir":
            comun.anotar_ingreso("salida", self.usuario, "bien", self.client_address[0], self.traza)
            return self.ir_a("/ingresar", "sesion=; Path=/; Max-Age=0")
        funcion, partes = rutas.buscar(rutas.CAMBIAR, self.ruta)
        return self.ir_a(funcion(base, persona, datos, self.traza, *partes))

    def ingresar(self, metodo, base, datos):
        if metodo == "GET":
            return self.contestar(200, "Entrar", paginas.ingreso())
        usuario = datos.get("usuario", "")
        bien = sesiones.clave_correcta(base, usuario, datos.get("clave", ""))
        # Quien intenta entrar escribe el usuario: se anota sin espacios ni saltos de línea.
        escrito = "".join(c if c.isalnum() else "?" for c in usuario[:40]) or "-"
        comun.anotar_ingreso("ingreso", escrito, "bien" if bien else "mal",
                             self.client_address[0], self.traza)
        if not bien:
            return self.contestar(401, "Entrar", "<p>Usuario o clave incorrectos</p>"
                                  + paginas.ingreso())
        self.usuario = usuario
        return self.ir_a("/prendas", f"sesion={sesiones.cookie_para(usuario)}; Path=/")

    def cookie(self):
        try:
            sesion = SimpleCookie(self.headers.get("Cookie", "")).get("sesion")
        except CookieError:
            return None
        return sesion.value if sesion else None

    def ir_a(self, destino, cookie=None):
        self.mandar(303, b"", [("Location", destino)] + ([("Set-Cookie", cookie)] if cookie else []))

    def contestar(self, codigo, titulo, cuerpo, persona=None):
        self.mandar(codigo, paginas.marco(titulo, cuerpo, persona).encode("utf-8"),
                    [("Content-Type", "text/html; charset=utf-8")])

    def mandar(self, codigo, cuerpo, cabeceras):
        comun.anotar_web(self.usuario, self.command, self.ruta, codigo, self.client_address[0],
                         self.traza)
        self.send_response(codigo)
        for nombre, valor in cabeceras:
            self.send_header(nombre, valor)
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def log_message(self, formato, *args):
        """Ya se anota en registros/web.jsonl."""


def cada_hora(cortar):
    while not cortar.wait(3600):
        comun.senal(*FUENTES)


def main():
    direccion = urlsplit(comun.conexion()["web"])
    if direccion.hostname != "127.0.0.1":
        sys.exit("La web de este caso escucha solo en 127.0.0.1. Revisá conexion.json.")
    try:
        servidor = ThreadingHTTPServer(("127.0.0.1", direccion.port), Percha)
    except OSError as error:
        sys.exit(f"No pude usar el puerto {direccion.port}: {error}")
    # Una conexión queda abierta mientras la web corre, para no reabrir la base en cada pedido.
    base = comun.abrir_base()
    base.execute("SELECT COUNT(*) FROM personas").fetchone()
    comun.senal(*FUENTES)
    cortar = threading.Event()
    threading.Thread(target=cada_hora, args=(cortar,), daemon=True).start()
    print(f"La Percha Andariega: http://127.0.0.1:{direccion.port}. Se corta con Ctrl y C.",
          flush=True)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nCerrada.")
    finally:
        cortar.set()
        servidor.server_close()
        base.close()


if __name__ == "__main__":
    main()
