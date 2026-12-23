#!/usr/bin/env python3
"""Servidor HTTP/1.1 de práctica. Escucha solo en 127.0.0.1.

  puerto base      la ferretería: el servidor que tiene los datos
  puerto base + 1  el mostrador: un intermediario que le pregunta a otro servidor
  puerto base + 2  mudo: no contesta a quien se quiere conectar (en Linux)
  puerto base + 3  nadie: queda libre a propósito

No es un servidor para usar de verdad: acepta solo GET sin cuerpo y no manda la
cabecera Date, para que las salidas se puedan comparar.
"""
import argparse
import signal
import socket
import threading
import time

DIRECCION = "127.0.0.1"
ESPERA = 5  # segundos que espera el próximo pedido antes de cerrar
MAXIMO = 8192  # bytes de cabeza que acepta
FIN_DE_CABEZA = b"\r\n\r\n"
MOTIVOS = {
    200: "OK",
    400: "Bad Request",
    404: "Not Found",
    408: "Request Timeout",
    500: "Internal Server Error",
    501: "Not Implemented",
    502: "Bad Gateway",
}
candado = threading.Lock()


def anotar(quien, texto):
    with candado:
        print(f"[{quien}] {texto}", flush=True)


def respuesta(quien, codigo, texto, cerrar=False):
    cuerpo = texto.encode()
    lineas = [
        f"HTTP/1.1 {codigo} {MOTIVOS[codigo]}",
        f"Server: {quien}",
        "Content-Type: text/plain; charset=utf-8",
        f"Content-Length: {len(cuerpo)}",  # bytes, no letras
    ]
    if cerrar:
        lineas.append("Connection: close")
    return "\r\n".join(lineas).encode() + FIN_DE_CABEZA + cuerpo


def leer_cabeza(cabeza):
    """Devuelve la ruta, si hay que cerrar después y el código del error, si hay."""
    linea, *resto = cabeza.decode("ascii", "replace").split("\r\n")
    partes = linea.split(" ")
    if len(partes) != 3 or partes[2] != "HTTP/1.1" or not partes[1].startswith("/"):
        return linea, True, 400
    cabeceras = {}
    for renglon in resto:
        nombre, separador, valor = renglon.partition(":")
        if not separador or not nombre or nombre != nombre.strip():
            return linea, True, 400
        cabeceras.setdefault(nombre.lower(), []).append(valor.strip())
    if len(cabeceras.get("host", [])) != 1:
        return linea, True, 400
    # Un pedido con cuerpo, o con dos maneras de decir su largo, se rechaza y se
    # cierra: seguir leyendo sería adivinar dónde empieza el próximo.
    if "content-length" in cabeceras or "transfer-encoding" in cabeceras:
        return linea, True, 400
    if partes[0] != "GET":
        return linea, True, 501
    cerrar = "close" in ",".join(cabeceras.get("connection", [])).lower()
    return partes[1], cerrar, None


def ferreteria(ruta, conexion, cerrar):
    """Contesta un pedido. Devuelve el código y si hay que cerrar."""
    quien = "ferreteria"
    if ruta == "/precio":
        conexion.sendall(respuesta(quien, 200, "Caño: 4200 pesos", cerrar))
    elif ruta == "/horario":
        conexion.sendall(respuesta(quien, 200, "Abre a las 9", cerrar))
    elif ruta == "/lista":
        cabeza = (
            "HTTP/1.1 200 OK\r\nServer: ferreteria\r\n"
            "Content-Type: text/plain; charset=utf-8\r\n"
            "Transfer-Encoding: chunked\r\n"
        )
        if cerrar:
            cabeza += "Connection: close\r\n"
        conexion.sendall(cabeza.encode() + b"\r\n")
        for renglon in ("Caño: 4200\n", "Codo: 950\n", "Llave de paso: 7800\n"):
            datos = renglon.encode()
            conexion.sendall(f"{len(datos):x}\r\n".encode() + datos + b"\r\n")
            time.sleep(0.2)
        conexion.sendall(b"0\r\n\r\n")
    elif ruta == "/cortada":
        entera = respuesta(quien, 200, "Oferta del día: ca")
        conexion.sendall(entera.replace(b"Content-Length: 19", b"Content-Length: 40"))
        return 200, True
    elif ruta == "/lenta":
        time.sleep(15)
        return None, True
    elif ruta == "/falla":
        conexion.sendall(respuesta(quien, 500, "No se pudo leer la lista", cerrar))
        return 500, cerrar
    else:
        conexion.sendall(respuesta(quien, 404, "No hay nada con ese nombre", cerrar))
        return 404, cerrar
    return 200, cerrar


def hacer_mostrador(base):
    destinos = {"/precio": base, "/falla": base, "/deposito": base + 3}

    def mostrador(ruta, conexion, cerrar):
        quien = "mostrador"
        if ruta not in destinos:
            conexion.sendall(respuesta(quien, 404, "El mostrador no conoce esa ruta", cerrar))
            return 404, cerrar
        try:
            with socket.create_connection((DIRECCION, destinos[ruta]), timeout=2) as otra:
                otra.sendall(
                    f"GET {ruta} HTTP/1.1\r\nHost: ferreteria.test\r\n"
                    "Via: 1.1 mostrador\r\nConnection: close\r\n\r\n".encode()
                )
                recibido = b""
                while trozo := otra.recv(4096):
                    recibido += trozo
        except OSError as error:
            anotar(quien, f"no pudo hablar con el puerto {destinos[ruta]}: {error.strerror or error}")
            conexion.sendall(respuesta(quien, 502, "El mostrador no pudo hablar con el otro servidor", cerrar))
            return 502, cerrar
        # Connection vale solo para la conexión con el otro servidor: no se reenvía.
        recibido = recibido.replace(b"\r\nConnection: close", b"\r\nVia: 1.1 mostrador", 1)
        if cerrar:
            recibido = recibido.replace(b"\r\nVia:", b"\r\nConnection: close\r\nVia:", 1)
        conexion.sendall(recibido)
        return int(recibido.split(b" ", 2)[1]), cerrar

    return mostrador


def despedir(conexion):
    """Cierra sin perder lo último que se mandó."""
    try:
        conexion.shutdown(socket.SHUT_WR)
        conexion.settimeout(1)
        while conexion.recv(4096):
            pass
    except OSError:
        pass


def atender(conexion, numero, quien, contestar):
    yo = f"conexión {numero}"
    pendiente = b""
    pedido = 0
    with conexion:
        conexion.settimeout(ESPERA)
        try:
            while True:
                while FIN_DE_CABEZA not in pendiente:
                    trozo = conexion.recv(4096)
                    if not trozo:
                        anotar(quien, f"{yo}: la cerró el cliente")
                        return
                    pendiente += trozo
                    if len(pendiente) > MAXIMO:
                        conexion.sendall(respuesta(quien, 400, "Pedido demasiado largo", True))
                        anotar(quien, f"{yo}: pedido demasiado largo -> 400, cierra")
                        return despedir(conexion)
                # Lo que sobra después de la línea en blanco es del pedido siguiente.
                cabeza, pendiente = pendiente.split(FIN_DE_CABEZA, 1)
                pedido += 1
                ruta, cerrar, error = leer_cabeza(cabeza)
                if error:
                    conexion.sendall(respuesta(quien, error, "No entiendo ese pedido", True))
                    anotar(quien, f"{yo}, pedido {pedido}: {ruta} -> {error}, cierra")
                    return despedir(conexion)
                codigo, cerrar = contestar(ruta, conexion, cerrar)
                anotar(quien, f"{yo}, pedido {pedido}: GET {ruta} -> {codigo or 'sin respuesta'}")
                if cerrar:
                    anotar(quien, f"{yo}: la cierra el servidor")
                    return despedir(conexion)
        except TimeoutError:
            if pendiente:
                conexion.sendall(respuesta(quien, 408, "El pedido no terminó", True))
                anotar(quien, f"{yo}: esperó {ESPERA} s el final de un pedido -> 408, cierra")
            else:
                anotar(quien, f"{yo}: {ESPERA} s sin pedidos nuevos, cierra")
            despedir(conexion)
        except OSError as error:
            anotar(quien, f"{yo}: se cortó ({error.strerror or error})")


def escuchar(puerto, quien, contestar):
    oido = socket.create_server((DIRECCION, puerto))

    def recibir():
        numero = 0
        while True:
            conexion, _ = oido.accept()
            numero += 1
            anotar(quien, f"conexión {numero}: abierta")
            threading.Thread(
                target=atender, args=(conexion, numero, quien, contestar), daemon=True
            ).start()

    threading.Thread(target=recibir, daemon=True).start()
    return oido


def enmudecer(puerto):
    """Un puerto que no contesta: su cola tiene lugar para una sola conexión y
    este mismo programa la ocupa. Linux descarta en silencio los intentos que
    llegan con la cola llena."""
    oido = socket.socket()
    oido.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    oido.bind((DIRECCION, puerto))
    oido.listen(0)
    ocupantes = []
    for _ in range(3):
        ocupante = socket.socket()
        ocupante.setblocking(False)
        ocupante.connect_ex((DIRECCION, puerto))
        ocupantes.append(ocupante)
    return oido, ocupantes


def main():
    opciones = argparse.ArgumentParser(description="Servidor de práctica, solo en 127.0.0.1")
    opciones.add_argument("--puerto", type=int, default=8012, help="puerto base (8012)")
    opciones.add_argument("--minutos", type=float, default=90, help="se cierra solo después (90)")
    elegido = opciones.parse_args()
    base = elegido.puerto
    if not 1024 <= base <= 65532:
        opciones.error("elegí un puerto base entre 1024 y 65532")

    fin = threading.Event()
    for senal in (signal.SIGINT, signal.SIGTERM):
        signal.signal(senal, lambda *_: fin.set())
    try:
        with socket.create_server((DIRECCION, base + 3)):
            pass  # estaba libre, y libre queda
        abiertos = [
            escuchar(base, "ferreteria", ferreteria),
            escuchar(base + 1, "mostrador", hacer_mostrador(base)),
            enmudecer(base + 2),
        ]
    except OSError as error:
        raise SystemExit(f"No puedo usar los puertos {base} a {base + 3}: {error.strerror}. Probá con --puerto.")
    anotar("listo", f"ferretería {base}, mostrador {base + 1}, mudo {base + 2}, nadie {base + 3}. Ctrl-C para cerrar.")
    fin.wait(elegido.minutos * 60)
    anotar("listo", "servidor cerrado")
    del abiertos


if __name__ == "__main__":
    main()
