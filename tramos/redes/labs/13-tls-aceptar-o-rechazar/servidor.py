#!/usr/bin/env python3
"""Cinco servidores HTTPS de práctica, cada uno con un certificado distinto.

  puerto base      bueno.crt
  puerto base + 1  nombre.crt
  puerto base + 2  vencido.crt
  puerto base + 3  ajeno.crt
  puerto base + 4  doble.crt

Escuchan solo en 127.0.0.1. Cada uno lee su certificado y su clave una sola vez, al abrir.
"""
import argparse
import os
import signal
import socket
import ssl
import sys
import threading

DIRECCION = "127.0.0.1"
CERTIFICADOS = ["bueno", "nombre", "vencido", "ajeno", "doble"]
CUERPO = "Bote 4: libre a las 10\n".encode()
candado = threading.Lock()


def anotar(quien, texto):
    with candado:
        print(f"[{quien}] {texto}", flush=True)


def atender(cruda, quien, contexto):
    try:
        cruda.settimeout(5)
        with contexto.wrap_socket(cruda, server_side=True) as conexion:
            # En TLS 1.3 el servidor termina su parte antes de saber si el cliente
            # aceptó: si hubo un rechazo, se entera al leer.
            pedido = b""
            while b"\r\n\r\n" not in pedido and len(pedido) < 8192:
                parte = conexion.recv(4096)
                if not parte:
                    anotar(quien, "el cliente cerró sin mandar un pedido")
                    return
                pedido += parte
            linea = pedido.split(b"\r\n", 1)[0].decode("ascii", "replace")
            conexion.sendall(
                b"HTTP/1.1 200 OK\r\nContent-Type: text/plain; charset=utf-8\r\n"
                + f"Content-Length: {len(CUERPO)}\r\nConnection: close\r\n\r\n".encode()
                + CUERPO
            )
            anotar(quien, f"llegó el pedido «{linea}» -> 200")
    except ssl.SSLError as error:
        anotar(quien, f"no llegó ningún pedido; el cliente avisó: {error.reason}")
    except OSError as error:
        anotar(quien, f"se cortó: {error}")
    finally:
        cruda.close()


def escuchar(puerto, quien, contexto):
    oido = socket.create_server((DIRECCION, puerto))

    def recibir():
        while True:
            cruda, _ = oido.accept()
            threading.Thread(target=atender, args=(cruda, quien, contexto), daemon=True).start()

    return oido, recibir


def main():
    opciones = argparse.ArgumentParser(description="Servidores HTTPS de práctica, solo en 127.0.0.1")
    opciones.add_argument("--puerto", type=int, default=8130, help="puerto base (8130)")
    opciones.add_argument("--minutos", type=float, default=240, help="se cierra solo después (240)")
    elegido = opciones.parse_args()
    base = elegido.puerto
    if not 1024 <= base <= 65530:
        opciones.error("elegí un puerto base entre 1024 y 65530")
    carpeta = os.environ.get("TLS13")
    if not carpeta:
        sys.exit("Falta la variable TLS13: copiá la línea que mostró autoridad.sh")

    fin = threading.Event()
    for senal in (signal.SIGINT, signal.SIGTERM):
        signal.signal(senal, lambda *_: fin.set())
    abiertos = []
    for lugar, quien in enumerate(CERTIFICADOS):
        contexto = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
        try:
            contexto.load_cert_chain(f"{carpeta}/{quien}.crt", f"{carpeta}/{quien}.key")
            abiertos.append(escuchar(base + lugar, quien, contexto))
        except OSError as error:
            sys.exit(f"No pude abrir {quien} en el puerto {base + lugar}: {error}")
    for lugar, (_, recibir) in enumerate(abiertos):
        threading.Thread(target=recibir, daemon=True).start()
        anotar(CERTIFICADOS[lugar], f"escucha en {DIRECCION}:{base + lugar}")
    anotar("listo", "Ctrl-C para cerrar.")
    fin.wait(elegido.minutos * 60)
    anotar("listo", "servidores cerrados")


if __name__ == "__main__":
    main()
