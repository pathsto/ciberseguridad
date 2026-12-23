#!/usr/bin/env python3
"""Revisa las reglas de un filtro contra una tabla de permisos.

Calcula, no observa: no abre conexiones, no mira la red de la máquina ni usa nftables.

    revisar.py probar  CASO [REGLAS]                          la lista de conexiones de prueba
    revisar.py decide  CASO REGLAS ENTRA ORIGEN DESTINO PUERTO   qué regla decide una conexión TCP nueva
    revisar.py preparar                                       arma trabajo/ con lo que vas a completar
    revisar.py comprobar revision|reglas                      revisa lo que escribiste en trabajo/

CASO es una carpeta: veleria, criadero o hielo. Sin REGLAS, usa CASO/actual.nft.
"""
import datetime
import ipaddress
import itertools
import pathlib
import re
import sys
from collections import namedtuple
from dataclasses import dataclass, field

AQUI = pathlib.Path(__file__).resolve().parent
TRABAJO = pathlib.Path("trabajo")
HOY = datetime.date(2027, 3, 18)                     # el día de la revisión, en el caso
MAXIMO = 128                                         # bytes de un «comment» de nft
SERVICIOS = {"ssh": 22, "domain": 53, "http": 80, "https": 443, "http-alt": 8080}
VECINOS = {"nd-router-solicit", "nd-router-advert", "nd-neighbor-solicit", "nd-neighbor-advert"}
AVISOS = {"destination-unreachable", "packet-too-big", "time-exceeded", "parameter-problem"}
GRUPOS = {"mld-listener-query", "mld-listener-report", "mld-listener-done", "mld2-listener-report"}
ECOS = {"echo-request", "echo-reply"}
SOLO_IPV6 = VECINOS | GRUPOS | {"packet-too-big"}
ESTADOS = {"new", "established", "related", "invalid", "untracked"}
LOCAL6 = ipaddress.ip_network("fe80::/10")


class Error(Exception):
    pass


Paquete = namedtuple("Paquete", "entra sale proto origen destino porigen pdestino tipo estado")


def lineas(ruta):
    try:
        texto = pathlib.Path(ruta).read_text("utf-8-sig")
    except FileNotFoundError:
        raise Error(f"no encuentro {ruta}") from None
    for n, linea in enumerate(texto.splitlines(), 1):
        linea = linea.split("#")[0].strip()
        if linea:
            yield n, linea


# ---------------------------------------------------------------- el caso

@dataclass
class Fila:
    nombre: str
    entra: str
    origenes: dict        # versión -> redes de origen
    destinos: dict        # versión -> direcciones de destino
    proto: str
    puerto: int
    destino: str          # el nombre, para los mensajes


@dataclass
class Caso:
    interfaces: dict = field(default_factory=dict)     # nombre -> {versión: ip_interface}
    equipos: dict = field(default_factory=dict)        # nombre -> (interfaz, {versión: ip})
    filas: list = field(default_factory=list)

    def interfaz_de(self, ip):
        for nombre, dirs in self.interfaces.items():
            if ip in dirs[ip.version].network:
                return nombre
        return ""

    def es_router(self, ip):
        return ip in LOCAL6 if ip.version == 6 and ip.is_link_local else any(
            d[ip.version].ip == ip for d in self.interfaces.values())

    def nombre_de(self, ip):
        for nombre, (_, dirs) in self.equipos.items():
            if dirs.get(ip.version) == ip:
                return f"{nombre} ({ip})"
        return f"el router ({ip})" if self.es_router(ip) else str(ip)

    def pide(self, p):
        """La fila que permite este paquete nuevo, o None."""
        for f in self.filas:
            v = p.origen.version
            if (p.entra, p.proto, p.pdestino) == (f.entra, f.proto, f.puerto) and p.destino in f.destinos.get(v, ()) \
                    and any(p.origen in r for r in f.origenes.get(v, ())):
                return f
        return None


def leer_caso(nombre):
    carpeta = pathlib.Path(nombre)
    if not (carpeta / "red.txt").exists():
        carpeta = AQUI / nombre
    caso = Caso()
    for n, linea in lineas(carpeta / "red.txt"):
        que, nombre_, *resto = linea.split()
        if que == "interfaz":
            caso.interfaces[nombre_] = {ipaddress.ip_interface(t).version: ipaddress.ip_interface(t) for t in resto}
        else:
            caso.equipos[nombre_] = (resto[0], {ipaddress.ip_address(t).version: ipaddress.ip_address(t) for t in resto[1:]})
    for n, linea in lineas(carpeta / "permisos.txt"):
        nombre_, desde, hacia, proto, puerto, familias, *_ = [c.strip() for c in linea.split("|")]
        if desde in caso.interfaces:
            entra, origenes = desde, {v: [i.network] for v, i in caso.interfaces[desde].items()}
        else:
            entra, dirs = caso.equipos[desde]
            origenes = {v: [ipaddress.ip_network(ip)] for v, ip in dirs.items()}
        if hacia == "router":
            # Primero su dirección en esa red; las otras son del mismo equipo.
            destinos = {v: [i.ip] + [d[v].ip for d in caso.interfaces.values() if d[v] != i]
                        for v, i in caso.interfaces[entra].items()}
            destinos[6].append(ipaddress.ip_address("fe80::1"))
        else:
            destinos = {v: [ip] for v, ip in caso.equipos[hacia][1].items()}
        versiones = {int(f[-1]) for f in familias.split()}
        caso.filas.append(Fila(nombre_, entra, {v: o for v, o in origenes.items() if v in versiones},
                               {v: d for v, d in destinos.items() if v in versiones}, proto, int(puerto), hacia))
    return carpeta, caso


# ---------------------------------------------------------------- las reglas

@dataclass
class Regla:
    numero: int
    linea: int
    texto: str
    condiciones: list
    orden: str                 # accept, drop, reject o "" si solo cuenta o registra
    comentario: str = ""
    detalla: bool = False      # nombra una interfaz, una dirección o un puerto

    def coincide(self, p):
        for c in self.condiciones:
            if not c(p):
                return False
        return True


@dataclass
class Cadena:
    familia: str
    tabla: str
    nombre: str
    hook: str = ""
    prioridad: int = 0
    politica: str = "accept"
    reglas: list = field(default_factory=list)

    def mira(self, p):
        return self.familia == "inet" or (self.familia == "ip") == (p.origen.version == 4)

    def decide(self, p):
        for r in self.reglas:
            if r.orden and r.coincide(p):
                return r
        return None


class Lector:
    """Lee una parte chica de la sintaxis de nft. Lo que no conoce, lo rechaza."""

    def __init__(self, ruta, caso):
        self.ruta, self.caso, self.piezas = ruta, caso, []
        self.redes = {4: set(), 6: set()}
        self.puertos = set()
        try:
            texto = pathlib.Path(ruta).read_text("utf-8-sig")
        except FileNotFoundError:
            raise Error(f"no encuentro {ruta}") from None
        for n, linea in enumerate(texto.splitlines(), 1):
            for m in re.finditer(r'"[^"]*"|#.*|!=|==|[{};,]|[^\s{};,"#!=]+|\S', linea):
                if m[0].startswith("#"):
                    break
                self.piezas.append((m[0], n))
            self.piezas.append(("\n", n))
        self.i = 0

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
                # Como nft: si la cadena ya existe, sus reglas se agregan al final.
                nombre = self.tomar()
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
        self.tomar("type")
        self.tomar("filter")
        self.tomar("hook")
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
        inicio, condiciones, version, proto = self.i, [], "", ""
        orden, comentario, detalla, limite = "", "", False, False
        linea = self.piezas[self.i][1]
        while self.ver() not in ("\n", ";", "}", ""):
            palabra = self.tomar()
            if palabra == "comment":
                comentario = self.tomar().strip('"')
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
                    self.tomar()
                    self.tomar()
            elif palabra == "log":
                while self.ver() in ("prefix", "level", "flags"):
                    self.tomar()
                    self.tomar()
            elif palabra == "limit":
                limite = True
                self.tomar("rate")
                self.tomar()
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
                detalla = detalla or palabra not in ("ct", "meta", "icmp", "icmpv6")
                condiciones.append(self.condicion(palabra, c))
        if limite and orden:
            raise self.error("este programa entiende «limit» solo en una regla que registra, sin accept ni drop")
        texto = " ".join(p for p, _ in self.piezas[inicio:self.i] if p != "\n")
        texto = re.sub(r" comment \"[^\"]*\"$| counter( packets \d+ bytes \d+)?", "", texto).replace(" ,", ",")
        return Regla(len(c.reglas) + 1, linea, texto, condiciones, orden, comentario, detalla)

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
            conocidos = ECOS | AVISOS | SOLO_IPV6 if palabra == "icmpv6" else (ECOS | AVISOS) - SOLO_IPV6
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
        if palabra == "fib":
            for pieza in ("saddr", ".", "iif", "oif"):
                self.tomar(pieza)
            if self.ver() in ("eq", "=="):
                self.tomar()
            self.tomar("missing", "0")
            return lambda p: not p.origen.is_link_local and self.caso.interfaz_de(p.origen) != p.entra
        raise self.error(f"{palabra!r}: este programa no conoce esa palabra; mirá en el README qué entiende")


class Filtro:
    def __init__(self, ruta, caso):
        lector = Lector(ruta, caso)
        self.cadenas, self.redes, self.puertos, self.caso = lector.leer(), lector.redes, lector.puertos, caso

    def pasa(self, p):
        """(pasa, cadena, regla): quién tuvo la última palabra."""
        return self.resumen(self.decisiones(p))

    def decisiones(self, p):
        """Qué decide cada cadena que mira el paquete, en orden."""
        hook = "forward" if p.sale else "input"
        return [(c, c.decide(p)) for h in ("prerouting", hook) for c in self.cadenas if c.hook == h and c.mira(p)]

    @staticmethod
    def resumen(decisiones):
        ultima = (True, None, None)
        for c, r in decisiones:
            if (r.orden if r else c.politica) != "accept":
                return False, c, r
            if c.hook != "prerouting" or r:
                ultima = (True, c, r)
        return ultima

    # Para no elegir ejemplos a gusto: de cada dirección y de cada puerto alcanza con un
    # representante por grupo que las reglas y la tabla no pueden distinguir.
    def direcciones(self, version):
        caso = self.caso
        propias = [d[version].network for d in caso.interfaces.values()]
        equipos = [d[version] for _, d in caso.equipos.values() if version in d]
        marcas = list(self.redes[version]) + propias + [ipaddress.ip_network(e) for e in equipos]
        libres = [n.network_address + 0xEE for n in propias]
        otra = ipaddress.ip_address("198.51.100.9" if version == 4 else "2001:db8:ffff::9")
        candidatas = equipos + libres + [otra]
        for r in marcas:
            candidatas += [r.network_address, r.broadcast_address]
            tope = 2 ** r.max_prefixlen - 1
            for vecino in (int(r.network_address) - 1, int(r.broadcast_address) + 1):
                if 0 <= vecino <= tope:
                    candidatas.append(type(otra)(vecino))
        routers = {d[version].ip for d in caso.interfaces.values()}
        vistas, sal = set(), []
        for ip in candidatas:
            if ip.is_multicast or ip.is_loopback or ip.is_unspecified or ip.is_link_local or ip in routers \
                    or ip == ipaddress.ip_address("255.255.255.255"):
                continue
            firma = tuple(ip in r for r in marcas)
            if firma not in vistas:
                vistas.add(firma)
                sal.append(ip)
        return sal

    def puertos_de(self, extra):
        marcas = list(self.puertos) + [(n, n) for n in extra]
        candidatos = [n for n in extra] + [41000, 33]
        for a, b in marcas:
            candidatos += [n for n in (a, b, a - 1, b + 1) if 0 < n < 65536]
        vistas, sal = set(), []
        for n in candidatos:
            firma = tuple(a <= n <= b for a, b in marcas)
            if firma not in vistas:
                vistas.add(firma)
                sal.append(n)
        return sal

    def universo(self):
        """Un ejemplo de cada clase de paquete que las reglas o la tabla distinguen."""
        caso = self.caso
        destinos = self.puertos_de([f.puerto for f in caso.filas])
        origenes = self.puertos_de([])
        for version in (4, 6):
            todas = self.direcciones(version)
            icmp = "icmp" if version == 4 else "icmpv6"
            formas = [(pr, po, pd, "", e) for pr in ("tcp", "udp") for po in origenes for pd in destinos
                      for e in ("new", "established", "invalid")]
            avisos = sorted(AVISOS - (SOLO_IPV6 if version == 4 else set()))
            formas += [(icmp, 0, 0, "echo-request", "new"), (icmp, 0, 0, "echo-reply", "established")]
            formas += [(icmp, 0, 0, t, e) for t in avisos for e in ("related", "invalid")]
            formas += [("otro", 0, 0, "", "new"), ("otro", 0, 0, "", "established")]
            for entra, origen, destino in itertools.product(caso.interfaces, todas, todas):
                sale = caso.interfaz_de(destino)
                if sale and sale != entra:
                    for pr, po, pd, t, e in formas:
                        yield Paquete(entra, sale, pr, origen, destino, po, pd, t, e)
            for entra in caso.interfaces:
                propios = [d[version].ip for d in caso.interfaces.values()]
                if version == 6:
                    propios.append(ipaddress.ip_address("fe80::1"))
                locales = [ipaddress.ip_address("fe80::21")] if version == 6 else []
                for origen, destino in itertools.product(todas + locales, propios):
                    for pr, po, pd, t, e in formas:
                        yield Paquete(entra, "", pr, origen, destino, po, pd, t, e)


def describir(caso, p):
    puerto = f", {p.proto.upper()} {p.pdestino}" if p.proto in ("tcp", "udp") else ", otro protocolo" if p.proto == "otro" else f", {p.tipo}"
    if p.porigen and p.porigen != 41000:
        puerto += f" desde el puerto {p.porigen}"
    ajeno = "" if p.origen.is_link_local or caso.interfaz_de(p.origen) == p.entra else ", un origen imposible ahí"
    return f"IPv{p.origen.version}, entra por {p.entra}{ajeno}: {caso.nombre_de(p.origen)} > {caso.nombre_de(p.destino)}{puerto}"


def quien(cadena, regla):
    if cadena is None:
        return "ninguna regla"
    return f"{cadena.nombre}, " + (f"regla {regla.numero}" if regla else f"política {cadena.politica}")


# ---------------------------------------------------------------- órdenes

def nueva(caso, entra, origen, destino, proto, puerto):
    origen, destino = ipaddress.ip_address(origen), ipaddress.ip_address(destino)
    if entra not in caso.interfaces:
        raise Error(f"no hay una interfaz {entra!r}: son {', '.join(caso.interfaces)}")
    if origen.version != destino.version:
        raise Error("el origen y el destino tienen que ser los dos de IPv4 o los dos de IPv6")
    if caso.es_router(destino):
        sale = ""
    else:
        sale = caso.interfaz_de(destino)
        if not sale:
            raise Error(f"{destino} no es de ninguna de las redes del caso")
        if sale == entra:
            raise Error(f"{destino} está en la misma red por la que entra: ese pedido no cruza el router")
    return Paquete(entra, sale, proto, origen, destino, 41000, int(puerto), "", "new")


def probar(nombre, ruta=None):
    carpeta, caso = leer_caso(nombre)
    filtro = Filtro(ruta or carpeta / "actual.nft", caso)
    mal = total = 0
    for n, linea in lineas(carpeta / "conexiones.txt"):
        espera, entra, origen, destino, proto, puerto, nota = linea.split(None, 6)
        p = nueva(caso, entra, origen, destino, proto, puerto)
        pasa, cadena, regla = filtro.pasa(p)
        bien = pasa == (espera == "si")
        total, mal = total + 1, mal + (not bien)
        print(f"{'bien' if bien else 'MAL '}  {total:2} {nota}: {'pasa' if pasa else 'no pasa'} ({quien(cadena, regla)})")
    print(f"\n{total - mal} de {total} como dice la tabla.")
    return mal == 0


def decide(nombre, ruta, entra, origen, destino, puerto):
    _, caso = leer_caso(nombre)
    try:
        p = nueva(caso, entra, origen, destino, "tcp", puerto)
    except ValueError as error:
        raise Error(str(error)) from None
    pasa, cadena, regla = Filtro(ruta, caso).pasa(p)
    print(f"{'pasa' if pasa else 'no pasa'} ({quien(cadena, regla)})")
    if regla:
        print(f"    {regla.texto}")
    return True


def preparar():
    if TRABAJO.exists():
        raise Error("ya hay una carpeta trabajo/: si querés empezar de nuevo, cambiale el nombre")
    TRABAJO.mkdir()
    (TRABAJO / "revision.txt").write_text((AQUI / "veleria" / "revision-vacia.txt").read_text("utf-8"), "utf-8")
    (TRABAJO / "reglas.nft").write_text((AQUI / "veleria" / "actual.nft").read_text("utf-8"), "utf-8")
    print("Listo: completá trabajo/revision.txt y después trabajo/reglas.nft, que empieza como copia de la actual.")
    return True


def dictamen(caso, filtro):
    """Para cada regla de forward: tapada N, repetida N, amplia o sirve."""
    forward = next(c for c in filtro.cadenas if c.hook == "forward")
    antes = {r.numero: set() for r in forward.reglas}
    decidio, de_mas = set(), set()
    for p in filtro.universo():
        if not p.sale or not forward.mira(p):
            continue
        primera = forward.decide(p)
        if primera is None:
            continue
        decidio.add(primera.numero)
        if primera.orden == "accept" and p.estado == "new" and p.tipo not in ECOS and not caso.pide(p) \
                and caso.interfaz_de(p.origen) == p.entra:
            de_mas.add(primera.numero)
        for r in forward.reglas:
            if r.numero > primera.numero and r.numero not in decidio and r.coincide(p):
                antes[r.numero].add(primera.numero)
    ordenes = {r.numero: r.orden for r in forward.reglas}
    sal = {}
    for r in forward.reglas:
        if r.numero not in decidio and antes[r.numero]:
            # Las de estado (established, invalid) van antes de todas: no son las que la cubren.
            por = {n for n in antes[r.numero] if forward.reglas[n - 1].detalla}
            iguales = {ordenes[n] == "accept" for n in por} == {r.orden == "accept"}
            sal[r.numero] = ("repetida" if iguales else "tapada", por)
        else:
            sal[r.numero] = ("amplia" if r.numero in de_mas else "sirve", set())
    return sal


def comprobar_revision():
    carpeta, caso = leer_caso("veleria")
    correcto = dictamen(caso, Filtro(carpeta / "actual.nft", caso))
    escrito = {}
    for n, linea in lineas(TRABAJO / "revision.txt"):
        partes = re.fullmatch(r"(\d+)\s*=\s*(.*)", linea)
        if not partes:
            raise Error(f"trabajo/revision.txt, línea {n}: no se entiende {linea!r}")
        escrito[int(partes[1])] = partes[2].strip().lower()
    mal = 0
    for numero in range(3, len(correcto) + 1):
        que, por = correcto[numero]
        texto = escrito.get(numero, "")
        m = re.match(r"(tapada|repetida|amplia|sirve)\b\D*(\d*)", texto)
        if not texto:
            problema = "falta tu respuesta"
        elif not m:
            problema = "no se entiende: empezá con tapada, repetida, amplia o sirve"
        elif m[1] != que:
            problema = f"«{m[1]}» no es: buscá una conexión que lo muestre y fijate quién la decide"
        elif que in ("tapada", "repetida") and (not m[2] or int(m[2]) not in por):
            problema = f"es {que}, pero falta el número de la regla que decide antes" if not m[2] else \
                f"es {que}, pero la {m[2]} no es la que decide antes"
        else:
            problema = ""
        mal += bool(problema)
        print(f"{'MAL ' if problema else 'bien'}  regla {numero}{': ' + problema if problema else ''}")
    return mal == 0


def campos(comentario):
    sal = {}
    for parte in comentario.split(";"):
        clave, _, valor = parte.partition(":")
        clave = {"reason": "motivo", "owner": "dueño", "dueno": "dueño", "review": "revisar"}.get(
            clave.strip().lower(), clave.strip().lower())
        sal[clave] = valor.strip()
    return sal


def problemas_de_comentario(r):
    c, sal = campos(r.comentario), []
    if len(r.comentario.encode()) > MAXIMO:
        sal.append(f"el comentario tiene {len(r.comentario.encode())} bytes y entran {MAXIMO}")
    faltan = [k for k in ("motivo", "dueño", "revisar") if not c.get(k, "").strip("…. ")]
    if faltan:
        return sal + [f"falta {', '.join(faltan)}"]
    try:
        fecha = datetime.date.fromisoformat(c.get("revisar", ""))
        if not HOY < fecha <= HOY.replace(year=HOY.year + 1):
            sal.append(f"la fecha {fecha} no está entre el {HOY + datetime.timedelta(1)} y el {HOY.replace(year=HOY.year + 1)}")
    except ValueError:
        sal.append("la fecha va así: «revisar: AAAA-MM-DD»")
    return sal


def revisar_reglas(caso, filtro):
    """Lista de problemas: (clase, texto)."""
    sal, decidio, coincidio, de_mas = [], set(), set(), {}
    pendientes = [r for c in filtro.cadenas for r in c.reglas]
    for n, p in enumerate(filtro.universo(), 1):
        decisiones = filtro.decisiones(p)
        pasa, cadena, regla = filtro.resumen(decisiones)
        for c, r in decisiones:
            if r:
                decidio.add(id(r))
        for r in pendientes:
            if id(r) not in coincidio and r.coincide(p) and any(r in c.reglas for c, _ in decisiones):
                coincidio.add(id(r))
        if n % 5000 == 0:
            pendientes = [r for r in pendientes if id(r) not in decidio]
        if pasa and p.estado == "new" and p.tipo not in ECOS and not caso.pide(p):
            ajeno = not p.origen.is_link_local and caso.interfaz_de(p.origen) != p.entra
            de_mas.setdefault((quien(cadena, regla), ajeno), p)
    for f in caso.filas:
        for v in f.origenes:
            icmp = "icmp" if v == 4 else "icmpv6"
            red, destino = f.origenes[v][0], f.destinos[v][0]
            equipos = [d[v] for _, d in caso.equipos.values() if v in d and d[v] in red]
            for origen in equipos + ([red.network_address + 0xEE] if red.num_addresses > 1 else []):
                ida = nueva(caso, f.entra, origen, destino, f.proto, f.puerto)
                casos = [("no pasa el pedido", ida)]
                if ida.sale:
                    vuelta = Paquete(ida.sale, f.entra, f.proto, destino, origen, f.puerto, 41000, "", "established")
                    casos += [("no pasa lo que sigue de la conexión", ida._replace(estado="established")),
                              ("no vuelve la respuesta", vuelta),
                              ("no vuelve un aviso de ICMP sobre esa conexión", vuelta._replace(
                                  proto=icmp, porigen=0, pdestino=0, tipo="destination-unreachable", estado="related"))]
                else:
                    casos += [("no pasa lo que sigue de la conexión", ida._replace(estado="established"))]
                for que, p in casos:
                    pasa, cadena, regla = filtro.pasa(p)
                    if not pasa:
                        sal.append(("falta", f"{f.nombre}, IPv{v}, {caso.nombre_de(origen)} > {f.destino}: {que} ({quien(cadena, regla)})"))
                        break
                else:
                    continue
                break
    for entra, tipo in itertools.product(caso.interfaces, ("nd-neighbor-solicit", "nd-neighbor-advert")):
        for origen in ("fe80::21", str(caso.interfaces[entra][6].network.network_address + 0xEE)):
            p = Paquete(entra, "", "icmpv6", ipaddress.ip_address(origen), caso.interfaces[entra][6].ip, 0, 0, tipo, "untracked")
            if not filtro.pasa(p)[0]:
                sal.append(("falta", f"IPv6, {entra}: el router no recibe los mensajes de vecinos ({tipo})"))
                break
    for (quien_, _), p in de_mas.items():
        sal.append(("de más", f"{describir(caso, p)} ({quien_})"))
    for c in filtro.cadenas:
        for r in c.reglas:
            if r.orden and id(r) in coincidio and id(r) not in decidio:
                sal.append(("sobra", f"{c.nombre}, regla {r.numero}, línea {r.linea}: nunca decide, antes ya decidió otra"))
            if r.orden and r.detalla and '"lo"' not in r.texto:
                for problema in problemas_de_comentario(r):
                    sal.append(("comentario", f"{c.nombre}, regla {r.numero}, línea {r.linea}: {problema}"))
    return sal


def comprobar_reglas():
    _, caso = leer_caso("veleria")
    problemas = revisar_reglas(caso, Filtro(TRABAJO / "reglas.nft", caso))
    titulos = {"falta": "todo lo necesario pasa", "de más": "no pasa nada que ninguna fila pida",
               "sobra": "todas las reglas deciden algo", "comentario": "cada regla tiene motivo, dueño y fecha"}
    for clase, titulo in titulos.items():
        suyos = [t for c, t in problemas if c == clase]
        print(f"{'MAL ' if suyos else 'bien'}  {titulo}")
        for t in suyos[:12]:
            print(f"      {t}")
        if len(suyos) > 12:
            print(f"      … y {len(suyos) - 12} más")
    return not problemas


def principal(args):
    ordenes = {("probar", 1): probar, ("probar", 2): probar, ("decide", 6): decide, ("preparar", 0): preparar}
    if args[:1] == ["comprobar"] and args[1:] in (["revision"], ["reglas"]):
        return comprobar_revision() if args[1] == "revision" else comprobar_reglas()
    orden = ordenes.get((args[0] if args else "", len(args) - 1))
    if not orden:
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
