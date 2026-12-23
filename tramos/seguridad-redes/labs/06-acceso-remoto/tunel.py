#!/usr/bin/env python3
"""Sigue un paquete por un túnel de WireGuard y por el filtro del router.

Calcula, no observa: no abre conexiones, no usa WireGuard, nftables ni SSH.

    tunel.py sale     CASO DESTINO [CONF]           a qué peer se le manda un paquete que sale por wg0
    tunel.py entra    CASO PEER ORIGEN [CONF]       si el túnel acepta ese origen con la clave de ese peer
    tunel.py conecta  CASO QUIEN ORIGEN DESTINO PUERTO [CONF FILTRO]     el camino entero de una conexión TCP nueva
    tunel.py probar   CASO [CONF FILTRO] [sin-PEER]       la lista de conexiones; con sin-PEER, las de ese peer no tienen que pasar
    tunel.py redirige ARCHIVO COMENTARIO DESTINO PUERTO   si esa línea de authorized_keys deja pedir ese destino con -L
    tunel.py preparar                               arma trabajo/ con lo que vas a completar
    tunel.py comprobar paquetes|filtro|baja|ssh     revisa lo que escribiste en trabajo/

CASO es una carpeta: organillos, quesos o marmol. QUIEN es un peer, y entonces el paquete llega
por el túnel con su clave, o una interfaz del router que no sea wg0. Sin CONF ni FILTRO, usa los del caso.
"""
import base64
import ipaddress
import pathlib
import re
import shutil
import sys
from collections import namedtuple
from dataclasses import dataclass, field

AQUI = pathlib.Path(__file__).resolve().parent
TRABAJO = pathlib.Path("trabajo")
SERVICIOS = {"ssh": 22, "domain": 53, "http": 80, "https": 443, "http-alt": 8080}
AVISOS = {"destination-unreachable", "time-exceeded", "parameter-problem", "packet-too-big"}
VECINOS = {"nd-router-solicit", "nd-router-advert", "nd-neighbor-solicit", "nd-neighbor-advert"}
ECOS = {"echo-request", "echo-reply"}
ESTADOS = {"new", "established", "related", "invalid", "untracked"}

Paquete = namedtuple("Paquete", "entra sale proto origen destino porigen pdestino tipo estado")


class Error(Exception):
    pass


def leer(ruta):
    try:
        return pathlib.Path(ruta).read_text("utf-8-sig")
    except (FileNotFoundError, IsADirectoryError):
        raise Error(f"no encuentro {ruta}") from None


def lineas(ruta):
    for n, linea in enumerate(leer(ruta).splitlines(), 1):
        linea = linea.split("#")[0].strip()
        if linea:
            yield n, linea


def direccion(texto):
    try:
        return ipaddress.ip_address(texto)
    except ValueError:
        raise Error(f"{texto!r} no es una dirección") from None


# ---------------------------------------------------------------- el túnel

def leer_conf(ruta):
    """{clave pública: [redes]}, en el orden del archivo."""
    peers, actual, seccion = {}, None, ""
    ruta = pathlib.Path(ruta)
    for n, linea in lineas(ruta):
        def falla(texto):
            return Error(f"{ruta}, línea {n}: {texto}")
        if linea.startswith("["):
            if actual is not None and not actual[0]:
                raise falla("al [Peer] de arriba le falta PublicKey")
            seccion = linea.lower()
            if seccion not in ("[interface]", "[peer]"):
                raise falla(f"no conozco la sección {linea}")
            actual = ["", []] if seccion == "[peer]" else None
            continue
        campo, igual, valor = (t.strip() for t in linea.partition("="))
        campo = campo.lower()
        if not igual or not seccion:
            raise falla(f"no se entiende {linea!r}")
        if seccion == "[interface]":
            if campo not in ("address", "listenport", "privatekey", "mtu", "dns", "table", "fwmark", "saveconfig",
                             "preup", "postup", "predown", "postdown"):
                raise falla(f"[Interface] no lleva {campo!r}")
        elif campo == "publickey":
            try:
                bien = len(base64.b64decode(valor, validate=True)) == 32
            except ValueError:
                bien = False
            if not bien:
                raise falla("esa clave pública no tiene el formato de WireGuard: ¿se cortó al copiarla?")
            if valor in peers:
                raise falla("esa clave ya está en otro [Peer]")
            actual[0] = valor
            peers[valor] = actual[1]
        elif campo == "allowedips":
            try:
                actual[1] += [ipaddress.ip_network(t.strip(), strict=False) for t in valor.split(",") if t.strip()]
            except ValueError as error:
                raise falla(str(error)) from None
        elif campo not in ("endpoint", "persistentkeepalive", "presharedkey"):
            raise falla(f"[Peer] no lleva {campo!r}")
    if actual is not None and not actual[0]:
        raise Error(f"{ruta}: al último [Peer] le falta PublicKey")
    return peers


def de_quien(conf, ip):
    """La clave a la que le toca esa dirección: gana la red más específica y, si empatan, la última leída."""
    mejor, largo = None, -1
    for clave, redes in conf.items():
        for r in redes:
            if ip.version == r.version and ip in r and r.prefixlen >= largo:
                mejor, largo = clave, r.prefixlen
    return mejor


# ---------------------------------------------------------------- el caso

@dataclass
class Fila:
    nombre: str
    quien: str
    hacia: str
    proto: str
    puerto: int
    pares: list       # (origen, destino)


@dataclass
class Caso:
    carpeta: pathlib.Path = None
    interfaces: dict = field(default_factory=dict)     # nombre -> {versión: ip_interface}
    equipos: dict = field(default_factory=dict)        # nombre -> (interfaz, {versión: ip})
    peers: dict = field(default_factory=dict)          # nombre -> (clave, {versión: ip})
    filas: list = field(default_factory=list)
    conf: dict = field(default_factory=dict)           # la configuración con la que empieza el caso

    def interfaz_de(self, ip):
        if de_quien(self.conf, ip):
            return "wg0"
        redes = [(d[ip.version].network.prefixlen, n) for n, d in self.interfaces.items()
                 if ip.version in d and ip in d[ip.version].network]
        return max(redes)[1] if redes else "afuera"

    def es_router(self, ip):
        return any(ip.version in d and d[ip.version].ip == ip for d in self.interfaces.values())

    def nombre_clave(self, clave):
        return next((n for n, (c, _) in self.peers.items() if c == clave), f"la clave {clave[:8]}…")

    def nombre_de(self, ip):
        for nombre, (_, dirs) in list(self.equipos.items()) + list(self.peers.items()):
            if dirs.get(ip.version) == ip:
                return f"{nombre} ({ip})"
        return f"el router ({ip})" if self.es_router(ip) else str(ip)


def leer_caso(nombre):
    carpeta = pathlib.Path(nombre)
    if not (carpeta / "red.txt").exists():
        carpeta = AQUI / nombre
    caso = Caso(carpeta)

    def dirs(textos):
        return {direccion(t).version: direccion(t) for t in textos}
    for _, linea in lineas(carpeta / "red.txt"):
        que, quien_, *resto = linea.split()
        if que == "interfaz":
            caso.interfaces[quien_] = {ipaddress.ip_interface(t).version: ipaddress.ip_interface(t) for t in resto}
        elif que == "peer":
            caso.peers[quien_] = (resto[0], dirs(resto[1:]))
        else:
            caso.equipos[quien_] = (resto[0], dirs(resto[1:]))
    caso.conf = leer_conf(carpeta / "wg0.conf")
    for _, linea in lineas(carpeta / "permisos.txt"):
        nombre_, desde, hacia, proto, puerto, familias, *_ = [c.strip() for c in linea.split("|")]
        versiones = [int(f[-1]) for f in familias.split()]
        origenes = {4: ipaddress.ip_address("198.51.100.7"), 6: ipaddress.ip_address("2001:db8:ffff::7")} \
            if desde == "afuera" else {**caso.peers, **caso.equipos}[desde][1]
        if hacia == "router":
            destinos = {v: d.ip for v, d in caso.interfaces["afuera" if desde == "afuera" else "wg0"].items()}
        else:
            destinos = {**caso.peers, **caso.equipos}[hacia][1]
        caso.filas.append(Fila(nombre_, desde, hacia, proto, int(puerto), [(origenes[v], destinos[v]) for v in versiones]))
    return caso


# ---------------------------------------------------------------- el filtro

@dataclass
class Regla:
    numero: int
    linea: int
    texto: str
    condiciones: list
    orden: str                 # accept, drop, reject o "" si solo cuenta o registra

    def coincide(self, p):
        return all(c(p) for c in self.condiciones)


@dataclass
class Cadena:
    familia: str
    tabla: str
    nombre: str
    hook: str = ""
    prioridad: int = 0
    politica: str = "accept"
    reglas: list = field(default_factory=list)

    def decide(self, p):
        return next((r for r in self.reglas if r.orden and r.coincide(p)), None)


class Lector:
    """Lee una parte chica de la sintaxis de nft. Lo que no conoce, lo rechaza."""

    def __init__(self, ruta, caso):
        self.ruta, self.caso, self.piezas, self.i = ruta, caso, [], 0
        self.redes, self.puertos = {4: set(), 6: set()}, set()
        for n, linea in enumerate(leer(ruta).splitlines(), 1):
            for m in re.finditer(r'"[^"]*"|#.*|!=|==|[{};,]|[^\s{};,"#!=]+|\S', linea):
                if m[0].startswith("#"):
                    break
                self.piezas.append((m[0], n))
            self.piezas.append(("\n", n))

    def error(self, mensaje):
        n = self.piezas[min(self.i, len(self.piezas)) - 1][1] if self.piezas else 0
        return Error(f"{self.ruta}, línea {n}: {mensaje}")

    def ver(self):
        return self.piezas[self.i][0] if self.i < len(self.piezas) else ""

    def tomar(self, *esperadas):
        pieza = self.ver()
        self.i += 1
        if not pieza or (esperadas and pieza not in esperadas):
            raise self.error(f"esperaba {' o '.join(esperadas) or 'algo más'} y hay "
                             f"{repr(pieza) if pieza.strip() else 'el final de la línea'}")
        return pieza

    def saltar(self, cuales="\n;"):
        while self.ver() and self.ver() in cuales:
            self.i += 1

    def leer(self):
        cadenas = []
        self.saltar()
        while self.ver():
            if self.tomar("table", "flush") == "flush":
                self.tomar("ruleset")
                cadenas = []
                self.saltar()
                continue
            familia = self.tomar() if self.ver() in ("ip", "ip6", "inet") else "ip"
            tabla = self.tomar()
            self.saltar("\n")
            self.tomar("{")
            self.saltar()
            while self.ver() != "}":
                self.tomar("chain")
                nombre = self.tomar()
                # Como nft: si la cadena ya existe, sus reglas se agregan al final.
                c = next((c for c in cadenas if (c.familia, c.tabla, c.nombre) == (familia, tabla, nombre)), None)
                if not c:
                    c = Cadena(familia, tabla, nombre)
                    cadenas.append(c)
                self.cadena(c)
                self.saltar()
            self.tomar("}")
            self.saltar()
        return sorted(cadenas, key=lambda c: c.prioridad)

    def cadena(self, c):
        self.saltar("\n")
        self.tomar("{")
        self.saltar()
        while self.ver() != "}":
            if self.ver() == "type":
                self.tipo_de(c)
            elif self.ver() == "policy":
                self.tomar()
                c.politica = self.tomar("accept", "drop")
            else:
                c.reglas.append(self.regla(c))
            self.saltar()
        self.tomar("}")
        if not c.hook:
            raise self.error(f"a la cadena {c.nombre} le falta la línea «type filter hook …»: sin ella no ve ningún paquete")

    def tipo_de(self, c):
        for pieza in ("type", "filter", "hook"):
            self.tomar(pieza)
        c.hook = self.tomar("prerouting", "input", "forward", "output")
        self.tomar("priority")
        base = self.tomar()
        nombres = {"raw": -300, "mangle": -150, "filter": 0, "security": 50}
        try:
            c.prioridad = nombres[base] if base in nombres else int(base)
            if self.ver() in ("+", "-"):
                signo = self.tomar()
                c.prioridad += int(signo + self.tomar())
        except ValueError:
            raise self.error(f"no se entiende la prioridad {base!r}") from None

    def valores(self, convertir, coma=False):
        distinto = self.ver() == "!="
        if self.ver() in ("!=", "=="):
            self.tomar()
        textos = []
        if self.ver() == "{":
            self.tomar()
            self.saltar("\n,")
            while self.ver() != "}":
                textos.append(self.tomar())
                self.saltar("\n,")
            self.tomar("}")
        else:
            textos.append(self.tomar())
            while coma and self.ver() == ",":
                self.tomar()
                textos.append(self.tomar())
        try:
            return distinto, [convertir(t.strip('"')) for t in textos]
        except (ValueError, KeyError):
            raise self.error(f"no se entiende el valor {' '.join(textos)!r}") from None

    def regla(self, c):
        inicio, condiciones, version, proto, orden, limite = self.i, [], "", "", "", False
        linea = self.piezas[self.i][1]
        while self.ver() not in ("\n", ";", "}", ""):
            palabra = self.tomar()
            if palabra == "comment":
                self.tomar()
                break
            if orden:
                if palabra == "with" and orden == "reject":
                    while self.ver() not in ("\n", ";", "}", "", "comment"):
                        self.tomar()
                    continue
                raise self.error(f"sobra {palabra!r} después de «{orden}»")
            if palabra in ("accept", "drop", "reject"):
                orden = palabra
            elif palabra == "counter":
                while self.ver() in ("packets", "bytes"):
                    self.tomar(), self.tomar()
            elif palabra == "log":
                while self.ver() in ("prefix", "level", "flags"):
                    self.tomar(), self.tomar()
            elif palabra == "limit":
                limite = True
                self.tomar("rate"), self.tomar()
                if self.ver() == "burst":
                    self.tomar(), self.tomar(), self.tomar("packets")
            else:
                de = {"ip": "ip", "icmp": "ip", "ip6": "ip6", "icmpv6": "ip6"}.get(palabra, "")
                if de and version and de != version:
                    raise self.error("la regla pide IPv4 e IPv6 a la vez: ningún paquete la cumple; van dos reglas")
                if palabra in ("tcp", "udp", "icmp", "icmpv6"):
                    if proto and palabra != proto:
                        raise self.error(f"la regla pide {proto} y {palabra} a la vez: ningún paquete la cumple")
                    proto = palabra
                version = version or de
                condiciones.append(self.condicion(palabra, c))
        if limite and orden:
            raise self.error("este programa entiende «limit» solo en una regla que registra, sin accept ni drop")
        texto = " ".join(p for p, _ in self.piezas[inicio:self.i] if p != "\n")
        texto = re.sub(r" comment \"[^\"]*\"$| counter( packets \d+ bytes \d+)?", "", texto).replace(" ,", ",")
        return Regla(len(c.reglas) + 1, linea, texto, condiciones, orden)

    def condicion(self, palabra, c):
        if palabra in ("iifname", "oifname", "iif", "oif"):
            campo = "entra" if palabra[0] == "i" else "sale"
            if (campo, c.hook) in (("sale", "input"), ("sale", "prerouting"), ("entra", "output")):
                raise self.error(f"«{palabra}» no sirve en {c.hook}")
            no, v = self.valores(str)
            for nombre in v:
                if nombre not in self.caso.interfaces and nombre != "lo":
                    raise self.error(f"el router no tiene una interfaz {nombre!r}")
            return lambda p: (getattr(p, campo) in v) != no
        if palabra in ("ip", "ip6"):
            version = 4 if palabra == "ip" else 6
            if c.familia not in ("inet", palabra):
                raise self.error(f"«{palabra}» no va en una tabla de familia {c.familia}")
            campo = {"saddr": "origen", "daddr": "destino"}.get(self.tomar())
            if not campo:
                raise self.error(f"de «{palabra}», este programa entiende saddr y daddr")

            def rango(texto):
                if "-" in texto:
                    a, b = (ipaddress.ip_address(t) for t in texto.split("-"))
                    redes = list(ipaddress.summarize_address_range(a, b))
                else:
                    redes = [ipaddress.ip_network(texto)]
                if any(r.version != version for r in redes):
                    raise ValueError
                return redes
            no, listas = self.valores(rango)
            v = [r for lista in listas for r in lista]
            self.redes[version].update(v)
            return lambda p: getattr(p, campo).version == version and any(getattr(p, campo) in r for r in v) != no
        if palabra in ("tcp", "udp", "th"):
            campo = {"sport": "porigen", "dport": "pdestino"}.get(self.tomar())
            if not campo:
                raise self.error(f"de «{palabra}», este programa entiende sport y dport")

            def puertos(texto):
                if texto in SERVICIOS:
                    return SERVICIOS[texto], SERVICIOS[texto]
                a, _, b = texto.partition("-")
                a, b = int(a), int(b or a)
                if not 0 <= a <= b <= 65535:
                    raise ValueError
                return a, b
            no, v = self.valores(puertos)
            self.puertos.update(v)
            protos = ("tcp", "udp") if palabra == "th" else (palabra,)
            return lambda p: p.proto in protos and any(a <= getattr(p, campo) <= b for a, b in v) != no
        if palabra in ("icmp", "icmpv6"):
            self.tomar("type")
            conocidos = ECOS | AVISOS | VECINOS if palabra == "icmpv6" else ECOS | AVISOS - {"packet-too-big"}
            no, v = self.valores(lambda t: {k: k for k in conocidos}[t])
            return lambda p: p.proto == palabra and (p.tipo in v) != no
        if palabra == "ct":
            self.tomar("state")
            if self.ver() == "vmap":
                raise self.error("este programa no entiende «vmap»: escribí una regla por estado")
            no, v = self.valores(lambda t: {k: k for k in ESTADOS}[t], coma=True)
            return lambda p: (p.estado in v) != no
        if palabra == "meta":
            campo = self.tomar("l4proto", "nfproto", "iifname", "oifname")
            if campo in ("iifname", "oifname"):
                return self.condicion(campo, c)
            if campo == "l4proto":
                no, v = self.valores({"tcp": "tcp", "udp": "udp", "icmp": "icmp", "icmpv6": "icmpv6",
                                      "ipv6-icmp": "icmpv6"}.__getitem__)
                return lambda p: (p.proto in v) != no
            no, v = self.valores({"ipv4": 4, "ipv6": 6}.__getitem__)
            return lambda p: (p.origen.version in v) != no
        raise self.error(f"{palabra!r}: este programa no conoce esa palabra; mirá en el README qué entiende")


class Filtro:
    def __init__(self, ruta, caso):
        lector = Lector(ruta, caso)
        self.cadenas, self.redes, self.puertos = lector.leer(), lector.redes, lector.puertos

    def pasa(self, p):
        """(pasa, quién tuvo la última palabra, regla)"""
        ultima = (True, "ninguna regla", None)
        for hook in ("prerouting", "forward" if p.sale else "input"):
            for c in self.cadenas:
                if c.hook != hook or c.familia not in ("inet", "ip" if p.origen.version == 4 else "ip6"):
                    continue
                r = c.decide(p)
                quien = f"{c.nombre}, " + (f"regla {r.numero}" if r else f"política {c.politica}")
                if (r.orden if r else c.politica) != "accept":
                    return False, quien, r
                if hook != "prerouting" or r:
                    ultima = (True, quien, r)
        return ultima


# ---------------------------------------------------------------- el camino entero

def camino(caso, conf, filtro, quien, origen, destino, proto, puerto):
    """(pasa, dónde se decidió, regla) de una conexión nueva."""
    if origen.version != destino.version:
        raise Error("el origen y el destino tienen que ser los dos de IPv4 o los dos de IPv6")
    entra = quien
    if quien in caso.peers:
        entra, clave = "wg0", caso.peers[quien][0]
        if clave not in conf:
            return False, f"el túnel: la clave de {quien} no está en la configuración", None
        if de_quien(conf, origen) != clave:
            return False, f"el túnel: {origen} no está en los AllowedIPs que le tocan a {quien}", None
    elif quien == "wg0" or quien not in caso.interfaces:
        raise Error(f"no conozco a {quien!r}: puede ser {', '.join([*caso.peers, *(i for i in caso.interfaces if i != 'wg0')])}")
    sale = "" if caso.es_router(destino) else caso.interfaz_de(destino)
    if sale == entra and sale != "wg0":
        raise Error(f"{destino} está del mismo lado por el que entra ({entra}): ese pedido no cruza el router")
    pasa, donde, regla = filtro.pasa(Paquete(entra, sale, proto, origen, destino, 41000, puerto, "", "new"))
    if pasa and sale == "wg0" and not de_quien(conf, destino):
        return False, f"el túnel: ningún peer tiene {destino} en sus AllowedIPs", regla
    return pasa, f"el filtro: {donde}", regla


def con_que(caso, conf="", filtro=""):
    return leer_conf(conf or caso.carpeta / "wg0.conf"), Filtro(filtro or caso.carpeta / "filtro.nft", caso)


def sale(nombre, destino, conf=""):
    caso = leer_caso(nombre)
    clave = de_quien(leer_conf(conf or caso.carpeta / "wg0.conf"), direccion(destino))
    print(f"va a {caso.nombre_clave(clave)}" if clave else "se descarta: ningún peer tiene esa dirección en sus AllowedIPs")
    return True


def entra(nombre, peer, origen, conf=""):
    caso = leer_caso(nombre)
    if peer not in caso.peers:
        raise Error(f"no conozco al peer {peer!r}: son {', '.join(caso.peers)}")
    tabla, clave = leer_conf(conf or caso.carpeta / "wg0.conf"), caso.peers[peer][0]
    if clave not in tabla:
        print(f"se descarta: la clave de {peer} no está en la configuración")
    elif de_quien(tabla, direccion(origen)) == clave:
        print("el túnel lo acepta. A dónde puede ir lo decide el filtro")
    else:
        print(f"se descarta: esa dirección no está en los AllowedIPs que le tocan a {peer}")
    return True


def conecta(nombre, quien, origen, destino, puerto, conf="", filtro=""):
    caso = leer_caso(nombre)
    if not puerto.isdigit() or not 0 < int(puerto) < 65536:
        raise Error(f"{puerto!r} no es un puerto")
    pasa, donde, regla = camino(caso, *con_que(caso, conf, filtro), quien, direccion(origen), direccion(destino), "tcp", int(puerto))
    print(f"{'pasa' if pasa else 'no pasa'} ({donde})")
    if regla:
        print(f"    {regla.texto}")
    return True


def probar(nombre, *resto):
    caso = leer_caso(nombre)
    sin = [r[4:] for r in resto if r.startswith("sin-")]
    if any(s not in caso.peers for s in sin):
        raise Error(f"después de «sin-» va el nombre de un peer: {', '.join(caso.peers)}")
    archivos = [r for r in resto if not r.startswith("sin-")]
    if len(archivos) not in (0, 2):
        raise Error("van los dos archivos, primero la configuración del túnel y después el filtro, o ninguno")
    conf, filtro = con_que(caso, *archivos)
    mal = total = 0
    for _, linea in lineas(caso.carpeta / "conexiones.txt"):
        espera, quien, origen, destino, proto, puerto, nota = linea.split(None, 6)
        espera = "no" if quien in sin else espera
        pasa, donde, _ = camino(caso, conf, filtro, quien, direccion(origen), direccion(destino), proto, int(puerto))
        bien = pasa == (espera == "si")
        total, mal = total + 1, mal + (not bien)
        print(f"{'bien' if bien else 'MAL '}  {total:2} {nota}: {'pasa' if pasa else 'no pasa'} ({donde})")
    print(f"\n{total - mal} de {total} como dice la tabla.")
    return mal == 0


# ---------------------------------------------------------------- comprobar el filtro
# Para no elegir ejemplos a gusto: de cada dirección y de cada puerto alcanza con un
# representante por grupo que las reglas, la tabla y el túnel no pueden distinguir.

def direcciones(caso, filtro, version):
    maximo = 32 if version == 4 else 128
    propias = [d[version].network for d in caso.interfaces.values() if version in d]
    fijas = [d[version] for _, d in [*caso.equipos.values(), *caso.peers.values()] if version in d]
    del_tunel = [r for redes in caso.conf.values() for r in redes if r.version == version]
    marcas = [*filtro.redes[version], *propias, *del_tunel, *(ipaddress.ip_network(e) for e in fijas)]
    tipo = type(ipaddress.ip_address("0.0.0.0" if version == 4 else "::"))
    candidatas = [*fijas, *(n.network_address + 0xEE for n in propias), tipo("198.51.100.9" if version == 4 else "2001:db8:ffff::9")]
    for r in marcas:
        candidatas += [r.network_address + 1] if r.prefixlen < maximo else []
        candidatas += [r.network_address, r.broadcast_address]
        candidatas += [tipo(n) for n in (int(r.network_address) - 1, int(r.broadcast_address) + 1) if 0 <= n < 2 ** maximo]
    vistas, sal = set(), []
    for ip in candidatas:
        if ip.is_multicast or ip.is_loopback or ip.is_unspecified or ip.is_link_local or caso.es_router(ip) or ip == tipo(2 ** maximo - 1):
            continue
        firma = tuple(ip in r for r in marcas)
        if firma not in vistas:
            vistas.add(firma)
            sal.append(ip)
    return sal


def puertos_de(filtro, extra):
    marcas = [*filtro.puertos, *((n, n) for n in extra)]
    candidatos = [*extra, 41000, 33] + [n for a, b in marcas for n in (a, b, a - 1, b + 1) if 0 < n < 65536]
    return list({tuple(a <= n <= b for a, b in marcas): n for n in reversed(candidatos)}.values())


def revisar_filtro(caso, conf, filtro, filas):
    """(lo necesario que no pasa, lo que pasa de más)"""
    falta, de_mas = [], {}
    for f in filas:
        for origen, destino in f.pares:
            quien = f.quien if f.quien in caso.peers else caso.interfaz_de(origen)
            pasa, donde, _ = camino(caso, conf, filtro, quien, origen, destino, f.proto, f.puerto)
            nombre = f"{f.nombre}, IPv{origen.version}, {f.quien} > {f.hacia}, {f.proto.upper()} {f.puerto}"
            if not pasa:
                falta.append(f"{nombre}: no pasa ({donde})")
                continue
            entra = "wg0" if quien in caso.peers else quien
            sale = "" if f.hacia == "router" else caso.interfaz_de(destino)
            ida = Paquete(entra, sale, f.proto, origen, destino, 41000, f.puerto, "", "established")
            vuelta = Paquete(sale, entra, f.proto, destino, origen, f.puerto, 41000, "", "established")
            aviso = vuelta._replace(proto="icmp" if origen.version == 4 else "icmpv6", porigen=0, pdestino=0,
                                    tipo="destination-unreachable", estado="related")
            for que, p in [("lo que sigue de la conexión", ida)] + ([("la respuesta", vuelta), ("un aviso de ICMP sobre esa conexión", aviso)] if sale else []):
                pasa, donde, _ = filtro.pasa(p)
                if not pasa:
                    falta.append(f"{nombre}: no pasa {que} (el filtro: {donde})")
                    break
    for entra in caso.interfaces:
        router = caso.interfaces[entra].get(6)
        if router and not all(filtro.pasa(Paquete(entra, "", "icmpv6", router.network.network_address + 0xEE, router.ip, 0, 0, t, "untracked"))[0]
                              for t in ("nd-neighbor-solicit", "nd-neighbor-advert")) and entra != "wg0":
            falta.append(f"IPv6, {entra}: el router no recibe los mensajes de vecinos")

    def pide(quien, p):
        return any(f.proto == p.proto and f.puerto == p.pdestino and any(
            (p.destino == d or f.hacia == "router" and caso.es_router(p.destino) and p.destino.version == d.version)
            and (p.origen == o or f.quien == "afuera") for o, d in f.pares)
            and (f.quien == quien or f.quien not in caso.peers and quien == ("afuera" if f.quien == "afuera" else caso.equipos[f.quien][0]))
            for f in filas)
    destinos_p = puertos_de(filtro, sorted({f.puerto for f in filas}))
    formas = [(pr, po, pd) for pr in ("tcp", "udp") for po in puertos_de(filtro, []) for pd in destinos_p] + [("otro", 0, 0)]
    for version in (4, 6):
        todas = direcciones(caso, filtro, version)
        propios = [d[version].ip for d in caso.interfaces.values() if version in d]
        for origen in todas:
            dueno = de_quien(caso.conf, origen)
            for entra in caso.interfaces:
                if entra == "wg0" and not dueno:
                    continue          # el túnel lo descarta antes de que el filtro lo vea
                quien = caso.nombre_clave(dueno) if entra == "wg0" else entra
                for destino in todas + propios:
                    sale = "" if destino in propios else caso.interfaz_de(destino)
                    if sale == entra and entra != "wg0" or destino == origen:
                        continue
                    for pr, po, pd in formas:
                        p = Paquete(entra, sale, pr, origen, destino, po, pd, "", "new")
                        pasa, donde, _ = filtro.pasa(p)
                        if pasa and not pide(quien, p):
                            como = f"con la clave de {quien}" if entra == "wg0" else f"entra por {entra}"
                            if entra != "wg0" and caso.interfaz_de(origen) == "wg0":
                                como += ", con una dirección del túnel que no vino por el túnel"
                            a = f"{pr.upper()} {pd}" if pr != "otro" else "otro protocolo"
                            de_mas.setdefault((donde, quien), f"IPv{version}, {como}: {caso.nombre_de(origen)} > {caso.nombre_de(destino)}, {a} ({donde})")
    return falta, list(de_mas.values())


def mostrar(titulo, problemas):
    print(f"{'MAL ' if problemas else 'bien'}  {titulo}")
    for t in problemas[:10]:
        print(f"      {t}")
    if len(problemas) > 10:
        print(f"      … y {len(problemas) - 10} más")
    return not problemas


def comprobar_filtro():
    caso = leer_caso("organillos")
    falta, de_mas = revisar_filtro(caso, caso.conf, Filtro(TRABAJO / "filtro.nft", caso), caso.filas)
    return all([mostrar("todo lo de la tabla pasa", falta), mostrar("no pasa nada que la tabla no pida", de_mas)])


def comprobar_baja():
    caso = leer_caso("organillos")
    conf, filtro = leer_conf(TRABAJO / "wg0.conf"), Filtro(TRABAJO / "filtro.nft", caso)
    filas = [f for f in caso.filas if f.quien != "bruno"]
    bruno = caso.peers["bruno"]
    quedo = [f"trabajo/wg0.conf todavía acepta la clave {bruno[0]}"] if bruno[0] in conf else []
    for ip in bruno[1].values():
        otro = de_quien(conf, ip)
        if otro and otro != bruno[0]:
            quedo.append(f"{ip}, que era de bruno, ahora le toca a {caso.nombre_clave(otro)}")
    cambio = []
    for nombre, (clave, _) in caso.peers.items():
        if nombre != "bruno" and set(conf.get(clave, [])) != set(caso.conf[clave]):
            cambio.append(f"{nombre}: cambió su clave o sus AllowedIPs" if clave in conf else f"{nombre}: falta su clave")
    cambio += [f"{caso.nombre_clave(c)} no estaba antes" for c in conf if c not in caso.conf]
    falta, de_mas = revisar_filtro(caso, conf, filtro, filas)
    return all([mostrar("la clave de bruno no entra, y nadie heredó su dirección", quedo),
                mostrar("irma y camioneta siguen como estaban", cambio + falta),
                mostrar("el filtro no guarda permisos para bruno ni de más", de_mas)])


def comprobar_paquetes():
    caso = leer_caso("organillos")
    mal, escrito = 0, {}
    for n, linea in lineas(TRABAJO / "paquetes.txt"):
        partes = re.fullmatch(r"(\w+)\s*=\s*(.*)", linea)
        if not partes:
            raise Error(f"trabajo/paquetes.txt, línea {n}: no se entiende {linea!r}")
        escrito[partes[1].lower()] = partes[2].strip().lower()
    for _, linea in lineas(caso.carpeta / "paquetes.txt"):
        letra, que, *datos = linea.split()
        ip = direccion(datos[-1])
        if que == "sale":
            clave = de_quien(caso.conf, ip)
            bien = {caso.nombre_clave(clave)} if clave else {"nadie", "nobody", "ninguno", "none", "no one"}
        else:
            bien = {"acepta", "accept", "accepts"} if de_quien(caso.conf, ip) == caso.peers[datos[0]][0] else {"descarta", "drop", "drops"}
        dicho = escrito.get(letra, "")
        problema = "" if dicho in bien else "falta tu respuesta" if not dicho else \
            f"«{dicho}» no es: buscá esa dirección en los AllowedIPs de cada [Peer]"
        mal += bool(problema)
        print(f"{'MAL ' if problema else 'bien'}  {letra}{': ' + problema if problema else ''}")
    return mal == 0


# ---------------------------------------------------------------- authorized_keys

SIN_VALOR = {"restrict", "port-forwarding", "no-port-forwarding", "pty", "no-pty", "agent-forwarding", "no-agent-forwarding",
             "x11-forwarding", "no-x11-forwarding", "user-rc", "no-user-rc", "no-touch-required", "verify-required"}
CON_VALOR = {"command", "permitopen", "permitlisten", "from", "environment", "expiry-time", "tunnel"}
TIPOS = ("ssh-", "ecdsa-", "sk-")


def leer_claves(ruta):
    """{comentario: {opción: [valores]}}, con «redirige» ya resuelto en el orden en que aparecen."""
    sal = {}
    for n, linea in enumerate(leer(ruta).splitlines(), 1):
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue

        def falla(texto):
            return Error(f"{ruta}, línea {n}: {texto}")
        opciones = {"redirige": True}
        if not linea.startswith(TIPOS):
            m = re.match(r'(?:"(?:\\.|[^"\\])*"|[^\s"])+', linea)
            if not m:
                raise falla("no se entiende el comienzo de la línea: ¿falta cerrar una comilla?")
            texto, linea = m[0], linea[m.end():].strip()
            partes = re.findall(r'((?:"(?:\\.|[^"\\])*"|[^",])+)(?:,|$)', texto)
            if ",".join(partes) != texto:
                raise falla("sobra o falta una coma entre las opciones, o hay una comilla sin cerrar")
            for parte in partes:
                nombre, igual, valor = parte.partition("=")
                nombre = nombre.lower()
                if nombre not in (CON_VALOR if igual else SIN_VALOR):
                    raise falla(f"{parte!r} no es una opción de authorized_keys: sshd rechazaría la clave entera")
                if igual and not re.fullmatch(r'"(?:\\.|[^"\\])*"', valor):
                    raise falla(f"el valor de {nombre} va entre comillas")
                opciones.setdefault(nombre, []).append(valor[1:-1])
                if nombre in ("restrict", "no-port-forwarding", "port-forwarding"):
                    opciones["redirige"] = nombre == "port-forwarding"
                if nombre == "permitopen" and not re.fullmatch(r"(\[[0-9a-fA-F:.]+\]|[^:\s\[\]]+):(\d+|\*)", valor[1:-1]):
                    raise falla(f"{parte}: va equipo:puerto, y una dirección IPv6 entre corchetes")
        campos = linea.split(None, 2)
        if len(campos) < 3 or not campos[0].startswith(TIPOS):
            raise falla("después de las opciones y un espacio van el tipo, la clave y el comentario")
        if campos[2] in sal:
            raise falla(f"hay dos líneas con el comentario {campos[2]!r}")
        sal[campos[2]] = {**opciones, "clave": campos[:2]}
    return sal


def deja(opciones, equipo, puerto):
    """Si con esa línea el servidor acepta un pedido de -L hacia equipo:puerto."""
    if not opciones["redirige"]:
        return False
    if "permitopen" not in opciones:
        return True
    for valor in opciones["permitopen"]:
        nombre, _, p = valor.rpartition(":")
        if nombre.strip("[]").lower() == equipo.lower() and p in ("*", str(puerto)):
            return True
    return False


def redirige(ruta, comentario, equipo, puerto):
    claves = leer_claves(ruta)
    if comentario not in claves:
        raise Error(f"no hay una línea con el comentario {comentario!r}: están {', '.join(claves)}")
    print("el servidor lo acepta" if deja(claves[comentario], equipo, puerto) else "el servidor lo rechaza")
    return True


def comprobar_ssh():
    caso, antes = leer_caso("organillos"), leer_claves(AQUI / "ssh" / "authorized_keys")
    claves = leer_claves(TRABAJO / "authorized_keys")
    bien = []
    otras = [] if {k: v for k, v in claves.items() if k != "fuelles"} == {k: v for k, v in antes.items() if k != "fuelles"} \
        else ["la otra línea cambió: esa no había que tocarla"]
    f = claves.get("fuelles")
    if not f or f["clave"] != antes["fuelles"]["clave"]:
        raise Error("falta la línea de fuelles, con su clave tal como estaba")
    dirs = caso.equipos["piezas"][1]
    llega = [n for n in ("piezas", *map(str, dirs.values())) if deja(f, n, 8080)]
    bien.append(mostrar("fuelles llega a piezas, TCP 8080", [] if llega else ["el servidor rechaza ese pedido"]))
    abre = []
    if f["redirige"] and "permitopen" not in f:
        abre.append("la línea no nombra destinos: el servidor acepta cualquiera")
    for valor in f.get("permitopen", []) if f["redirige"] else []:
        nombre, _, p = valor.rpartition(":")
        if p != "8080" or nombre.strip("[]").lower() not in ("piezas", *map(str, dirs.values())):
            abre.append(f"permitopen=\"{valor}\" permite algo que fuelles no necesita")
    bien.append(mostrar("fuelles no llega a ningún otro destino con -L", abre))
    bien.append(mostrar("con esa clave no se puede correr otro programa",
                        [] if f.get("command") and f["command"][0].strip() else ["sin command, quien tiene la clave puede correr lo que quiera en puente"]))
    bien.append(mostrar("la otra línea sigue igual", otras))
    if "restrict" not in f:
        print("nota  sin restrict quedan permitidos los otros reenvíos, como el del agente de claves")
    return all(bien)


def preparar():
    if TRABAJO.exists() and not (TRABAJO.is_dir() and not any(TRABAJO.iterdir())):      # una vacía no pierde nada
        raise Error("ya hay una carpeta trabajo/: si querés empezar de nuevo, cambiale el nombre")
    TRABAJO.mkdir(exist_ok=True)
    for origen, destino in (("organillos/respuestas-vacias.txt", "paquetes.txt"), ("organillos/filtro.nft", "filtro.nft"),
                            ("organillos/wg0.conf", "wg0.conf"), ("ssh/authorized_keys", "authorized_keys")):
        shutil.copyfile(AQUI / origen, TRABAJO / destino)
    print("Listo: en trabajo/ están paquetes.txt, filtro.nft, wg0.conf y authorized_keys.")
    return True


def principal(args):
    if args[:1] == ["comprobar"] and args[1:2] and len(args) == 2:
        orden = {"paquetes": comprobar_paquetes, "filtro": comprobar_filtro, "baja": comprobar_baja, "ssh": comprobar_ssh}.get(args[1])
        if orden:
            return orden()
    ordenes = {"sale": (sale, 2, 3), "entra": (entra, 3, 4), "conecta": (conecta, 5, 7), "probar": (probar, 1, 4),
               "redirige": (redirige, 4, 4), "preparar": (preparar, 0, 0)}
    orden, minimo, maximo = ordenes.get(args[0] if args else "", (None, 0, 0))
    if not orden or not minimo <= len(args) - 1 <= maximo:
        print(__doc__.strip(), file=sys.stderr if args else sys.stdout)
        return not args
    return orden(*args[1:])


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        sys.exit(0 if principal(sys.argv[1:]) else 1)
    except Error as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(2)
