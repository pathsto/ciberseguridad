"""Hace un pedido a un servidor de tu propia máquina y muestra lo que llegó, sin navegador.
Makes a request to a server on your own machine and shows what arrived, without a browser.

    python ../pedir.py 8141 GET /estado
    python ../pedir.py 8141 GET /arreglos --como taller
    python ../pedir.py 8141 POST /arreglos --como taller titulo="Uno" detalle="Dos" sector="Tres"

--como entra antes con esa cuenta de práctica. / --como signs in first with that practice account."""
import http.client
import sys
from urllib.parse import urlencode

CLAVE = "solo-para-practicar"


def pedir(puerto, metodo, ruta, datos=None, cookie=None):
    conexion = http.client.HTTPConnection("127.0.0.1", puerto, timeout=10)
    try:
        cabeceras = {"Cookie": cookie} if cookie else {}
        cuerpo = None
        if metodo == "POST":
            cuerpo = urlencode(datos or {})
            cabeceras["Content-Type"] = "application/x-www-form-urlencoded"
        conexion.request(metodo, ruta, cuerpo, cabeceras)
        respuesta = conexion.getresponse()
        return respuesta, respuesta.read().decode("utf-8", "replace")
    finally:
        conexion.close()


def main(argumentos):
    cuenta = None
    if "--como" in argumentos[:-1]:
        lugar = argumentos.index("--como")
        cuenta = argumentos[lugar + 1]
        argumentos = argumentos[:lugar] + argumentos[lugar + 2:]
    if (len(argumentos) < 3 or not argumentos[0].isdecimal() or argumentos[1].upper() not in ("GET", "POST")
            or not argumentos[2].startswith("/") or not all("=" in dato for dato in argumentos[3:])):
        print(__doc__)
        return 2
    puerto, metodo, ruta = int(argumentos[0]), argumentos[1].upper(), argumentos[2]
    try:
        cookie = None
        if cuenta:
            entrada, _ = pedir(puerto, "POST", "/entrar", {"usuario": cuenta, "clave": CLAVE})
            if entrada.status != 303:
                print(f"POST /entrar -> {entrada.status} {entrada.reason}")
                return 1
            cookie = entrada.getheader("Set-Cookie").split(";")[0]
        respuesta, cuerpo = pedir(puerto, metodo, ruta, dict(dato.split("=", 1) for dato in argumentos[3:]), cookie)
    except OSError as error:
        print(f"127.0.0.1:{puerto}: {error}")
        print("¿Está abierto el servidor? / Is the server running?")
        return 1
    print(f"{metodo} {ruta} -> {respuesta.status} {respuesta.reason}")
    if respuesta.getheader("Location"):
        print(f"Location: {respuesta.getheader('Location')}")
    print()
    print(cuerpo.strip())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
