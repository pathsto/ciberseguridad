#!/usr/bin/env python3
"""Abre conexiones de prueba, solo entre los equipos simulados de laboratorio.sh.

    conectar.py escuchar PUERTO...              acepta conexiones, por IPv4 y por IPv6, hasta que se lo corta
    conectar.py probar ORIGEN DESTINO PUERTO    intenta una; sale con 0 si abre y con 1 si no
"""
import selectors
import socket
import sys

ESPERA = 2      # segundos


def escuchar(puertos):
    lista = selectors.DefaultSelector()
    for puerto in puertos:
        s = socket.create_server(("::", int(puerto)), family=socket.AF_INET6, dualstack_ipv6=True)
        lista.register(s, selectors.EVENT_READ)
    print("Escuchando en", ", ".join(puertos), flush=True)
    while True:
        for clave, _ in lista.select():
            clave.fileobj.accept()[0].close()


def probar(origen, destino, puerto):
    try:
        socket.create_connection((destino, int(puerto)), ESPERA, (origen, 0)).close()
    except (TimeoutError, socket.timeout):      # en Python 3.9 son dos errores distintos
        print("sin respuesta")
    except ConnectionRefusedError:
        print("rechazada: llegó, y nadie escucha en ese puerto o algo la rechazó")
    except OSError as error:
        print(f"no se pudo probar: {error}")
        return 2
    else:
        print("abre")
        return 0
    return 1


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "escuchar":
        try:
            escuchar(sys.argv[2:])
        except KeyboardInterrupt:
            sys.exit(0)
    if len(sys.argv) == 5 and sys.argv[1] == "probar":
        sys.exit(probar(*sys.argv[2:]))
    print(__doc__.strip(), file=sys.stderr)
    sys.exit(2)
