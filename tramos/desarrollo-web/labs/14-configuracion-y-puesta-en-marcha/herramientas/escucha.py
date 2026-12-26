"""Dice si un puerto de tu máquina contesta por 127.0.0.1 y por la dirección que tiene en su red.
Tells whether a port on your machine answers on 127.0.0.1 and on the address it has on its network.

    python ../escucha.py 8141

Solo prueba con tu propia máquina y no muestra esa dirección. / It only tries your own machine and
doesn't show that address."""
import socket
import sys


def otra_direccion():
    """La dirección con la que esta máquina saldría a la red, o None. No manda nada: en UDP,
    connect solo elige por dónde saldría. 192.0.2.1 está reservada para ejemplos.
    The address this machine would use to reach the network, or None. It sends nothing: in UDP,
    connect only picks the way out. 192.0.2.1 is reserved for examples."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as prueba:
        try:
            prueba.connect(("192.0.2.1", 9))
            direccion = prueba.getsockname()[0]
        except OSError:
            return None
    return None if direccion.startswith(("127.", "0.")) else direccion


def contesta(direccion, puerto):
    try:
        socket.create_connection((direccion, puerto), timeout=3).close()
        return True
    except OSError:
        return False


def main(argumentos):
    if len(argumentos) != 1 or not argumentos[0].isdecimal():
        print(__doc__)
        return 2
    puerto, otra = int(argumentos[0]), otra_direccion()
    print("127.0.0.1:", "si" if contesta("127.0.0.1", puerto) else "no")
    print("la otra dirección / the other address:",
          "sin_dato" if otra is None else "si" if contesta(otra, puerto) else "no")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
