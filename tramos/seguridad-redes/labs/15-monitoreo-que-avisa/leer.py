"""Lee capturas y registros de esta práctica. No mira ninguna red.

  python3 leer.py captura ARCHIVO.pcap|CARPETA    una conexión por renglón, con lo que se pidió por HTTP
  python3 leer.py eve ARCHIVO                     las alertas que guardó Suricata
"""
import json
import re
import struct
import sys
from datetime import datetime, timezone
from ipaddress import ip_address
from pathlib import Path

SYN, ACK = 0x02, 0x10


def paquetes(ruta):
    """Los paquetes TCP sobre IPv4 de una captura pcap de Ethernet. Lo demás se saltea."""
    datos = Path(ruta).read_bytes()
    if not datos:
        return
    if datos[:4] != b"\xd4\xc3\xb2\xa1" or struct.unpack("<I", datos[20:24])[0] != 1:
        sys.exit(f"{ruta}: esperaba una captura pcap de una interfaz Ethernet.")
    lugar = 24
    while lugar + 16 <= len(datos):
        segundos, micros, largo = struct.unpack("<III", datos[lugar:lugar + 12])
        trama = datos[lugar + 16:lugar + 16 + largo]
        lugar += 16 + largo
        if trama[12:14] != b"\x08\x00" or len(trama) < 54 or trama[23] != 6:
            continue
        ip = trama[14:]
        tcp = ip[(ip[0] & 15) * 4:struct.unpack("!H", ip[2:4])[0]]
        if len(tcp) < 20:
            continue
        puertos = struct.unpack("!HH", tcp[:4])
        yield {"hora": segundos + micros / 1e6,
               "origen": str(ip_address(ip[12:16])), "puerto_origen": puertos[0],
               "destino": str(ip_address(ip[16:20])), "puerto": puertos[1],
               "flags": tcp[13], "datos": tcp[(tcp[12] >> 4) * 4:]}


def conexiones(ruta):
    """Una por apertura: quién, a quién, si le contestaron, qué pidió y con qué código le respondieron."""
    ruta = Path(ruta)
    if not ruta.exists():
        return []
    archivos = sorted(ruta.glob("*.pcap")) if ruta.is_dir() else [ruta]
    todas = []
    for archivo in archivos:
        abiertas = {}
        for p in paquetes(archivo):
            ida = (p["origen"], p["puerto_origen"], p["destino"], p["puerto"])
            vuelta = (p["destino"], p["puerto"], p["origen"], p["puerto_origen"])
            if p["flags"] & (SYN | ACK) == SYN:
                if ida not in abiertas:
                    abiertas[ida] = {**p, "contesta": False, "pedido": "", "codigo": ""}
                    todas.append(abiertas[ida])
            elif vuelta in abiertas:
                if p["flags"] & SYN:
                    abiertas[vuelta]["contesta"] = True
                codigo = re.match(rb"HTTP/1\.[01] (\d{3})", p["datos"])
                if codigo:
                    abiertas[vuelta]["codigo"] = codigo[1].decode()
            elif ida in abiertas:
                pedido = re.match(rb"([A-Z]+ \S+) HTTP/1\.[01]\r\n", p["datos"])
                if pedido:
                    abiertas[ida]["pedido"] = pedido[1].decode("ascii", "replace")
    return sorted(todas, key=lambda c: c["hora"])


def alertas(ruta):
    """Las alertas de un eve.json, en orden. Si el archivo no está, ninguna."""
    if not Path(ruta).exists():
        return []
    with open(ruta, encoding="utf-8") as lineas:
        eventos = [json.loads(linea) for linea in lineas if linea.strip()]
    return sorted((e for e in eventos if e["event_type"] == "alert"), key=lambda e: e["timestamp"])


def hora_alerta(e):
    return datetime.strptime(e["timestamp"], "%Y-%m-%dT%H:%M:%S.%f%z").astimezone(timezone.utc)


def mostrar_captura(ruta):
    lista = conexiones(ruta)
    print(f"{ruta}: " + (f"conexiones: {len(lista)}" if lista else "ninguna conexión"))
    for c in lista:
        hora = datetime.fromtimestamp(c["hora"], timezone.utc).strftime("%H:%M:%S")
        que = f"{c['pedido']}  {c['codigo']}".strip() if c["contesta"] else "sin respuesta"
        print(f"  {hora}  {c['origen']} -> {c['destino']}:{c['puerto']}  {que or 'abierta, sin pedido HTTP'}")


def mostrar_eve(ruta):
    lista = alertas(ruta)
    print(f"{ruta}: " + (f"alertas: {len(lista)}" if lista else "ninguna alerta"))
    for e in lista:
        print(f"  {hora_alerta(e):%H:%M:%S}  {e['src_ip']} -> {e['dest_ip']}:{e['dest_port']}"
              f"  {e['alert']['signature_id']}  {e['alert']['signature']}")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("captura", "eve"):
        sys.exit(__doc__)
    if not Path(sys.argv[2]).exists():
        sys.exit(f"No encuentro {sys.argv[2]}. ¿Estás en la carpeta del laboratorio?")
    mostrar_captura(sys.argv[2]) if sys.argv[1] == "captura" else mostrar_eve(sys.argv[2])
