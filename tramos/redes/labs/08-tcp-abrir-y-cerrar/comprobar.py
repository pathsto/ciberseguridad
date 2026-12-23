"""Prueba el servidor de la parte 5. Solo usa 127.0.0.1 y un puerto libre."""
import socket
import struct
import subprocess
import sys
import threading
from pathlib import Path

LOCAL = "127.0.0.1"
fallas = 0


def informar(bien, texto):
    global fallas
    fallas += not bien
    print("bien " if bien else "FALLA", texto, flush=True)


def reservar_puerto():
    """Devuelve un puerto TCP libre y el socket que lo reserva mientras no se cierre.

    El servidor tiene que abrir el puerto él mismo, así que acá no se puede dejar
    ocupado. La reserva es el mismo número en UDP, que no le molesta: otro
    comprobador que corra a la vez no la consigue y prueba con el siguiente. El
    rango queda fuera del que usa el sistema para los puertos que elige solo.
    """
    for puerto in range(22000, 23000):
        reserva = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            reserva.bind((LOCAL, puerto))
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind((LOCAL, puerto))
            return puerto, reserva
        except OSError:
            reserva.close()
    sys.exit("No hay un puerto libre entre 22000 y 22999.")


def leer_hasta_el_cierre(s, espera):
    """Lee hasta que el otro lado cierre. Devuelve (lo que llegó, si cerró)."""
    s.settimeout(espera)
    recibido = b""
    try:
        while True:
            parte = s.recv(1024)
            if not parte:
                return recibido, True
            recibido += parte
    except TimeoutError:
        return recibido, False
    except ConnectionError:
        return recibido, True


def conectar(puerto):
    return socket.create_connection((LOCAL, puerto), timeout=5)


def pedir(puerto):
    """Un cliente completo: pide, avisa que no manda más y espera el cierre."""
    try:
        with conectar(puerto) as s:
            s.sendall(b"disco 312")
            s.settimeout(5)
            respuesta = s.recv(1024)
            try:
                s.shutdown(socket.SHUT_WR)
            except OSError:
                pass  # el servidor ya había cerrado: también vale
            resto, cerro = leer_hasta_el_cierre(s, 8)
            return respuesta + resto, cerro
    except OSError as error:
        return f"({error})".encode(), False


def main():
    programa = Path(sys.argv[1]).expanduser()
    if not programa.is_file():
        sys.exit(f"No encuentro {programa}")
    puerto, reserva = reservar_puerto()
    proceso = subprocess.Popen([sys.executable, "-u", str(programa), str(puerto)], text=True,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    escrito, listo = [], threading.Event()

    def leer():
        for linea in proceso.stdout:
            escrito.append(linea.rstrip())
            listo.set()
        listo.set()

    threading.Thread(target=leer, daemon=True).start()
    try:
        if not listo.wait(10):
            sys.exit("El servidor no escribió nada en diez segundos: ¿avisa cuándo ya escucha?")
        for vez in (1, 2, 3):
            respuesta, cerro = pedir(puerto)
            informar(respuesta == b"disponible", f"pedido {vez}: contesta «disponible»")
            informar(cerro, f"pedido {vez}: cierra su lado después de que el cliente cerró")
            if respuesta != b"disponible":
                print("      llegó:", respuesta.decode(errors="replace") or "nada")
        try:
            with conectar(puerto) as callado:
                informar(leer_hasta_el_cierre(callado, 12)[1],
                         "un cliente que se conecta y no pide nada: también cierra, cuando se cansa de esperar")
            with conectar(puerto) as apurado:
                apurado.shutdown(socket.SHUT_WR)
                informar(leer_hasta_el_cierre(apurado, 8)[1],
                         "un cliente que se va sin pedir nada: también cierra")
            cortado = conectar(puerto)
            cortado.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
            cortado.close()  # con este ajuste, el kernel manda un RST
        except OSError as error:
            informar(False, f"no acepta más conexiones: {error}")
        informar(pedir(puerto) == (b"disponible", True), "después de esos tres, sigue atendiendo")
    finally:
        proceso.kill()
        proceso.wait()
        reserva.close()
    if fallas:
        if escrito:
            print("Lo último que escribió tu servidor:", escrito[-1])
        sys.exit(f"Quedan {fallas} comprobaciones por resolver.")
    print("Todo bien. Esto no comprueba tu explicación.")


main()
