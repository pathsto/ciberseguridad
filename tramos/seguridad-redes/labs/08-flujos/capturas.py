"""Mantenimiento: arma los archivos de datos/. Todo es inventado; no captura nada.

  python3 capturas.py CARPETA

conn.log no sale de acá: lo escribió Zeek al leer captura.pcap (ver el README).
"""
import random
import struct
import sys
from pathlib import Path

from flujos import escribir

INICIO = 1793798400  # 2026-11-04 13:20:00 UTC
CLIMA, BOLETERIA, OFICINA = "10.8.1.21", "10.8.1.11", "10.8.1.12"
REGISTRO, DNS = "10.8.2.10", "10.8.2.53"


def suma(datos):
    """La suma de control de IP, TCP y UDP."""
    datos += b"\0" * (len(datos) % 2)
    total = sum(struct.unpack(f"!{len(datos) // 2}H", datos))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def ip(texto):
    return bytes(map(int, texto.split(".")))


def trama(origen, destino, protocolo, nivel4, n):
    """Ethernet + IPv4, con la suma de control del nivel 4 puesta en su lugar."""
    seudo = ip(origen) + ip(destino) + struct.pack("!BBH", 0, protocolo, len(nivel4))
    lugar = 16 if protocolo == 6 else 6
    nivel4 = nivel4[:lugar] + struct.pack("!H", suma(seudo + nivel4) or 0xFFFF) + nivel4[lugar + 2:]
    cabecera = struct.pack("!BBHHHBBH", 0x45, 0, 20 + len(nivel4), n, 0x4000, 64, protocolo, 0) + ip(origen) + ip(destino)
    cabecera = cabecera[:10] + struct.pack("!H", suma(cabecera)) + cabecera[12:]
    # Lo que ve una interfaz del router: de un lado la suya y del otro la del equipo, o al revés.
    router, equipo = bytes.fromhex("020000000001"), b"\x02\x00\x00\x00\x08"
    cual = equipo + ip(origen if origen.startswith("10.8.1.") else destino)[3:]
    fisicas = router + cual if origen.startswith("10.8.1.") else cual + router
    return fisicas + b"\x08\x00" + cabecera + nivel4


def udp(datos):
    return lambda o, po, d, pd: (17, struct.pack("!HHHH", po, pd, 8 + len(datos), 0) + datos)


class Tcp:
    """Lleva los números de secuencia de una conexión para que la captura sea coherente."""

    def __init__(self, cliente, servidor, abierta=False):
        self.seq = {cliente: 710_000, servidor: 92_000}
        self.reloj = 4_000
        self.abierta = abierta

    def segmento(self, flags, datos=0):
        def armar(o, po, d, pd):
            self.reloj += 7
            tiempos = struct.pack("!BBII", 8, 10, self.reloj, 0 if flags == 2 else self.reloj - 3)
            opciones = b"\x02\x04\x05\xb4\x04\x02" + tiempos + b"\x01\x03\x03\x07" if flags & 2 else b"\x01\x01" + tiempos
            ack = self.seq[d] if flags & 16 else 0
            largo = 20 + len(opciones)
            armado = struct.pack("!HHIIBBHHH", po, pd, self.seq[o], ack, largo // 4 << 4, flags | (8 if datos else 0),
                                 502, 0, 0) + opciones + b"x" * datos
            self.seq[o] += datos + (1 if flags & 3 else 0)
            return 6, armado
        return armar


def nombre_dns(numero, direccion=None):
    pregunta = b"\x08registro\x09mariposas\x07example\x00\x00\x01\x00\x01"
    cabecera = struct.pack("!HHHHHH", numero, 0x8180 if direccion else 0x0100, 1, 1 if direccion else 0, 0, 0)
    respuesta = b"\xc0\x0c\x00\x01\x00\x01" + struct.pack("!IH", 300, 4) + ip(direccion) if direccion else b""
    return udp(cabecera + pregunta + respuesta)


SYN, FIN, ACK = 2, 1, 16


def captura():
    carga, abierta = Tcp(BOLETERIA, REGISTRO), Tcp(OFICINA, REGISTRO)
    sube, baja = (BOLETERIA, 50112, REGISTRO, 8443), (REGISTRO, 8443, BOLETERIA, 50112)
    pide, contesta = (OFICINA, 41830, REGISTRO, 8443), (REGISTRO, 8443, OFICINA, 41830)
    pasos = [(cuando, (CLIMA, 49200, REGISTRO, 9125), udp(texto)) for cuando, texto in (
        (0.0, b"sala=1 temp=26.4 hum=78"), (20.004, b"sala=1 temp=26.4 hum=79"),
        (40.003, b"sala=1 temp=26.5 hum=79"), (60.006, b"sala=1 temp=26.5 hum=80"),
        (150.010, b"sala=1 temp=26.9 hum=83 reinicio"), (170.008, b"sala=1 temp=26.9 hum=83"),
        (190.011, b"sala=1 temp=26.8 hum=82"), (210.009, b"sala=1 temp=26.8 hum=81"))]
    pasos += [
        (2.100, (BOLETERIA, 33517, DNS, 53), nombre_dns(4101)),
        (2.104, (DNS, 53, BOLETERIA, 33517), nombre_dns(4101, REGISTRO)),
        (2.110, sube, carga.segmento(SYN)),
        (2.112, baja, carga.segmento(SYN | ACK)),
        (2.113, sube, carga.segmento(ACK)),
        (3.200, pide, abierta.segmento(ACK, 80)),
        (3.260, contesta, abierta.segmento(ACK, 900)),
        (3.262, pide, abierta.segmento(ACK)),
        (4.500, sube, carga.segmento(ACK, 400)),
        (4.503, baja, carga.segmento(ACK)),
        (9.020, sube, carga.segmento(ACK, 1448)),
        (9.021, sube, carga.segmento(ACK, 1448)),
        (9.030, baja, carga.segmento(ACK)),
        (9.400, baja, carga.segmento(ACK, 120)),
        (9.405, sube, carga.segmento(FIN | ACK)),
        (9.408, baja, carga.segmento(FIN | ACK)),
        (9.409, sube, carga.segmento(ACK)),
        (47.900, (OFICINA, 40211, DNS, 53), nombre_dns(4102)),
        (47.903, (DNS, 53, OFICINA, 40211), nombre_dns(4102, REGISTRO)),
        (48.300, pide, abierta.segmento(ACK, 95)),
        (48.371, contesta, abierta.segmento(ACK, 640)),
        (48.373, pide, abierta.segmento(ACK)),
    ]
    return pasos


def ejemplo():
    """Los siete paquetes de la primera lectura."""
    una = Tcp(OFICINA, REGISTRO)
    ida, vuelta = (OFICINA, 40950, REGISTRO, 8443), (REGISTRO, 8443, OFICINA, 40950)
    return [(-600 + cuando, sentido, una.segmento(flags, datos)) for cuando, sentido, flags, datos in (
        (1.000, ida, SYN, 0), (1.002, vuelta, SYN | ACK, 0), (1.003, ida, ACK, 0), (1.010, ida, ACK, 300),
        (1.012, vuelta, ACK, 0), (1.250, vuelta, ACK, 700), (1.251, ida, ACK, 0))]


def guardar(nombre, pasos):
    salida = struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
    for n, (cuando, sentido, armar) in enumerate(sorted(pasos, key=lambda paso: paso[0]), 1):
        protocolo, nivel4 = armar(*sentido)
        bytes_ = trama(sentido[0], sentido[2], protocolo, nivel4, n)
        micros = INICIO * 1_000_000 + round(cuando * 1000) * 1000
        salida += struct.pack("<IIII", micros // 1_000_000, micros % 1_000_000, len(bytes_), len(bytes_)) + bytes_
    Path(nombre).write_bytes(salida)


# --- Las series: renglones de flujos, no paquetes

PUERTOS = [21, 22, 23, 25, 53, 80, 110, 139, 143, 389, 443, 445, 631, 993, 1433, 3000, 3306, 3389,
           5432, 5900, 6379, 8000, 8080, 9100]


def renglones(azar, ida, desde, vuelta=False):
    """Un renglón por intento sin respuesta. Con vuelta, suma el rechazo del otro lado."""
    filas, momento = [], (INICIO + desde) * 1_000_000
    for origen, destino, puerto in ida:
        momento += azar.randrange(4_000, 56_000) * 1000
        efimero = azar.randrange(32768, 60999)
        paquetes = 1 if vuelta else azar.choice((1, 2, 3))
        dura = {1: 0, 2: 1_000_000, 3: 3_000_000}[paquetes] + (azar.randrange(1, 40) * 1000 if paquetes > 1 else 0)
        filas.append(dict(inicio=momento, fin=momento + dura, origen=origen, puerto_origen=efimero, destino=destino,
                          puerto_destino=puerto, protocolo="tcp", paquetes=paquetes, bytes=60 * paquetes))
        if vuelta:
            filas.append(dict(inicio=momento + 2000, fin=momento + 2000, origen=destino, puerto_origen=puerto,
                              destino=origen, puerto_destino=efimero, protocolo="tcp", paquetes=1, bytes=40))
    return filas


def series():
    azar = random.Random(8)
    equipos = [f"10.8.1.{n}" for n in (11, 12, 13, 14, 16, 17, 18, 22, 24, 25, 31, 33)] * 2
    azar.shuffle(equipos)
    puertos = PUERTOS[:]
    azar.shuffle(puertos)
    return {"serie-1.csv": renglones(azar, [(e, REGISTRO, 8443) for e in equipos], 1200),
            "serie-2.csv": renglones(azar, [("10.8.1.37", REGISTRO, p) for p in puertos], 1200)}


if __name__ == "__main__":
    carpeta = Path(sys.argv[1])
    guardar(carpeta / "captura.pcap", captura())
    guardar(carpeta / "ejemplo.pcap", ejemplo())
    for nombre, filas in series().items():
        with open(carpeta / nombre, "w", encoding="utf-8", newline="") as archivo:
            escribir(filas, archivo)
