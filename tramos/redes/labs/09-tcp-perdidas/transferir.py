#!/usr/bin/env python3
"""Manda segmentos de 1448 bytes por TCP y dice cuánto tardó.

    transferir.py recibir DIRECCION PUERTO             atiende de a uno; Ctrl+C para cerrar
    transferir.py enviar DIRECCION PUERTO SEGMENTOS

Es para tu laboratorio o para 127.0.0.1. No guarda lo que recibe.
"""
import socket
import struct
import sys
import time

DATOS = 1448  # 1500 menos 20 de IPv4, 20 de TCP y 12 de la opción de tiempos que usa Linux


def recibir(direccion, puerto):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((direccion, puerto))
        s.listen()
        s.settimeout(1800)
        print("espero en el puerto", s.getsockname()[1], flush=True)
        while True:
            conexion, _ = s.accept()
            with conexion:
                conexion.settimeout(120)
                total = 0
                try:
                    while datos := conexion.recv(65536):
                        total += len(datos)
                    conexion.sendall(f"{total}\n".encode())
                    print("recibí", total, "bytes", flush=True)
                except OSError as error:
                    print("se cortó:", error, flush=True)


def detalle(s):
    """Lo que Linux sabe de la conexión: struct tcp_info, en linux/tcp.h."""
    crudo = s.getsockopt(socket.IPPROTO_TCP, socket.TCP_INFO, 104)
    campos = struct.unpack("=8x24I", crudo)
    return (f"RTO {campos[0] / 1000:.0f} ms; SRTT {campos[15] / 1000:.2f} ms; "
            f"ventana de congestión {campos[18]}; segmentos repetidos {campos[23]}")


def enviar(direccion, puerto, segmentos):
    datos = b"x" * (DATOS * segmentos)
    antes = time.monotonic()
    with socket.create_connection((direccion, puerto), timeout=120) as s:
        s.sendall(datos)
        s.shutdown(socket.SHUT_WR)  # «no mando más»: el otro lado recibe el fin
        contestado = b""
        while parte := s.recv(64):
            contestado += parte
        ms = (time.monotonic() - antes) * 1000
        if contestado.strip() != str(len(datos)).encode():
            raise OSError(f"mandé {len(datos)} bytes y me contestaron {contestado!r}")
        print(f"{segmentos} segmentos, {len(datos)} bytes: {ms:.0f} ms", flush=True)
        if sys.platform == "linux":
            print(detalle(s))


def main(partes):
    try:
        orden, direccion, puerto, *resto = partes
        puerto = int(puerto)
        if orden == "recibir" and not resto and 0 <= puerto <= 65535:
            return recibir(direccion, puerto)
        if orden == "enviar" and len(resto) == 1 and 1 <= int(resto[0]) <= 20_000:
            return enviar(direccion, puerto, int(resto[0]))
    except ValueError:
        pass
    sys.exit(__doc__.strip())


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except KeyboardInterrupt:
        print("cierro")
    except OSError as error:
        sys.exit(f"transferir.py: {error}")
