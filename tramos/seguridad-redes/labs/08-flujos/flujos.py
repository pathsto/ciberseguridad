#!/usr/bin/env python3
"""Resume una captura guardada en flujos. Lee archivos: no mira ninguna red.

  python3 flujos.py mostrar datos/captura.pcap       un renglón por paquete
  python3 flujos.py agrupar datos/captura.pcap 60    un renglón por flujo, con 60 segundos de silencio
  python3 flujos.py contar datos/serie-1.csv         cuántos valores distintos hay en cada campo
"""
import csv
import struct
import sys
from datetime import datetime, timedelta, timezone

CAMPOS = ["inicio", "fin", "origen", "puerto_origen", "destino", "puerto_destino",
          "protocolo", "paquetes", "bytes"]


def hora(micros):
    """Microsegundos desde 1970 -> 2026-11-04T13:20:02.110Z, siempre en UTC."""
    momento = datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(microseconds=micros)
    return momento.strftime("%Y-%m-%dT%H:%M:%S.") + f"{momento.microsecond // 1000:03d}Z"


def agrupar(paquetes, silencio):
    """Junta en un flujo los paquetes del mismo sentido, hasta que haya más de `silencio` microsegundos sin ninguno."""
    flujos = []
    abiertos = {}
    for p in paquetes:
        clave = (p["origen"], p["puerto_origen"], p["destino"], p["puerto_destino"], p["protocolo"])
        flujo = abiertos.get(clave)
        if flujo is None or p["momento"] - flujo["fin"] > silencio:
            flujo = dict(zip(CAMPOS[2:7], clave), inicio=p["momento"], paquetes=0, bytes=0)
            abiertos[clave] = flujo
            flujos.append(flujo)
        flujo["fin"] = p["momento"]
        flujo["paquetes"] += 1
        flujo["bytes"] += p["bytes_ip"]
    return flujos


# --- De acá para abajo: abrir el archivo de la captura y escribir en pantalla

NOMBRES = {6: "tcp", 17: "udp"}
FLAGS = [(2, "SYN"), (1, "FIN"), (4, "RST"), (16, "ACK")]


def leer_pcap(nombre):
    """Lee un pcap clásico, de Ethernet, con paquetes IPv4 de TCP o UDP sin fragmentar."""
    with open(nombre, "rb") as archivo:
        todo = archivo.read()
    if todo[:4] != b"\xd4\xc3\xb2\xa1" or struct.unpack("<I", todo[20:24])[0] != 1:
        sys.exit(f"{nombre}: este programa solo abre las capturas del laboratorio (pcap clásico, Ethernet).")
    paquetes, lugar = [], 24
    while lugar < len(todo):
        segundos, micros, largo = struct.unpack("<III", todo[lugar:lugar + 12])
        trama = todo[lugar + 16:lugar + 16 + largo]
        lugar += 16 + largo
        ip = trama[14:]
        if trama[12:14] != b"\x08\x00" or ip[9] not in NOMBRES:
            sys.exit(f"{nombre}: el paquete {len(paquetes) + 1} no es IPv4 con TCP o UDP.")
        cabecera = (ip[0] & 15) * 4
        total = struct.unpack("!H", ip[2:4])[0]
        nivel4 = ip[cabecera:total]
        origen, destino = struct.unpack("!HH", nivel4[:4])
        if ip[9] == 6:
            detalle = "+".join(nombre for bit, nombre in FLAGS if nivel4[13] & bit)
            datos = len(nivel4) - (nivel4[12] >> 4) * 4
        else:
            detalle, datos = "-", len(nivel4) - 8
        paquetes.append({
            "momento": segundos * 1_000_000 + micros,
            "origen": ".".join(map(str, ip[12:16])), "puerto_origen": origen,
            "destino": ".".join(map(str, ip[16:20])), "puerto_destino": destino,
            "protocolo": NOMBRES[ip[9]], "bytes_ip": total, "datos": datos, "flags": detalle})
    return paquetes


def mostrar(nombre):
    print(f"{'n':>2}  {'hora UTC':<12}  {'origen':<17}  {'destino':<17}  {'prot':<4}  {'flags':<7}  {'datos':>5}  {'IP':>4}")
    for n, p in enumerate(leer_pcap(nombre), 1):
        print(f"{n:>2}  {hora(p['momento'])[11:23]}  {p['origen'] + ':' + str(p['puerto_origen']):<17}  "
              f"{p['destino'] + ':' + str(p['puerto_destino']):<17}  {p['protocolo']:<4}  {p['flags']:<7}  "
              f"{p['datos']:>5}  {p['bytes_ip']:>4}")


def escribir(flujos, salida):
    tabla = csv.DictWriter(salida, CAMPOS, lineterminator="\n")
    tabla.writeheader()
    for f in flujos:
        tabla.writerow({**f, "inicio": hora(f["inicio"]), "fin": hora(f["fin"])})


def contar(nombre):
    """Separa los renglones según la red de destino y cuenta valores distintos."""
    with open(nombre, encoding="utf-8", newline="") as archivo:
        renglones = list(csv.DictReader(archivo))
    for red, que in (("10.8.2.", "hacia los servidores"), ("10.8.1.", "hacia los equipos")):
        parte = [r for r in renglones if r["destino"].startswith(red)]
        print(f"{que} ({red}x): {len(parte)} renglones")
        if parte:
            for campo in CAMPOS[2:6]:
                cuantos = len({r[campo] for r in parte})
                print(f"  {campo:<15} {cuantos:>3} distinto{'s' if cuantos > 1 else ''}")


def segundos(texto):
    """'60' o '0,5' -> microsegundos."""
    try:
        valor = round(float(texto.replace(",", ".")) * 1_000_000)
        if valor <= 0:
            raise ValueError
    except (ValueError, OverflowError):
        sys.exit(f"El silencio va en segundos y es mayor que cero, por ejemplo 60. No entiendo «{texto}».")
    return valor


def principal(args):
    if len(args) == 2 and args[0] == "mostrar":
        mostrar(args[1])
    elif len(args) == 3 and args[0] == "agrupar":
        flujos = agrupar(leer_pcap(args[1]), segundos(args[2]))
        escribir(flujos, sys.stdout)
        print(f"{len(flujos)} flujos, {sum(f['paquetes'] for f in flujos)} paquetes, "
              f"{sum(f['bytes'] for f in flujos)} bytes", file=sys.stderr)
    elif len(args) == 2 and args[0] == "contar":
        contar(args[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    try:
        principal(sys.argv[1:])
    except OSError as error:
        sys.exit(f"No puedo abrir {error.filename}: {error.strerror}")
    except KeyError as error:
        sys.exit(f"A ese archivo le falta la columna {error}.")
