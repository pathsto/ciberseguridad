"""Mantenimiento: arma capturas/ y contadores/. Todo es inventado; no captura ni manda nada.

  python3 capturas.py CARPETA

Trae las respuestas de la parte 4: no lo abras antes de terminarla.
"""
import random
import struct
import sys
from pathlib import Path

INICIO = 1795010700  # 2026-11-18 14:05:00 UTC
DESPACHO, AGENTE, BALANZA = "10.7.1.11", "10.7.1.30", "10.7.1.20"
ROMANEO = "10.7.50.10"
R1_TUNEL, R1_AFUERA, CENTRAL = "10.7.9.2", "203.0.113.9", "198.51.100.40"
INTERNET = "192.0.2.80"
ADELANTO = 137.4  # lo que adelanta el reloj de despacho, en segundos
PERDIDOS = {1252, 912, 92}  # los paquetes de la conexión con romaneo que perdió «antes», por su tamaño
SYN, FIN, RST, ACK = 2, 1, 4, 16


def suma(datos):
    """La suma de control de IP, TCP y UDP."""
    datos += b"\0" * (len(datos) % 2)
    total = sum(struct.unpack(f"!{len(datos) // 2}H", datos))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def ip(texto):
    return bytes(map(int, texto.split(".")))


def paquete(origen, destino, protocolo, nivel4, ttl, numero):
    """IPv4 con la suma de control del nivel 4 puesta en su lugar."""
    seudo = ip(origen) + ip(destino) + struct.pack("!BBH", 0, protocolo, len(nivel4))
    lugar = 16 if protocolo == 6 else 6
    nivel4 = nivel4[:lugar] + struct.pack("!H", suma(seudo + nivel4) or 0xFFFF) + nivel4[lugar + 2:]
    cabecera = struct.pack("!BBHHHBBH", 0x45, 0, 20 + len(nivel4), numero, 0x4000, ttl, protocolo, 0) + ip(origen) + ip(destino)
    return cabecera[:10] + struct.pack("!H", suma(cabecera)) + cabecera[12:] + nivel4


def udp(puerto_origen, puerto_destino, datos):
    return struct.pack("!HHHH", puerto_origen, puerto_destino, 8 + len(datos), 0) + datos


class Tcp:
    """Una conexión: lleva los números de secuencia para que las capturas sean coherentes."""

    def __init__(self, cliente, puerto, servidor, puerto_servidor):
        self.puntas = {True: (cliente, puerto), False: (servidor, puerto_servidor)}
        self.seq = {True: 710_000 + puerto, False: 92_000 + puerto}
        self.reloj = 4_000

    def segmento(self, ida, flags, datos=0):
        self.reloj += 7
        if flags & RST:
            opciones = b""
        else:
            tiempos = struct.pack("!BBII", 8, 10, self.reloj, 0 if flags == SYN else self.reloj - 3)
            opciones = b"\x02\x04\x05\x64\x04\x02" + tiempos + b"\x01\x03\x03\x07" if flags & SYN else b"\x01\x01" + tiempos
        largo = 20 + len(opciones)
        nivel4 = struct.pack("!HHIIBBHHH", self.puntas[ida][1], self.puntas[not ida][1], 0 if flags & RST else self.seq[ida],
                             self.seq[not ida] if flags & ACK else 0, largo // 4 << 4, flags | (8 if datos else 0),
                             0 if flags & RST else 502, 0, 0) + opciones + b"x" * datos
        self.seq[ida] += datos + (1 if flags & (SYN | FIN) else 0)
        return ida, nivel4


def trafico():
    """Lo que pasó, con la hora de r1: (segundos, clase, origen, destino, protocolo, nivel 4)."""
    salida = []

    def conexion(clase, cliente, puerto, servidor, puerto_servidor, pasos):
        c = Tcp(cliente, puerto, servidor, puerto_servidor)
        for cuando, ida, flags, datos in pasos:
            _, nivel4 = c.segmento(ida, flags, datos)
            a, b = (cliente, servidor) if ida else (servidor, cliente)
            salida.append((cuando, clase, a, b, 6, nivel4))

    conexion("tunel", DESPACHO, 51244, ROMANEO, 8443, (
        (4.000, True, SYN, 0), (4.019, False, SYN | ACK, 0), (4.020, True, ACK, 0), (4.024, True, ACK, 310),
        (4.043, False, ACK, 0), (4.061, False, ACK, 1200), (4.062, True, ACK, 0), (4.064, False, ACK, 860),
        (4.065, True, ACK, 0), (6.310, True, ACK, 95), (6.332, False, ACK, 40), (6.334, True, FIN | ACK, 0),
        (6.353, False, FIN | ACK, 0), (6.354, True, ACK, 0)))
    conexion("internet", AGENTE, 44310, INTERNET, 443, (
        (40.000, True, SYN, 0), (40.031, False, SYN | ACK, 0), (40.032, True, ACK, 0), (40.036, True, ACK, 517),
        (40.069, False, ACK, 1300), (40.070, True, ACK, 0), (40.110, True, ACK, 180), (40.142, False, FIN | ACK, 0),
        (40.143, True, FIN | ACK, 0), (40.174, False, ACK, 0)))
    conexion("tunel", AGENTE, 51877, ROMANEO, 5432, ((58.000, True, SYN, 0), (58.019, False, RST | ACK, 0)))
    for quien, puerto, horas in (("192.0.2.201", 40222, (20.4, 21.4, 23.4)), ("198.51.100.150", 58810, (72.7, 73.7))):
        intento = Tcp(quien, puerto, R1_AFUERA, 22)
        _, nivel4 = intento.segmento(True, SYN)  # el mismo SYN, repetido: r1 no contesta
        salida += [(cuando, "afuera", quien, R1_AFUERA, 6, nivel4) for cuando in horas]
    for cuando, kilos in ((1.200, "18.4"), (31.200, "22.1"), (61.200, "19.7")):
        texto = f"pesada bolsa kg={kilos}".encode()
        salida.append((cuando, "oficina", BALANZA, DESPACHO, 17, udp(6100, 6100, texto)))
    return sorted(salida, key=lambda paso: paso[0])


def ethernet(cual):
    return bytes.fromhex(f"0200000007{cual:02x}")


def vistas():
    """Lugar -> lista de (micros, bytes de la captura), según por dónde pasa cada paquete."""
    ve = {"equipo": [], "antes": [], "despues": [], "tunel": []}
    azar = random.Random(7)
    contador = 0
    for n, (cuando, clase, a, b, protocolo, nivel4) in enumerate(trafico(), 1):
        base = INICIO * 1_000_000 + round(cuando * 1_000_000)
        sale = a.startswith("10.7.1.")
        de_despacho = DESPACHO in (a, b)
        eth = (ethernet(1) + ethernet(ip(a)[3]) if sale else ethernet(ip(b)[3]) + ethernet(1)) + b"\x08\x00"
        afuera = (ethernet(0xFE) + ethernet(2) if sale else ethernet(2) + ethernet(0xFE)) + b"\x08\x00"
        if clase == "oficina":  # va por el switch: no llega al router
            eth = ethernet(ip(b)[3]) + ethernet(ip(a)[3]) + b"\x08\x00"
            ve["equipo"].append((base, eth + paquete(a, b, protocolo, nivel4, 64, n)))
            continue
        if clase == "afuera":
            ve["tunel"].append((base, afuera + paquete(a, b, protocolo, nivel4, 51, n)))
            continue
        # Demoras chicas dentro de la oficina, en microsegundos: del equipo al router y de una interfaz a otra.
        atraso = {"equipo": -180, "antes": 0, "despues": 30, "tunel": 60}
        if not sale:
            atraso = {"equipo": 180, "antes": 0, "despues": -30, "tunel": -60}
        ttl = 64 if sale else 62
        crudo = paquete(a, b, protocolo, nivel4, ttl, n)
        if de_despacho:
            ve["equipo"].append((base + atraso["equipo"], eth + crudo))
        if not (de_despacho and len(crudo) in PERDIDOS):
            ve["antes"].append((base, eth + crudo))
        publica = R1_TUNEL if clase == "tunel" else R1_AFUERA
        a2, b2 = (publica, b) if sale else (a, publica)
        traducido = paquete(a2, b2, protocolo, nivel4, 63, n)
        if clase == "internet":
            ve["tunel"].append((base + atraso["tunel"], afuera + traducido))
            continue
        ve["despues"].append((base + atraso["despues"], traducido))
        # Con WireGuard, el paquete entero va cifrado adentro de otro, por UDP. Acá el cifrado es relleno al azar.
        contador += 1
        relleno = azar.randbytes((len(traducido) + 15) // 16 * 16 + 16)
        mensaje = struct.pack("<IIQ", 4, 0x5A17 if sale else 0x71C3, contador) + relleno
        a3, b3 = (R1_AFUERA, CENTRAL) if sale else (CENTRAL, R1_AFUERA)
        ve["tunel"].append((base + atraso["tunel"], afuera + paquete(a3, b3, 17, udp(51820, 51820, mensaje), 64 if sale else 53, n)))
    ve["equipo"] = [(micros + round(ADELANTO * 1_000_000), crudo) for micros, crudo in ve["equipo"]]
    return {lugar: sorted(lista, key=lambda par: par[0]) for lugar, lista in ve.items()}


def guardar(carpeta):
    (carpeta / "capturas").mkdir(parents=True, exist_ok=True)
    (carpeta / "contadores").mkdir(exist_ok=True)
    for lugar, lista in vistas().items():
        salida = struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 101 if lugar == "despues" else 1)
        for micros, crudo in lista:
            salida += struct.pack("<IIII", micros // 1_000_000, micros % 1_000_000, len(crudo), len(crudo)) + crudo
        (carpeta / "capturas" / f"{lugar}.pcap").write_bytes(salida)
        perdidos = len(PERDIDOS) if lugar == "antes" else 0
        (carpeta / "contadores" / f"{lugar}.txt").write_text(
            f"{len(lista)} packets captured\n{len(lista) + perdidos} packets received by filter\n"
            f"{perdidos} packets dropped by kernel\n", encoding="utf-8")


if __name__ == "__main__":
    guardar(Path(sys.argv[1]))
