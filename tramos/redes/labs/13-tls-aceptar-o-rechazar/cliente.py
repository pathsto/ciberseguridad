#!/usr/bin/env python3
"""Un cliente HTTPS que verifica siempre: cadena, fechas y nombre.

  python3 cliente.py PUERTO NOMBRE [--confia ARCHIVO] [--tls12]

Se conecta a 127.0.0.1, sin preguntarle a ningún DNS, y pide el NOMBRE que le digas.
Confía solo en las autoridades del archivo de --confia (club.crt si no decís otro).
"""
import argparse
import os
import socket
import ssl
import sys


def main():
    opciones = argparse.ArgumentParser(description="Cliente HTTPS de práctica, solo hacia 127.0.0.1")
    opciones.add_argument("puerto", type=int)
    opciones.add_argument("nombre")
    opciones.add_argument("--confia", default="club.crt", help="archivo con las autoridades (club.crt)")
    opciones.add_argument("--tls12", action="store_true", help="usar TLS 1.2, para comparar")
    elegido = opciones.parse_args()
    carpeta = os.environ.get("TLS13")
    if not carpeta:
        sys.exit("Falta la variable TLS13: copiá la línea que mostró autoridad.sh")

    # Con cafile, este contexto no usa las autoridades del sistema.
    contexto = ssl.create_default_context(cafile=os.path.join(carpeta, elegido.confia))
    assert contexto.check_hostname and contexto.verify_mode == ssl.CERT_REQUIRED
    if elegido.tls12:
        contexto.maximum_version = ssl.TLSVersion.TLSv1_2

    try:
        cruda = socket.create_connection(("127.0.0.1", elegido.puerto), timeout=5)
    except OSError as error:
        print(f"No hubo conexión TCP: {error}")
        return 2
    print("conexión TCP: abierta")
    with cruda:
        try:
            conexion = contexto.wrap_socket(cruda, server_hostname=elegido.nombre)
        except ssl.SSLCertVerificationError as error:
            print(f"RECHAZADO: error {error.verify_code}, {error.verify_message}")
            print("pedido HTTP: no se mandó")
            return 1
        except OSError as error:
            print(f"Falló TLS, y no por el certificado: {error}")
            return 2
        with conexion:
            print(f"ACEPTADO con {conexion.version()}")
            conexion.sendall(
                f"GET /reservas HTTP/1.1\r\nHost: {elegido.nombre}\r\nConnection: close\r\n\r\n".encode()
            )
            llegado = b""
            while parte := conexion.recv(4096):
                llegado += parte
            cabeza, _, cuerpo = llegado.partition(b"\r\n\r\n")
            print(f"pedido HTTP: {cabeza.decode().splitlines()[0]}")
            print(cuerpo.decode(), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
