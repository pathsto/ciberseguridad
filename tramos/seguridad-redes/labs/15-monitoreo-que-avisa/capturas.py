"""Arma las capturas y los registros de calesitas/. Todo es inventado.

  python3 capturas.py CARPETA
"""
import struct
import sys
from datetime import datetime, timedelta, timezone
from ipaddress import ip_address
from pathlib import Path

SYN, ACK, PSH, FIN = 0x02, 0x10, 0x08, 0x01
EQUIPOS = {"torno": "10.16.1.11", "pintura": "10.16.1.12", "mostrador": "10.16.2.21",
           "cuentas": "10.16.2.22", "asistente": "10.16.3.31",
           "catalogo": "10.16.4.10", "planos": "10.16.4.20", "cobros": "10.16.4.30"}
PRUEBA = "GET /prueba-del-sensor?ronda=7"
# id, hora, desde, hacia, puerto, pedido, ¿llegó al servidor?
EVENTOS = [
    ("E1", "13:00:02", "torno", "planos", 80, PRUEBA, True),
    ("E2", "13:00:03", "mostrador", "catalogo", 80, PRUEBA, True),
    ("E3", "13:01:10", "mostrador", "catalogo", 80, "PUT /precios/12", True),
    ("E4", "13:02:25", "pintura", "planos", 80, "DELETE /planos/7", True),
    ("E5", "13:03:40", "asistente", "catalogo", 80, "GET /clientes", True),
    ("E6", "13:04:15", "asistente", "cobros", 8080, "GET /saldos", True),
    ("E7", "13:05:05", "torno", "cobros", 8080, "GET /saldos", False),
    ("E8", "13:06:30", "pintura", "planos", 80, "GET /planos/7", True),
    ("E9", "13:07:10", "cuentas", "cobros", 8080, "GET /saldos", True),
]
SENSORES = {"taller": "10.16.1.", "oficina": "10.16.2."}


def suma(datos):
    """La suma de control de IP y de TCP."""
    datos += b"\0" * (len(datos) % 2)
    total = sum(struct.unpack(f"!{len(datos) // 2}H", datos))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def paquete(origen, destino, seq, ack, flags, datos=b""):
    (ip_o, puerto_o), (ip_d, puerto_d) = origen, destino
    a, b = ip_address(ip_o).packed, ip_address(ip_d).packed
    tcp = struct.pack("!HHIIBBHHH", puerto_o, puerto_d, seq, ack, 5 << 4, flags, 64240, 0, 0)
    control = suma(a + b + struct.pack("!BBH", 0, 6, len(tcp) + len(datos)) + tcp + datos)
    tcp = tcp[:16] + struct.pack("!H", control) + tcp[18:]
    ip = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(tcp) + len(datos), seq & 0xFFFF, 0x4000, 64, 6, 0, a, b)
    ip = ip[:10] + struct.pack("!H", suma(ip)) + ip[12:]
    mac = [bytes.fromhex("02000a100101"), bytes.fromhex("02000a100102")]
    if ip_d.startswith("10.16.4."):
        mac.reverse()
    return mac[0] + mac[1] + b"\x08\x00" + ip + tcp + datos


def conexion(cliente, servidor, pedido, nombre, llega):
    """(segundos desde el comienzo, paquete). Si no llega, solo se ven los intentos."""
    if not llega:
        return [(0, paquete(cliente, servidor, 1000, 0, SYN)), (1, paquete(cliente, servidor, 1000, 0, SYN))]
    ida = f"{pedido} HTTP/1.1\r\nHost: {nombre}.calesitas.example\r\nContent-Length: 0\r\n\r\n".encode()
    cuerpo = "Datos inventados.\n"
    vuelta = f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {len(cuerpo)}\r\n\r\n{cuerpo}".encode()
    n, m = 1001 + len(ida), 5001 + len(vuelta)
    pasos = [paquete(cliente, servidor, 1000, 0, SYN), paquete(servidor, cliente, 5000, 1001, SYN | ACK),
             paquete(cliente, servidor, 1001, 5001, ACK), paquete(cliente, servidor, 1001, 5001, PSH | ACK, ida),
             paquete(servidor, cliente, 5001, n, PSH | ACK, vuelta), paquete(cliente, servidor, n, m, FIN | ACK),
             paquete(servidor, cliente, m, n + 1, FIN | ACK), paquete(cliente, servidor, n + 1, m + 1, ACK)]
    return [(i * 0.002, p) for i, p in enumerate(pasos)]


def armar(carpeta):
    carpeta = Path(carpeta)
    (carpeta / "captura").mkdir(parents=True, exist_ok=True)
    capturas = {nombre: [] for nombre in SENSORES}
    pedidos, clientes, servidores = ["id  hora UTC  desde      hacia          pedido"], ["id  qué vio quien pidió"], []
    for i, (id_, hora, desde, hacia, puerto, pedido, llega) in enumerate(EVENTOS):
        cuando = datetime.fromisoformat(f"2026-12-09T{hora}+00:00")
        origen = EQUIPOS[desde]
        for nombre, red in SENSORES.items():
            if origen.startswith(red):
                for demora, p in conexion((origen, 40101 + 7 * i), (EQUIPOS[hacia], puerto), pedido, hacia, llega):
                    capturas[nombre].append((cuando + timedelta(seconds=demora), p))
        pedidos.append(f"{id_}  {hora}  {desde:<9}  {hacia + ':' + str(puerto):<13}  {pedido}")
        clientes.append(f"{id_}  " + ("contestó 200" if llega else "sin respuesta en 2 segundos"))
        if llega:
            servidores.append(f"{hora}  {hacia:<8}  {origen}  :{puerto}  {pedido}  200")
    contadores = []
    for nombre, lista in capturas.items():
        with open(carpeta / "captura" / f"{nombre}.pcap", "wb") as archivo:
            archivo.write(struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1))
            for cuando, p in lista:
                archivo.write(struct.pack("<IIII", int(cuando.timestamp()), cuando.microsecond, len(p), len(p)) + p)
        contadores += [f"{nombre}.pcap", f"{len(lista)} packets captured", f"{len(lista)} packets received by filter",
                       "0 packets dropped by kernel"]
    for nombre, renglones in (("pedidos", pedidos), ("clientes", clientes), ("servidores", servidores),
                              ("contadores", contadores)):
        (carpeta / f"{nombre}.txt").write_text("\n".join(renglones) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    armar(sys.argv[1])
