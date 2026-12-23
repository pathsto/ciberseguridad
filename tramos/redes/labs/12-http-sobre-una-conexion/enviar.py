#!/usr/bin/env python3
"""Manda los bytes de un archivo por una conexión a 127.0.0.1 y muestra lo que llega.

No sabe nada de HTTP: no agrega ni corrige nada, y no sabe dónde termina una
respuesta. Lee hasta que el servidor cierra o hasta que pasan 12 segundos.
"""
import argparse
import socket
import sys
import time

sys.dont_write_bytecode = True
from comun import visible  # noqa: E402

TOPE = 12


def main():
    opciones = argparse.ArgumentParser(description="Manda un archivo tal cual por una conexión")
    opciones.add_argument("archivo", help="el pedido, escrito a mano")
    opciones.add_argument("--puerto", type=int, default=8012, help="puerto (8012)")
    opciones.add_argument("--guardar", metavar="ARCHIVO", help="deja acá los bytes recibidos")
    elegido = opciones.parse_args()
    with open(elegido.archivo, "rb") as archivo:
        pedido = archivo.read()

    print(f"--- mando {len(pedido)} bytes")
    print(visible(pedido))
    recibido = b""
    try:
        conexion = socket.create_connection(("127.0.0.1", elegido.puerto), timeout=3)
    except OSError as error:
        raise SystemExit(f"--- no hubo conexión: {error.strerror or error}")
    with conexion:
        inicio = ultimo = time.monotonic()
        conexion.sendall(pedido)
        final = "la cerró el servidor"
        while True:
            falta = inicio + TOPE - time.monotonic()
            if falta <= 0:
                final = "la cerré yo, por el tope"
                break
            conexion.settimeout(falta)
            try:
                trozo = conexion.recv(4096)
            except TimeoutError:
                continue
            except OSError as error:
                final = f"se cortó: {error.strerror or error}"
                break
            if not trozo:
                break
            recibido += trozo
            ultimo = time.monotonic()
        cierre = time.monotonic()
    print(f"--- llegaron {len(recibido)} bytes")
    print(visible(recibido))
    print(f"--- último byte: {ultimo - inicio:.1f} s; fin de la conexión: {cierre - inicio:.1f} s ({final})")
    if elegido.guardar:
        with open(elegido.guardar, "wb") as archivo:
            archivo.write(recibido)


if __name__ == "__main__":
    main()
