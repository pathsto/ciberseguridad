"""Muestra una captura guardada, un renglón por paquete. Lee un archivo: no captura nada ni usa la red.

  python3 sensor.py mostrar ARCHIVO.pcap
"""
import struct
import sys
from datetime import datetime, timedelta, timezone

ETHERNET, SOLO_IP = 1, 101  # wg0 no usa Ethernet: el paquete IP va sin nada adelante
FLAGS = ((2, "SYN"), (1, "FIN"), (4, "RST"), (16, "ACK"))


def leer_pcap(archivo):
    """Lee pcap clásico con IPv4 y TCP o UDP. Devuelve una lista de paquetes."""
    with open(archivo, "rb") as abierto:
        datos = abierto.read()
    if datos[:4] != b"\xd4\xc3\xb2\xa1":
        sys.exit(f"{archivo} no es una captura como las de esta clase.")
    tipo, lugar, paquetes = struct.unpack("<I", datos[20:24])[0], 24, []
    while lugar < len(datos):
        segundos, micros, largo, _ = struct.unpack("<IIII", datos[lugar:lugar + 16])
        ip = datos[lugar + 16 + (14 if tipo == ETHERNET else 0):lugar + 16 + largo]
        lugar += 16 + largo
        cabecera = (ip[0] & 15) * 4
        puertos = struct.unpack("!HH", ip[cabecera:cabecera + 4])
        paquetes.append({
            "n": len(paquetes) + 1,
            "micros": segundos * 1_000_000 + micros,
            "origen": ".".join(map(str, ip[12:16])), "puerto_origen": puertos[0],
            "destino": ".".join(map(str, ip[16:20])), "puerto_destino": puertos[1],
            "protocolo": {6: "tcp", 17: "udp"}[ip[9]],
            "flags": ip[cabecera + 13] & 23 if ip[9] == 6 else None,
            "bytes": struct.unpack("!H", ip[2:4])[0],
        })
    return paquetes


def hora(micros):
    """La hora que anotó el sensor, redondeada al milisegundo."""
    cuando = datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(milliseconds=round(micros / 1000))
    return cuando.strftime("%H:%M:%S.") + f"{cuando.microsecond // 1000:03d}"


def mostrar(archivo):
    print(f"{'n':>2}  {'hora':<13} {'origen':<22} {'destino':<22} {'prot':<5} {'flags':<8} {'bytes':>5}")
    for p in leer_pcap(archivo):
        flags = "-" if p["flags"] is None else "+".join(nombre for bit, nombre in FLAGS if p["flags"] & bit)
        origen, destino = (f"{p[lado]}:{p['puerto_' + lado]}" for lado in ("origen", "destino"))
        print(f"{p['n']:>2}  {hora(p['micros']):<13} {origen:<22} {destino:<22} {p['protocolo']:<5} {flags:<8} {p['bytes']:>5}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "mostrar":
        sys.exit(__doc__.strip())
    try:
        mostrar(sys.argv[2])
    except OSError as error:
        sys.exit(f"No puedo abrir {sys.argv[2]}: {error.strerror}. ¿Estás en la carpeta del laboratorio?")
