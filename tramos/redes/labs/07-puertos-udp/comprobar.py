"""Comprueba servidor_3.py y cliente_3.py. Solo usa 127.0.0.1 y puertos libres."""
import re
import secrets
import socket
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
    """Devuelve un puerto UDP libre y el socket que lo reserva mientras no se cierre.

    El servidor tiene que abrir el puerto él mismo, así que acá no se puede dejar
    ocupado. La reserva es el mismo número en TCP, que no le molesta: otro
    comprobador que corra a la vez no la consigue y prueba con el siguiente. El
    rango queda fuera del que usa el sistema para los puertos que elige solo.
    """
    for puerto in range(21000, 22000):
        reserva = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            reserva.bind((LOCAL, puerto))
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.bind((LOCAL, puerto))
            return puerto, reserva
        except OSError:
            reserva.close()
    sys.exit("No hay un puerto libre entre 21000 y 21999.")


class Servidor:
    """Arranca el servidor en un puerto libre y espera su primera línea."""

    def __init__(self, programa, *regla):
        self.puerto, self.reserva = reservar_puerto()
        self.proceso = subprocess.Popen(
            [sys.executable, "-u", str(programa), str(self.puerto), *regla],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        self.lineas = []
        self.listo = threading.Event()
        threading.Thread(target=self._leer, daemon=True).start()
        self.listo.wait(10)

    def _leer(self):
        for linea in self.proceso.stdout:
            self.lineas.append(linea.rstrip())
            self.listo.set()
        self.listo.set()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.proceso.kill()
        self.proceso.wait()
        self.reserva.close()


def pedir(s, puerto, mensaje, espera):
    s.settimeout(espera)
    try:
        s.sendto(mensaje.encode(), (LOCAL, puerto))
        return s.recvfrom(1024)[0].decode(errors="replace")
    except OSError:
        return None


def van(respuesta):
    numeros = re.findall(r"\d+", respuesta or "")
    return int(numeros[-1]) if numeros else None


def probar_servidor(programa):
    a, b, c = (secrets.token_hex(3) + "x" for _ in range(3))
    udp = lambda: socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    with Servidor(programa) as srv, udp() as uno, udp() as otro:
        primera = pedir(uno, srv.puerto, f"{a} 2 pizzas", 5)
        informar(van(primera) == 1, "servidor: un pedido nuevo se anota y la respuesta termina en 1")
        informar(van(pedir(uno, srv.puerto, f"{a} 2 pizzas", 5)) == 1,
                 "servidor: el mismo identificador se contesta y no se anota de nuevo")
        informar(van(pedir(otro, srv.puerto, f"{a} 2 pizzas", 5)) == 1,
                 "servidor: también si el reintento llega desde otro puerto")
        informar(van(pedir(uno, srv.puerto, f"{b} 2 pizzas", 5)) == 2,
                 "servidor: el mismo texto con otro identificador es otro pedido")
        # Vale repetir la primera respuesta o contestar el total del momento.
        informar(van(pedir(otro, srv.puerto, f"{a} 2 pizzas", 5)) in (1, 2)
                 and van(pedir(uno, srv.puerto, f"{c} 1 tarta", 5)) == 3,
                 "servidor: recuerda un identificador anterior al último")
        if primera is None and srv.lineas:
            print("      el servidor escribió:", srv.lineas[-1])
    for regla in ("pierde-pedido", "pierde-respuesta"):
        with Servidor(programa, regla) as srv, udp() as s:
            informar(pedir(s, srv.puerto, f"{a} 1 empanada", 1) is None,
                     f"servidor, {regla}: el primer envío queda sin respuesta")
            informar(van(pedir(s, srv.puerto, f"{a} 1 empanada", 5)) == 1,
                     f"servidor, {regla}: el reintento se contesta y hay un solo pedido anotado")
            informar(van(pedir(s, srv.puerto, f"{c} 1 empanada", 5)) == 2,
                     f"servidor, {regla}: el pedido siguiente es el segundo")


def probar_cliente(programa, ignorar, nombre):
    """Hace de servidor: ignora los primeros envíos y contesta el siguiente."""
    mensaje = f"{secrets.token_hex(3)}x 3 tartas"
    clave = secrets.token_hex(4)
    recibidos = []
    fin = threading.Event()
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.bind((LOCAL, 0))
        s.settimeout(0.2)

        def atender():
            while not fin.is_set():
                try:
                    datos, origen = s.recvfrom(1024)
                except TimeoutError:
                    continue
                recibidos.append(datos.decode(errors="replace"))
                if len(recibidos) > ignorar:
                    s.sendto(clave.encode(), origen)

        hilo = threading.Thread(target=atender)
        hilo.start()
        try:
            r = subprocess.run([sys.executable, str(programa), str(s.getsockname()[1]), mensaje],
                               capture_output=True, text=True, timeout=30)
        except subprocess.TimeoutExpired:
            r = None
        fin.set()
        hilo.join()
    if r is None:
        return informar(False, f"cliente, {nombre}: no terminó en 30 segundos")
    contesta = ignorar < 3
    esperados = ignorar + 1 if contesta else 3
    informar(len(recibidos) == esperados,
             f"cliente, {nombre}: hizo {len(recibidos)} envíos y se esperaban {esperados}")
    informar(bool(recibidos) and set(recibidos) == {mensaje},
             f"cliente, {nombre}: todos los envíos llevan el mismo mensaje")
    if contesta:
        informar(r.returncode == 0 and clave in r.stdout,
                 f"cliente, {nombre}: muestra la respuesta y sale con 0")
    else:
        informar(r.returncode == 1, f"cliente, {nombre}: sale con 1 (salió con {r.returncode})")


def main():
    carpeta = Path(sys.argv[1])
    servidor, cliente = carpeta / "servidor_3.py", carpeta / "cliente_3.py"
    for programa in (servidor, cliente):
        if not programa.is_file():
            sys.exit(f"No encuentro {programa}")
    probar_servidor(servidor)
    probar_cliente(cliente, 0, "contestan enseguida")
    probar_cliente(cliente, 1, "se pierde el primero")
    probar_cliente(cliente, 99, "nadie contesta")
    if fallas:
        sys.exit(f"Quedan {fallas} comprobaciones por resolver.")
    print("Todo bien. Esto no comprueba tus predicciones ni tu explicación.")


main()
