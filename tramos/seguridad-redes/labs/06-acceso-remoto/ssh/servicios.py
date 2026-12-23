#!/usr/bin/env python3
"""Para ensayo.sh, solo en 127.0.30.x: tres servicios que saludan con su nombre, y un cliente que los lee.

    servicios.py servir                 dibujos, cuentas y piezas, hasta que se lo corta
    servicios.py pedir EQUIPO PUERTO    se conecta y muestra qué le contestan
"""
import selectors
import socket
import sys

SERVICIOS = {"dibujos": ("127.0.30.11", 8443), "cuentas": ("127.0.30.12", 8443), "piezas": ("127.0.30.13", 8080)}


def leer(conexion):
    try:
        return conexion.recv(100)
    except ConnectionError:
        return b""


def servir():
    lista = selectors.DefaultSelector()
    for nombre, lugar in SERVICIOS.items():
        lista.register(socket.create_server(lugar), selectors.EVENT_READ, nombre)
    print("listo", flush=True)
    while True:
        for clave, _ in lista.select():
            if clave.data:
                conexion, _ = clave.fileobj.accept()
                conexion.sendall(f"hola, soy {clave.data}\n".encode())
                lista.register(conexion, selectors.EVENT_READ)      # queda abierta, para poder verla con ss
            elif not leer(clave.fileobj):                           # la otra punta terminó
                lista.unregister(clave.fileobj)
                clave.fileobj.close()


def pedir(equipo, puerto):
    with socket.create_connection((equipo, int(puerto)), 5) as s:
        s.settimeout(5)
        try:
            dicho = s.recv(100).decode().strip()
        except ConnectionResetError:
            dicho = ""
        print(dicho or "la conexión se cerró sin contestar nada", flush=True)
        if dicho and sys.stdin.isatty() is False:
            sys.stdin.read()        # espera a que la suelten


if __name__ == "__main__":
    if sys.argv[1:] == ["servir"]:
        servir()
    elif len(sys.argv) == 4 and sys.argv[1] == "pedir":
        pedir(*sys.argv[2:])
    else:
        sys.exit(__doc__.strip())
