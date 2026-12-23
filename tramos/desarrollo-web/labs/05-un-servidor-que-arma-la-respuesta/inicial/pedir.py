"""Hace un pedido a tu propia máquina y muestra lo que llegó, sin navegador.
Makes one request to your own machine and shows what arrived, without a browser.

    python pedir.py GET /arreglos
    python pedir.py POST /arreglos/7
    python pedir.py GET /arreglos 8052      (otro puerto / another port)
"""
import http.client
import sys
from urllib.parse import quote


def main(argumentos):
    if len(argumentos) not in (2, 3) or not argumentos[1].startswith("/"):
        print(__doc__)
        return 2
    metodo, ruta = argumentos[0].upper(), argumentos[1]
    puerto = int(argumentos[2]) if len(argumentos) == 3 else 8051
    conexion = http.client.HTTPConnection("127.0.0.1", puerto, timeout=10)
    try:
        conexion.request(metodo, quote(ruta, safe="/%?=&"))
        respuesta = conexion.getresponse()
        cuerpo = respuesta.read().decode("utf-8", "replace")
    except OSError as error:
        print(f"127.0.0.1:{puerto}: {error}")
        print("¿Está abierto el servidor? / Is the server running?")
        return 1
    finally:
        conexion.close()
    print(f"{metodo} {ruta} -> {respuesta.status} {respuesta.reason}")
    for nombre in ("Content-Type", "Allow"):
        if respuesta.getheader(nombre):
            print(f"{nombre}: {respuesta.getheader(nombre)}")
    print()
    print(cuerpo)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
