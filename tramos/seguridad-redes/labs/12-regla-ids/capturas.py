"""Arma las capturas de la práctica y las de cada ronda. Todo es inventado.

  python3 capturas.py CARPETA          las ocho capturas de datos/
"""
import json
import random
import struct
import sys
from datetime import datetime, timezone
from ipaddress import ip_address
from pathlib import Path

LAB = Path(__file__).resolve().parent
PEDIDOS, ARCHIVO = "10.12.2.20", "10.12.2.21"
IDA, VUELTA = ">", "<"
SYN, ACK, PSH, FIN = 0x02, 0x10, 0x08, 0x01


# --- De mensajes a paquetes


def suma(datos):
    """La suma de control de IP y de TCP."""
    if len(datos) % 2:
        datos += b"\0"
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
    mac = {True: bytes.fromhex("02000a0c0201"), False: bytes.fromhex("02000a0c0101")}
    ida = ip_d.startswith("10.12.2.")
    return mac[ida] + mac[not ida] + b"\x08\x00" + ip + tcp + datos


def conexion(cliente, servidor, mensajes, apertura=True):
    """Los paquetes de una conexión. Sin apertura, la captura empieza cuando ya estaba abierta."""
    punta = {IDA: cliente, VUELTA: servidor}
    seq = {IDA: 1000, VUELTA: 5000}
    otro = {IDA: VUELTA, VUELTA: IDA}
    salida = []

    def mandar(sentido, flags, datos=b""):
        contra = otro[sentido]
        ack = seq[contra] if flags & ACK else 0
        salida.append(paquete(punta[sentido], punta[contra], seq[sentido], ack, flags, datos))
        seq[sentido] += len(datos) + bool(flags & (SYN | FIN))

    if apertura:
        mandar(IDA, SYN)
        mandar(VUELTA, SYN | ACK)
        mandar(IDA, ACK)
    for sentido, datos in mensajes:
        for i in range(0, len(datos), 1400):
            mandar(sentido, PSH | ACK, datos[i:i + 1400])
        mandar(otro[sentido], ACK)
    mandar(IDA, FIN | ACK)
    mandar(VUELTA, FIN | ACK)
    mandar(IDA, ACK)
    return salida


def guardar(ruta, paquetes, hora):
    momento = int(datetime(2026, 11, 10, *hora, tzinfo=timezone.utc).timestamp()) * 1_000_000
    with open(ruta, "wb") as archivo:
        archivo.write(struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1))
        for p in paquetes:
            archivo.write(struct.pack("<IIII", *divmod(momento, 1_000_000), len(p), len(p)) + p)
            momento += 2000


# --- Pedidos y respuestas


def pedido(metodo, ruta, servidor, cuerpo=""):
    nombre = "archivo" if servidor == ARCHIVO else "pedidos"
    texto = f"{metodo} {ruta} HTTP/1.1\r\nHost: {nombre}.fuelle.test\r\nUser-Agent: navegador-del-taller\r\n"
    if metodo == "POST":
        texto += f"Content-Type: text/plain; charset=utf-8\r\nContent-Length: {len(cuerpo.encode())}\r\n"
    return IDA, (texto + "\r\n" + cuerpo).encode()


def respuesta(codigo, cuerpo):
    motivo = {200: "OK", 403: "Forbidden", 404: "Not Found"}[codigo]
    return VUELTA, (f"HTTP/1.1 {codigo} {motivo}\r\nContent-Type: text/plain; charset=utf-8\r\n"
                    f"Content-Length: {len(cuerpo.encode())}\r\n\r\n{cuerpo}").encode()


def cifrado():
    """Una conexión TLS 1.3 de verdad entre dos programas de prueba. Adentro va GET /interno/respaldo."""
    return [(s, bytes.fromhex(h)) for s, h in json.loads((LAB / "datos" / "cifrado.json").read_text())]


def practica():
    viejo = "/interno/respaldo"
    return {
        1: conexion(("10.12.1.14", 40112), (PEDIDOS, 80), [
            pedido("GET", "/ayuda", PEDIDOS),
            respuesta(200, "La copia vieja estaba en /interno/respaldo. Ya no se usa.\n")]),
        2: conexion(("10.12.1.14", 40120), (PEDIDOS, 80), [
            pedido("GET", viejo, PEDIDOS), respuesta(200, "Copia del lunes: 214 pedidos.\n")]),
        3: conexion(("10.12.1.22", 51300), (PEDIDOS, 8443), cifrado()),
        4: conexion(("10.12.1.22", 51344), (ARCHIVO, 80), [
            pedido("GET", viejo, ARCHIVO), respuesta(200, "Copia del martes: 219 pedidos.\n")]),
        5: conexion(("10.12.1.31", 38870), (PEDIDOS, 8080), [
            pedido("GET", viejo + "?dia=lunes", PEDIDOS), respuesta(404, "No existe esa página.\n")]),
        6: conexion(("10.12.1.31", 38902), (PEDIDOS, 80), [
            pedido("GET", "/buscar?texto=" + viejo, PEDIDOS), respuesta(200, "Sin resultados.\n")]),
        7: conexion(("10.12.1.22", 51402), (PEDIDOS, 80), [
            pedido("GET", viejo + "-guia", PEDIDOS), respuesta(200, "Las copias se piden ahora en archivo.\n")]),
        8: conexion(("10.12.1.14", 40044), (PEDIDOS, 80), [
            pedido("GET", viejo, PEDIDOS), respuesta(200, "Copia del lunes: 214 pedidos.\n")], apertura=False),
    }


# --- La ronda: seis capturas para la regla de reglas/ronda.rules


def ronda(numero):
    """Letra -> (si la regla avisa, paquetes). Sale siempre igual para el mismo número."""
    azar = random.Random(numero)
    ok, no = respuesta(200, "Listo.\n"), respuesta(403, "No tenés permiso.\n")

    def taller():
        return f"10.12.1.{azar.randrange(11, 60)}", azar.randrange(33000, 60000)

    def servidor():
        return azar.choice([PEDIDOS, ARCHIVO]), azar.choice([80, 8080])

    def armar(cliente, destino, metodo, ruta, contesta, cuerpo="fuelle=120\n"):
        return conexion(cliente, destino, [pedido(metodo, ruta, destino[0], cuerpo if metodo == "POST" else ""), contesta])

    avisan = [
        lambda: armar(taller(), servidor(), "POST", "/precios", ok),
        lambda: armar(taller(), servidor(), "POST", f"/precios?lista={azar.randrange(2, 9)}", no),
        lambda: armar(taller(), servidor(), "POST", "/precios-mayoristas", ok),
    ]
    callan = [
        lambda: armar(taller(), servidor(), "GET", "/precios", ok),
        lambda: armar(taller(), servidor(), "POST", "/notas", ok, "Revisar /precios antes del viernes\n"),
        lambda: armar((f"10.12.3.{azar.randrange(11, 60)}", azar.randrange(33000, 60000)), servidor(), "POST", "/precios", no),
        lambda: armar(taller(), servidor(), "POST", "/borrador/precios", ok),
        lambda: armar(taller(), servidor(), "GET", "/ayuda", respuesta(200, "Los cambios van con POST a /precios.\n")),
        lambda: conexion(taller(), (PEDIDOS, 8443), cifrado()),
    ]
    si = azar.randrange(1, 4)
    casos = [(True, f) for f in azar.sample(avisan, si)] + [(False, f) for f in azar.sample(callan, 6 - si)]
    azar.shuffle(casos)
    return {letra: (avisa, armar_caso()) for letra, (avisa, armar_caso) in zip("abcdef", casos)}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    for n, paquetes in practica().items():
        guardar(Path(sys.argv[1]) / f"captura-{n}.pcap", paquetes, (14, 5 * n, 0))
