#!/usr/bin/env python3
"""Arma los archivos de captura inventados de esta clase. Solo escribe archivos: no manda nada a ninguna red.

Tiene las respuestas a la vista: no lo abras antes de terminar la práctica.
"""
import random
import struct
import sys
from ipaddress import ip_address
from pathlib import Path

TODOS = "ff:ff:ff:ff:ff:ff"
INICIO = 1772528400  # 2026-03-03 09:00:00 UTC


def m(final):
    return f"00:00:5e:00:53:{final}"


def b(mac):
    return bytes.fromhex(mac.replace(":", ""))


def ip(texto):
    return ip_address(texto).packed


def suma(datos):
    if len(datos) % 2:
        datos += b"\0"
    total = sum(struct.unpack(f"!{len(datos) // 2}H", datos))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def trama(de, a, tipo, cuerpo):
    return (b(a) + b(de) + struct.pack("!H", tipo) + cuerpo).ljust(60, b"\0")


def local(mac):
    """La fe80:: que sale de la MAC."""
    d = b(mac)
    return str(ip_address(b"\xfe\x80" + bytes(6) + bytes([d[0] ^ 2]) + d[1:3] + b"\xff\xfe" + d[3:]))


def arp(de, a, op, dice_ip, busca_ip, busca_mac="00:00:00:00:00:00"):
    return trama(de, a, 0x0806, struct.pack("!HHBBH", 1, 0x0800, 6, 4, op) + b(de) + ip(dice_ip) + b(busca_mac) + ip(busca_ip))


def ipv4(de, a, origen, destino, protocolo, cuerpo):
    c = struct.pack("!BBHHHBBH", 0x45, 0, 20 + len(cuerpo), 0, 0, 64, protocolo, 0) + ip(origen) + ip(destino)
    return trama(de, a, 0x0800, c[:10] + struct.pack("!H", suma(c)) + c[12:] + cuerpo)


def ping(de, a, origen, destino, tipo, orden):
    c = struct.pack("!BBHHH", tipo, 0, 0, 7, orden) + bytes(24)
    return ipv4(de, a, origen, destino, 1, c[:2] + struct.pack("!H", suma(c)) + c[4:])


def dhcp(mensaje, cliente, xid, de=None, a=TODOS, origen="0.0.0.0", destino="255.255.255.255", ofrece="0.0.0.0",
         servidor=None, pide=None, router=None, dns=None, a_todos=False):
    responde = mensaje in (2, 5, 6)
    cuerpo = struct.pack("!BBBBIHH", 2 if responde else 1, 1, 6, 0, xid, 0, 0x8000 if a_todos else 0)
    cuerpo += bytes(4) + ip(ofrece) + bytes(8) + b(cliente) + bytes(10 + 64 + 128) + bytes.fromhex("63825363")
    cuerpo += bytes([53, 1, mensaje])
    if pide:
        cuerpo += b"\x32\x04" + ip(pide)
    if servidor:
        cuerpo += b"\x36\x04" + ip(servidor)
    if router:
        cuerpo += b"\x33\x04" + struct.pack("!I", 28800) + b"\x01\x04" + ip("255.255.255.0") + b"\x03\x04" + ip(router) + b"\x06\x04" + ip(dns)
    cuerpo = (cuerpo + b"\xff").ljust(300, b"\0")
    puertos = (67, 68) if responde else (68, 67)
    udp = struct.pack("!HHHH", *puertos, 8 + len(cuerpo), 0) + cuerpo
    control = suma(ip(origen) + ip(destino) + struct.pack("!BBH", 0, 17, len(udp)) + udp) or 0xFFFF
    return ipv4(de or cliente, a, origen, destino, 17, udp[:6] + struct.pack("!H", control) + udp[8:])


def icmp6(de, a, origen, destino, cuerpo, saltos=255):
    seudo = ip(origen) + ip(destino) + struct.pack("!II", len(cuerpo), 58)
    cuerpo = cuerpo[:2] + struct.pack("!H", suma(seudo + cuerpo)) + cuerpo[4:]
    return trama(de, a, 0x86DD, struct.pack("!IHBB", 6 << 28, len(cuerpo), 58, saltos) + ip(origen) + ip(destino) + cuerpo)


def anuncio(de, prefijo, baja=False):
    cuerpo = struct.pack("!BBHBBHII", 134, 0, 0, 64, 0x18 if baja else 0, 1800, 0, 0) + b"\x01\x01" + b(de)
    cuerpo += struct.pack("!BBBBIII", 3, 4, 64, 0xC0, 86400, 14400, 0) + ip(prefijo)
    return icmp6(de, "33:33:00:00:00:01", local(de), "ff02::1", cuerpo)


def pide_routers(de):
    return icmp6(de, "33:33:00:00:00:02", local(de), "ff02::2", struct.pack("!BBHI", 133, 0, 0, 0) + b"\x01\x01" + b(de))


def libre(de, direccion):
    final = ip(direccion)[-3:]
    grupo = str(ip_address(ip("ff02::1:ff00:0")[:13] + final))
    return icmp6(de, "33:33:ff:" + ":".join(f"{x:02x}" for x in final), "::", grupo, struct.pack("!BBHI", 135, 0, 0, 0) + ip(direccion))


def ping6(de, a, origen, destino):
    return icmp6(de, a, origen, destino, struct.pack("!BBHHH", 128, 0, 0, 7, 1) + bytes(24), 64)


def guardar(ruta, tramas, inicio=INICIO):
    salida = struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
    for cuando, t in tramas:
        micros = round(cuando * 1000) * 1000
        salida += struct.pack("<IIII", inicio + micros // 10**6, micros % 10**6, len(t), len(t)) + t
    Path(ruta).write_bytes(salida)


# --- Las tres capturas de la clase ------------------------------------------

def fijas(carpeta):
    red = "192.168.70."
    mesa, planos, otra = m("20"), m("10"), m("77")
    guardar(carpeta / "arp.pcap", [
        (0.0, arp(mesa, TODOS, 1, red + "20", red + "10")),
        (0.001, arp(planos, mesa, 2, red + "10", red + "20", mesa)),
        (0.002, ping(mesa, planos, red + "20", red + "10", 8, 1)),
        (0.003, ping(planos, mesa, red + "10", red + "20", 0, 1)),
        (41.2, arp(m("30"), TODOS, 1, red + "30", red + "1")),
        (300.0, arp(m("31"), TODOS, 1, "0.0.0.0", red + "30")),
        (306.0, arp(m("31"), TODOS, 1, red + "30", red + "30")),
        (512.4, arp(otra, TODOS, 1, red + "10", red + "10")),
        (513.0, ping(mesa, otra, red + "20", red + "10", 8, 2)),
        (514.1, arp(planos, TODOS, 1, red + "10", red + "10")),
        (515.0, ping(mesa, planos, red + "20", red + "10", 8, 3)),
        (515.001, ping(planos, mesa, red + "10", red + "20", 0, 3)),
        (540.7, arp(otra, TODOS, 1, red + "10", red + "1")),
        (541.0, ping(mesa, otra, red + "20", red + "10", 8, 4)),
    ])
    casa, reparto = "192.168.8.", m("02")
    buena = dict(de=reparto, origen=red + "2", servidor=red + "2", router=red + "1", dns=red + "2")
    ajena = dict(de=m("88"), origen=casa + "1", servidor=casa + "1", router=casa + "1", dns=casa + "1")
    guardar(carpeta / "dhcp.pcap", [
        (0.0, dhcp(1, mesa, 0x51A0C7E2)),
        (0.004, dhcp(2, mesa, 0x51A0C7E2, a=mesa, destino=red + "20", ofrece=red + "20", **buena)),
        (0.019, dhcp(2, mesa, 0x51A0C7E2, a=mesa, destino=casa + "23", ofrece=casa + "23", **ajena)),
        (0.03, dhcp(3, mesa, 0x51A0C7E2, pide=red + "20", servidor=red + "2")),
        (0.035, dhcp(5, mesa, 0x51A0C7E2, a=mesa, destino=red + "20", ofrece=red + "20", **buena)),
        (95.0, dhcp(1, m("11"), 0x0B3F9D14, a_todos=True)),
        (95.004, dhcp(2, m("11"), 0x0B3F9D14, ofrece=red + "11", a_todos=True, **buena)),
        (95.021, dhcp(2, m("11"), 0x0B3F9D14, ofrece=casa + "24", a_todos=True, **ajena)),
        (95.04, dhcp(3, m("11"), 0x0B3F9D14, pide=red + "11", servidor=red + "2", a_todos=True)),
        (95.045, dhcp(5, m("11"), 0x0B3F9D14, ofrece=red + "11", a_todos=True, **buena)),
        (180.0, dhcp(1, m("21"), 0x7C22E8A9)),
        (180.03, dhcp(3, m("21"), 0x7C22E8A9, pide=casa + "25", servidor=casa + "1")),
    ])
    final = "3c5e:91d7:42af:b806"
    guardar(carpeta / "anuncios.pcap", [
        (0.0, pide_routers(mesa)),
        (0.02, anuncio(m("01"), "2001:db8:70::")),
        (0.05, anuncio(m("03"), "2001:db8:70::", baja=True)),
        (0.09, libre(mesa, "2001:db8:70:0:" + final)),
        (0.12, anuncio(m("88"), "2001:db8:99::")),
        (0.4, libre(mesa, "2001:db8:99:0:77e1:0c4b:9a35:d21f")),
        (6.0, ping6(mesa, m("88"), "2001:db8:99:0:77e1:0c4b:9a35:d21f", "2001:db8:500::5")),
        (200.0, anuncio(m("01"), "2001:db8:70::")),
    ])


# --- La ronda ---------------------------------------------------------------

def armar_ronda(azar):
    """Devuelve (texto de la lista, {tipo: trama que no corresponde}, {tipo: tramas}). Al menos una captura coincide con la lista."""
    n = azar.randrange(20, 240)
    red, prefijo = f"192.168.{n}.", f"2001:db8:{n}::"
    finales = azar.sample([f"{x:02x}" for x in range(16, 250)], 9)
    router, reparto, respaldo, servidor, pc, otra_pc, camara, placa, ajena = (m(x) for x in finales)
    ip_de = dict(zip(("servidor", "pc", "otra", "camara"), (red + str(x) for x in azar.sample(range(10, 200), 4))))
    lista = f"""# Lista de equipos esperados de la ronda. Red inventada. Capturado en: ventas
# equipo | IPv4 | MAC | qué es
router   | {red}1 | {router} | la salida
reparto  | {red}2 | {reparto} | reparte direcciones por DHCP
respaldo | {red}3 | {respaldo} | router de reserva
fotos    | {ip_de['servidor']} | {servidor} | guarda las fotos
ventas   | {ip_de['pc']} | {pc} | acá se capturó
deposito | {ip_de['otra']} | {otra_pc} | computadora del depósito
camara   | {ip_de['camara']} | {camara} | mira la puerta

# Cambios previstos: equipo | MAC nueva | motivo
cambio camara | {placa} | hoy, placa de red nueva

# Lo que tiene que decir cada servicio
dhcp     | servidor {red}2 | router {red}1 | dns {red}2 | lo manda reparto
anuncio  | prefijo {prefijo}/64 | lo mandan router, respaldo
"""
    cuantas = azar.choice((1, 2))
    malas = dict.fromkeys(azar.sample(("arp", "dhcp", "anuncios"), cuantas))

    t = [arp(pc, TODOS, 1, ip_de["pc"], ip_de["servidor"]), arp(servidor, pc, 2, ip_de["servidor"], ip_de["pc"], pc)]
    sueltas = [[arp(camara, TODOS, 1, ip_de["camara"], red + "1"), arp(placa, TODOS, 1, "0.0.0.0", ip_de["camara"]),
                arp(placa, TODOS, 1, ip_de["camara"], ip_de["camara"])],
               [arp(router, TODOS, 1, red + "1", ip_de["otra"])]]
    if "arp" in malas:
        quien = azar.choice((red + "1", ip_de["servidor"]))
        pregunta = azar.random() < 0.5
        malas["arp"] = arp(ajena, TODOS, 1, quien, red + "2" if pregunta else quien)
        sueltas.append([malas["arp"]])
    azar.shuffle(sueltas)
    capturas = {"arp": t + sum(sueltas, [])}

    buena = dict(de=reparto, origen=red + "2", servidor=red + "2", router=red + "1", dns=red + "2")
    xid, otro_xid = azar.randrange(1, 2**32), azar.randrange(1, 2**32)
    ofertas = [dhcp(2, pc, xid, a=pc, destino=ip_de["pc"], ofrece=ip_de["pc"], **buena)]
    if "dhcp" in malas:
        # O se presenta con otra dirección, o copia la del servidor de la lista y lo delata la MAC.
        copia = azar.random() < 0.5
        casa = "192.168.8." if not copia else red
        ajenos = dict(de=ajena, origen=casa + ("1" if not copia else "2"), servidor=casa + ("1" if not copia else "2"),
                      router=casa + ("1" if not copia else "254"), dns=casa + ("1" if not copia else "254"))
        malas["dhcp"] = dhcp(2, pc, xid, a=pc, destino=casa + "231", ofrece=casa + "231", **ajenos)
        ofertas.append(malas["dhcp"])
        azar.shuffle(ofertas)
    fin = [dhcp(3, pc, xid, pide=ip_de["pc"], servidor=red + "2"),
           dhcp(5, pc, xid, a=pc, destino=ip_de["pc"], ofrece=ip_de["pc"], **buena)]
    vecina = [dhcp(1, otra_pc, otro_xid, a_todos=True), dhcp(2, otra_pc, otro_xid, ofrece=ip_de["otra"], a_todos=True, **buena),
              dhcp(3, otra_pc, otro_xid, pide=ip_de["otra"], servidor=red + "2", a_todos=True),
              dhcp(5, otra_pc, otro_xid, ofrece=ip_de["otra"], a_todos=True, **buena)]
    propia = [dhcp(1, pc, xid)] + ofertas + fin
    # Si hay otro servidor, también le habría contestado a la vecina: esa parte va solo cuando no lo hay.
    capturas["dhcp"] = propia if "dhcp" in malas else (propia + vecina if azar.random() < 0.5 else vecina + propia)

    anuncios = [anuncio(router, prefijo), anuncio(respaldo, prefijo, baja=True)]
    if "anuncios" in malas:
        # O lo manda un equipo que no corresponde, o un router de la lista con un prefijo que no va.
        malas["anuncios"] = anuncio(ajena if azar.random() < 0.5 else azar.choice((router, respaldo)), "2001:db8:999::")
        anuncios.append(malas["anuncios"])
    azar.shuffle(anuncios)
    capturas["anuncios"] = [pide_routers(pc)] + anuncios + [anuncio(router, prefijo)]
    return lista, malas, {tipo: [(i * 1.7, x) for i, x in enumerate(ts)] for tipo, ts in capturas.items()}


def ronda(carpeta, semilla=None):
    lista, _, capturas = armar_ronda(random.Random(semilla))
    carpeta.mkdir()
    (carpeta / "equipos.txt").write_text(lista, encoding="utf-8")
    for tipo, tramas in capturas.items():
        guardar(carpeta / f"{tipo}.pcap", tramas)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 armar.py CARPETA (escribe ahí las tres capturas de la clase)")
    fijas(Path(sys.argv[1]))
