#!/usr/bin/env python3
"""Pasa los bytes entre un cliente y un servidor, los dos tuyos, y anota lo que se ve sin claves.

  python3 mirar.py [PUERTO_DEL_SERVIDOR]

Espera una sola conexión en 127.0.0.1:8129, la pasa al servidor (8130 si no decís otro),
muestra lo que vio y termina. No cambia ni descifra nada.
"""
import argparse
import re
import socket
import sys
import threading

DIRECCION = "127.0.0.1"
REGISTROS = {20: "ChangeCipherSpec", 21: "aviso", 22: "handshake", 23: "datos cifrados"}
MENSAJES = {
    1: "ClientHello", 2: "ServerHello", 4: "NewSessionTicket", 11: "Certificate",
    12: "ServerKeyExchange", 14: "ServerHelloDone", 16: "ClientKeyExchange",
}
NOMBRES = re.compile(rb"[a-z0-9*-]+(?:\.[a-z0-9-]+)*\.test")


class Lado:
    """Separa en registros de TLS los bytes que van en un sentido."""

    def __init__(self, flecha, anotados):
        self.flecha, self.anotados = flecha, anotados
        self.pendiente, self.mensajes, self.todo = b"", b"", b""
        self.cambio = False

    def sumar(self, datos):
        self.todo += datos
        self.pendiente += datos
        while len(self.pendiente) >= 5:
            largo = int.from_bytes(self.pendiente[3:5], "big")
            if len(self.pendiente) < 5 + largo:
                return
            tipo, cuerpo = self.pendiente[0], self.pendiente[5 : 5 + largo]
            self.pendiente = self.pendiente[5 + largo :]
            self.anotados.append((self.flecha, largo, self.leer(tipo, cuerpo)))

    def leer(self, tipo, cuerpo):
        nombre = REGISTROS.get(tipo, f"tipo {tipo}")
        if tipo == 20:
            self.cambio = True
        if tipo != 22:
            return nombre
        if self.cambio:
            return "handshake, cifrado"
        self.mensajes += cuerpo
        leidos = []
        while len(self.mensajes) >= 4:
            largo = int.from_bytes(self.mensajes[1:4], "big")
            if len(self.mensajes) < 4 + largo:
                break
            leidos.append(MENSAJES.get(self.mensajes[0], f"mensaje {self.mensajes[0]}"))
            self.mensajes = self.mensajes[4 + largo :]
        return f"{nombre}, a la vista: {', '.join(leidos) or 'una parte de un mensaje'}"


def pasar(origen, destino, lado):
    try:
        while datos := origen.recv(65536):
            lado.sumar(datos)
            destino.sendall(datos)
    except OSError:
        pass
    try:
        destino.shutdown(socket.SHUT_WR)
    except OSError:
        pass


def main():
    opciones = argparse.ArgumentParser(description="Mira una conexión TLS propia, sin descifrarla")
    opciones.add_argument("servidor", type=int, nargs="?", default=8130, help="puerto del servidor (8130)")
    opciones.add_argument("--puerto", type=int, default=8129, help="puerto donde espera (8129)")
    elegido = opciones.parse_args()
    try:
        oido = socket.create_server((DIRECCION, elegido.puerto))
    except OSError as error:
        sys.exit(f"No pude abrir el puerto {elegido.puerto}: {error}")
    oido.settimeout(300)
    print(f"espero una conexión en {DIRECCION}:{elegido.puerto}, hasta 5 minutos", flush=True)
    try:
        cliente, _ = oido.accept()
    except TimeoutError:
        sys.exit("No llegó ninguna conexión.")
    except KeyboardInterrupt:
        sys.exit("\ncerrado")
    try:
        servidor = socket.create_connection((DIRECCION, elegido.servidor), timeout=5)
    except OSError as error:
        sys.exit(f"No pude conectarme al servidor en el puerto {elegido.servidor}: {error}")
    cliente.settimeout(10)
    servidor.settimeout(10)
    anotados = []
    ida, vuelta = Lado("cliente  -> servidor", anotados), Lado("servidor -> cliente ", anotados)
    hilos = [
        threading.Thread(target=pasar, args=(cliente, servidor, ida)),
        threading.Thread(target=pasar, args=(servidor, cliente, vuelta)),
    ]
    for hilo in hilos:
        hilo.start()
    for hilo in hilos:
        hilo.join()
    for flecha, largo, que in anotados:
        print(f"{flecha}  {largo:5} bytes  {que}")
    for lado in (ida, vuelta):
        nombres = sorted({hallado.decode() for hallado in NOMBRES.findall(lado.todo)})
        print(f"nombres que se leen, {' '.join(lado.flecha.split())}: {', '.join(nombres) or 'ninguno'}")
    if "Bote 4".encode() in ida.todo + vuelta.todo:
        print("la respuesta del servidor también se lee")
    else:
        print("la respuesta del servidor no se lee")


if __name__ == "__main__":
    main()
