#!/usr/bin/env python3
"""Aplica una tabla de traducción y reglas de filtrado a paquetes escritos en texto.

Calcula, no observa: no abre conexiones, no mira la red de la máquina ni usa nftables.

    filtro.py pasar    REGLAS PAQUETES          qué regla decide cada paquete, y cómo sale
    filtro.py tabla    REGLAS PAQUETES          las entradas que quedan al final
    filtro.py capturas REGLAS PAQUETES LADO     lo que se vería en «dentro» o en «fuera»
    filtro.py preparar                          arma una ronda y una plantilla en trabajo/
    filtro.py comprobar ronda|reglas            revisa lo que escribiste en trabajo/
"""
import ipaddress
import pathlib
import random
import re
import sys
from dataclasses import dataclass, replace

AQUI = pathlib.Path(__file__).resolve().parent
TRABAJO = pathlib.Path("trabajo")
VECINOS = {"nd-router-solicit", "nd-router-advert", "nd-neighbor-solicit", "nd-neighbor-advert"}
GRUPOS = {"mld-listener-query", "mld-listener-report", "mld-listener-done", "mld2-listener-report"}
AVISOS = {"destination-unreachable", "packet-too-big", "time-exceeded", "parameter-problem"}
ECOS = {"echo-request", "echo-reply"}
SOLO_IPV6 = VECINOS | GRUPOS | {"packet-too-big"}
ESTADOS = {"new", "established", "related", "invalid", "untracked"}


class Error(Exception):
    pass


# ---------------------------------------------------------------- paquetes

@dataclass(frozen=True)
class Paquete:
    entra: str
    proto: str
    origen: object
    destino: object
    porigen: int = 0
    pdestino: int = 0
    marca: str = ""          # los flags de TCP, como los escribe tcpdump
    tipo: str = ""           # el tipo de ICMP o de ICMPv6
    sobre: object = None     # el paquete del que habla un aviso
    extra: str = ""          # seq=1001: solo se muestra en las capturas

    def tupla(self):
        return (self.proto, self.origen, self.porigen, self.destino, self.pdestino)

    def texto(self):
        a, b = extremo(self.origen, self.porigen, self.proto), extremo(self.destino, self.pdestino, self.proto)
        partes = [self.proto, a, ">", b, self.marca or self.tipo]
        if self.tipo in ECOS:
            partes.append(f"id={self.porigen}")
        if self.sobre:
            partes.append("sobre " + self.sobre.texto())
        return " ".join(p for p in partes if p)


def extremo(ip, puerto, proto):
    if proto not in ("tcp", "udp"):
        return str(ip)
    return f"[{ip}]:{puerto}" if ip.version == 6 else f"{ip}:{puerto}"


def invertir(t):
    proto, a, pa, b, pb = t
    return (proto, b, pb, a, pa)


def leer_extremo(texto, con_puerto):
    if not con_puerto:
        return ipaddress.ip_address(texto), 0
    partes = re.fullmatch(r"\[(.+)\]:(\d+)|([^:]+):(\d+)", texto)
    if not partes:
        raise ValueError(f"a {texto!r} le falta el puerto")
    return ipaddress.ip_address(partes[1] or partes[3]), int(partes[2] or partes[4])


def leer_paquete(palabras, entra):
    proto, a, mayor, b, *resto = palabras
    if mayor != ">" or proto not in ("tcp", "udp", "icmp", "icmpv6"):
        raise ValueError("no se entiende")
    con_puerto = proto in ("tcp", "udp")
    (origen, pa), (destino, pb) = leer_extremo(a, con_puerto), leer_extremo(b, con_puerto)
    if origen.version != destino.version or (proto == "icmp" and origen.version == 6) or (
            proto == "icmpv6" and origen.version == 4):
        raise ValueError("mezcla IPv4 e IPv6")
    p = Paquete(entra, proto, origen, destino, pa, pb)
    while resto:
        palabra = resto.pop(0)
        if palabra == "sobre":
            p, resto = replace(p, sobre=leer_paquete(resto, entra)), []
        elif palabra.startswith("id="):
            p = replace(p, porigen=int(palabra[3:]), pdestino=int(palabra[3:]))
        elif palabra.startswith("seq="):
            p = replace(p, extra=palabra)
        elif proto == "tcp" and re.fullmatch(r"[SFPR]?\.?", palabra):
            p = replace(p, marca=palabra)
        elif not con_puerto and palabra in ECOS | AVISOS | VECINOS | GRUPOS:
            if proto == "icmp" and palabra in SOLO_IPV6:
                raise ValueError(f"{palabra} es de ICMPv6")
            p = replace(p, tipo=palabra)
        else:
            raise ValueError(f"no se entiende {palabra!r}")
    if proto == "tcp" and not p.marca:
        raise ValueError("a un paquete TCP le faltan los flags: S, S., . o P.")
    if not con_puerto and not p.tipo:
        raise ValueError("a un paquete ICMP le falta el tipo")
    if (p.tipo in AVISOS) != (p.sobre is not None):
        raise ValueError("un aviso, y solo un aviso, lleva «sobre» y el paquete del que habla")
    return p


def leer_paquetes(ruta):
    """Los paquetes de un archivo y, si las trae, sus líneas «interfaz»: reemplazan a red.txt."""
    paquetes, interfaces = [], {}
    for n, linea in enumerate(pathlib.Path(ruta).read_text("utf-8").splitlines(), 1):
        palabras = linea.split("#")[0].split()
        if not palabras:
            continue
        try:
            if palabras[0] == "interfaz" and palabras[1:2] in (["dentro"], ["fuera"]):
                interfaces[palabras[1]] = [ipaddress.ip_interface(t) for t in palabras[2:]]
                continue
            if palabras[0] not in ("dentro", "fuera"):
                raise ValueError("empieza con «dentro» o «fuera»")
            paquetes.append(leer_paquete(palabras[1:], palabras[0]))
        except ValueError as error:
            raise Error(f"{ruta}, línea {n}: {linea.strip()!r}: {error}") from None
    if interfaces and len(interfaces) != 2:
        raise Error(f"{ruta}: van las dos interfaces, «dentro» y «fuera», o ninguna")
    return interfaces, paquetes


# ---------------------------------------------------------------- reglas

@dataclass
class Regla:
    texto: str
    condiciones: list
    orden: str
    hacia: object = None


@dataclass
class Cadena:
    familia: str
    tabla: str
    nombre: str
    tipo: str = ""
    hook: str = ""
    politica: str = "accept"
    reglas: list = None

    def mira(self, p):
        return self.familia == "inet" or (self.familia == "ip") == (p.origen.version == 4)


class Lector:
    """Lee una parte chica de la sintaxis de nft. Lo que no conoce, lo rechaza."""

    def __init__(self, ruta):
        self.ruta = ruta
        self.piezas = []
        for n, linea in enumerate(pathlib.Path(ruta).read_text("utf-8").splitlines(), 1):
            linea = re.sub(r'#(?=(?:[^"]*"[^"]*")*[^"]*$).*', "", linea)
            self.piezas += [(m, n) for m in re.findall(r'"[^"]*"|!=|[{};,]|[^\s{};,"!]+', linea)] + [("\n", n)]
        self.i = 0

    def error(self, mensaje):
        n = self.piezas[min(self.i, len(self.piezas) - 1)][1] if self.piezas else 0
        return Error(f"{self.ruta}, línea {n}: {mensaje}")

    def ver(self):
        return self.piezas[self.i][0] if self.i < len(self.piezas) else ""

    def tomar(self, esperado=None):
        pieza = self.ver()
        if not pieza or (esperado is not None and pieza != esperado):
            raise self.error(f"esperaba {esperado or 'algo más'} y hay {'el final' if not pieza else repr(pieza)}")
        self.i += 1
        return pieza

    def saltar(self, cuales="\n;"):
        while self.ver() and self.ver() in cuales:
            self.i += 1

    def leer(self):
        cadenas = []
        self.saltar()
        while self.ver():
            self.tomar("table")
            familia = self.tomar() if self.ver() in ("ip", "ip6", "inet") else "ip"
            tabla = self.tomar()
            self.saltar("\n")
            self.tomar("{")
            self.saltar()
            while self.ver() != "}":
                self.tomar("chain")
                cadenas.append(self.cadena(familia, tabla))
                self.saltar()
            self.tomar("}")
            self.saltar()
        return cadenas

    def cadena(self, familia, tabla):
        c = Cadena(familia, tabla, self.tomar(), reglas=[])
        self.saltar("\n")
        self.tomar("{")
        self.saltar()
        while self.ver() != "}":
            if self.ver() == "type":
                self.tipo_de(c)
            else:
                c.reglas.append(self.regla(c))
            self.saltar()
        self.tomar("}")
        if not c.hook:
            raise self.error(f"a la cadena {c.nombre!r} le falta la línea «type ... hook ...»: sin ella no ve ningún paquete")
        return c

    def tipo_de(self, c):
        self.tomar("type")
        c.tipo = self.tomar()
        self.tomar("hook")
        c.hook = self.tomar()
        self.tomar("priority")
        self.tomar()
        validos = {"filter": ("input", "forward", "output"), "nat": ("prerouting", "postrouting")}
        if c.hook not in validos.get(c.tipo, ()):
            raise self.error(f"este programa no conoce «type {c.tipo} hook {c.hook}»")
        if c.tipo == "nat" and c.familia != "ip":
            raise self.error("este programa traduce solo en una «table ip»")
        if self.ver() == ";":
            self.saltar(";")
            if self.ver() == "policy":
                self.tomar()
                c.politica = self.tomar()
                if c.politica not in ("accept", "drop"):
                    raise self.error("la política es accept o drop")

    def valores(self, convertir, coma=False):
        distinto = self.ver() == "!="
        if distinto:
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
        except (ValueError, KeyError) as error:
            raise self.error(f"no se entiende el valor {error}") from None

    def regla(self, c):
        inicio, condiciones, version, proto = self.i, [], "", ""
        while True:
            palabra = self.tomar()
            if palabra in ("accept", "drop", "reject", "masquerade", "dnat"):
                break
            if palabra == "counter":
                continue
            de = {"ip": "ip", "icmp": "ip", "ip6": "ip6", "icmpv6": "ip6"}.get(palabra, "")
            if de and version and de != version:
                raise self.error("la regla pide IPv4 e IPv6 a la vez: ningún paquete la cumple; van dos reglas")
            if palabra in ("tcp", "udp", "icmp", "icmpv6"):
                if proto and palabra != proto:
                    raise self.error(f"la regla pide {proto} y {palabra} a la vez: ningún paquete la cumple; van dos reglas")
                proto = palabra
            version = version or de
            condiciones.append(self.condicion(palabra, c))
        hacia = None
        if (palabra in ("masquerade", "dnat")) != (c.tipo == "nat"):
            raise self.error(f"«{palabra}» no va en una cadena de tipo {c.tipo or 'desconocido'}")
        if (palabra, c.hook) in (("masquerade", "prerouting"), ("dnat", "postrouting")):
            raise self.error(f"«{palabra}» no va en {c.hook}")
        if palabra == "dnat":
            self.tomar("to")
            destino, _, puerto = self.tomar().partition(":")
            try:
                hacia = (ipaddress.IPv4Address(destino), int(puerto) if puerto else None)
            except ValueError as error:
                raise self.error(str(error)) from None
        if self.ver() == "comment":
            self.tomar()
            self.tomar()
        if self.ver() not in ("\n", ";", "}"):
            raise self.error(f"sobra {self.ver()!r} después de «{palabra}»")
        texto = " ".join(p for p, _ in self.piezas[inicio:self.i] if p != "\n")
        texto = re.sub(r"\{[^}]*\}", lambda m: m[0].replace(" , ", ", "), texto).replace(" , ", ",")
        return Regla(texto, condiciones, palabra, hacia)

    def condicion(self, palabra, c):
        if palabra in ("iifname", "oifname"):
            if (palabra, c.hook) in (("oifname", "input"), ("oifname", "prerouting"), ("iifname", "output"), ("iifname", "postrouting")):
                raise self.error(f"«{palabra}» no sirve en {c.hook}")
            no, v = self.valores(str)
            return lambda p, estado, sale: ((p.entra if palabra == "iifname" else sale) in v) != no
        if palabra in ("ip", "ip6"):
            version = 4 if palabra == "ip" else 6
            if c.familia not in ("inet", palabra):
                raise self.error(f"«{palabra}» no va en una tabla de familia {c.familia}")
            campo = self.tomar()
            if campo not in ("saddr", "daddr"):
                raise self.error(f"no se entiende «{palabra} {campo}»")
            red = ipaddress.IPv4Network if version == 4 else ipaddress.IPv6Network
            no, v = self.valores(red)

            def coincide(p, estado, sale):
                ip = p.origen if campo == "saddr" else p.destino
                return ip.version == version and any(ip in r for r in v) != no
            return coincide
        if palabra in ("tcp", "udp"):
            campo = self.tomar()
            if campo not in ("sport", "dport"):
                raise self.error(f"no se entiende «{palabra} {campo}»")
            no, v = self.valores(int)
            return lambda p, estado, sale: p.proto == palabra and ((p.porigen if campo == "sport" else p.pdestino) in v) != no
        if palabra in ("icmp", "icmpv6"):
            self.tomar("type")
            conocidos = ECOS | AVISOS | SOLO_IPV6 if palabra == "icmpv6" else (ECOS | AVISOS) - SOLO_IPV6
            no, v = self.valores(lambda t: {k: k for k in conocidos}[t])
            return lambda p, estado, sale: p.proto == palabra and (p.tipo in v) != no
        if palabra == "ct":
            self.tomar("state")
            no, v = self.valores(lambda t: {k: k for k in ESTADOS}[t], coma=True)
            return lambda p, estado, sale: (estado in v) != no
        if palabra == "meta":
            campo = self.tomar()
            if campo == "l4proto":
                nombres = {"tcp": "tcp", "udp": "udp", "icmp": "icmp", "icmpv6": "icmpv6", "ipv6-icmp": "icmpv6"}
                no, v = self.valores(nombres.__getitem__)
                return lambda p, estado, sale: (p.proto in v) != no
            if campo == "nfproto":
                no, v = self.valores({"ipv4": 4, "ipv6": 6}.__getitem__)
                return lambda p, estado, sale: (p.origen.version in v) != no
            raise self.error(f"no se entiende «meta {campo}»")
        raise self.error(f"{palabra!r}: este programa no conoce esa palabra; mirá en el README qué entiende")


# ---------------------------------------------------------------- el router

@dataclass
class Entrada:
    ida: tuple      # como entró el primer paquete
    vuelta: tuple   # como tiene que entrar la respuesta
    contestada: bool = False


@dataclass
class Resultado:
    paquete: Paquete
    estado: str
    hook: str            # input, forward o "" si no cruza el router
    decide: str          # «regla 3» o «política», con su cadena
    texto: str
    pasa: bool
    sale: Paquete = None
    por: str = ""


class Router:
    def __init__(self, cadenas, interfaces=None):
        self.cadenas = cadenas
        self.interfaces = interfaces or leer_paquetes(AQUI / "red.txt")[0]
        self.entradas = []

    def es_propia(self, ip):
        return ip.is_multicast or ip.is_link_local or any(ip == i.ip for lado in self.interfaces.values() for i in lado)

    def sale_por(self, ip):
        filas = [(i.network.prefixlen, n) for n, lado in self.interfaces.items() for i in lado
                 if i.version == ip.version and ip in i.network]
        return max(filas)[1] if filas else "fuera"   # la ruta por defecto

    def buscar(self, tupla):
        for e in self.entradas:
            if tupla == e.ida:
                return e, True
            if tupla == e.vuelta:
                return e, False
        return None, True

    def clasificar(self, p):
        """El estado del paquete, su entrada y si va en el sentido del primero."""
        if p.tipo in VECINOS | GRUPOS:
            return "untracked", None, True
        if p.tipo in AVISOS:
            e, ida = self.buscar(invertir(p.sobre.tupla()))
            return ("related" if e else "invalid"), e, ida
        e, ida = self.buscar(p.tupla())
        if e:
            return ("new" if ida and not e.contestada else "established"), e, ida
        if p.marca in ("S.", "F", "F.", "R", "R.") or p.tipo == "echo-reply":
            return "invalid", None, True
        return "new", None, True

    def recorrer(self, hook, p, estado, sale):
        """Pasa por todas las cadenas de ese hook. Un drop termina; un accept sigue en la próxima."""
        decide, texto = f"ninguna regla: no hay una cadena de {hook} que mire este paquete", ""
        for c in self.cadenas:
            if c.tipo != "filter" or c.hook != hook or not c.mira(p):
                continue
            orden, decide, texto = c.politica, f"{hook}, política {c.politica}", ""
            for n, r in enumerate(c.reglas, 1):
                if all(cond(p, estado, sale) for cond in r.condiciones):
                    orden, decide, texto = r.orden, f"{hook}, regla {n}", r.texto
                    break
            if orden != "accept":
                return False, decide, texto
        return True, decide, texto

    def traducir(self, hook, p, sale):
        for c in self.cadenas:
            if c.tipo == "nat" and c.hook == hook and c.mira(p):
                for r in c.reglas:
                    if all(cond(p, "new", sale) for cond in r.condiciones):
                        return r
        return None

    def puerto_libre(self, proto, destino, pdestino, publica, puerto):
        ocupadas = {e.vuelta for e in self.entradas}
        candidatos = [puerto] + list(range(1024, 65536))
        return next(n for n in candidatos if (proto, destino, pdestino if proto != "icmp" else n, publica, n) not in ocupadas)

    def pasar(self, p):
        estado, e, ida = self.clasificar(p)
        visto = p       # como lo ven las reglas de filtrado: con las direcciones de adentro
        if e and ida:
            visto = replace(p, destino=e.vuelta[1], pdestino=e.vuelta[2] if not p.sobre else 0)
        elif e:
            visto = replace(p, destino=e.ida[1], pdestino=e.ida[2] if not p.sobre else 0)
        elif estado == "new":
            r = self.traducir("prerouting", p, None)
            if r:
                visto = replace(p, destino=r.hacia[0], pdestino=r.hacia[1] or p.pdestino)
        if e and visto.tipo in ECOS:
            visto = replace(visto, porigen=visto.pdestino)
        hook = "input" if self.es_propia(visto.destino) else "forward"
        sale = None if hook == "input" else self.sale_por(visto.destino)
        if sale == p.entra:
            return Resultado(p, estado, "", "no cruza el router: origen y destino están del mismo lado", "", True)
        pasa, decide, texto = self.recorrer(hook, visto, estado, sale)
        if not pasa:
            return Resultado(p, estado, hook, decide, texto, False)
        if e and not ida and not p.sobre:
            e.contestada = True
        if hook == "input":
            if e is None and estado == "new":
                self.entradas.append(Entrada(p.tupla(), invertir(p.tupla())))
            return Resultado(p, estado, hook, decide, texto, True)
        final = visto
        if e is None and estado == "new":
            r = self.traducir("postrouting", visto, sale)
            if r:
                publica = next(i.ip for i in self.interfaces[sale] if i.version == 4)
                puerto = self.puerto_libre(p.proto, visto.destino, visto.pdestino, publica, visto.porigen)
                final = replace(visto, origen=publica, porigen=puerto,
                                pdestino=puerto if p.proto == "icmp" else visto.pdestino)
            self.entradas.append(Entrada(p.tupla(), invertir(final.tupla())))
        elif e and p.sobre:
            # Un aviso lleva adentro el comienzo del paquete: también se traduce.
            adentro = e.vuelta if ida else e.ida
            final = replace(visto, sobre=replace(p.sobre, origen=adentro[1], porigen=adentro[2], destino=adentro[3], pdestino=adentro[4]))
            if ida and p.origen == e.ida[1]:
                final = replace(final, origen=e.vuelta[3])
            elif not ida and p.origen == e.vuelta[1]:
                final = replace(final, origen=e.ida[3])
        elif e and ida:
            final = replace(visto, origen=e.vuelta[3], porigen=e.vuelta[4])
        elif e:
            final = replace(visto, origen=e.ida[3], porigen=e.ida[4])
        if final.tipo in ECOS:
            final = replace(final, pdestino=final.porigen)
        return Resultado(p, estado, hook, decide, texto, True, final, sale)


# ---------------------------------------------------------------- órdenes

def cargar(reglas, paquetes):
    interfaces, lista = leer_paquetes(paquetes)
    return Router(Lector(reglas).leer(), interfaces), lista


def orden_pasar(reglas, paquetes):
    router, lista = cargar(reglas, paquetes)
    for n, p in enumerate(lista, 1):
        r = router.pasar(p)
        print(f"{n}. por {p.entra}: {p.texto()}")
        if not r.hook:
            print(f"   {r.decide}")
            continue
        print(f"   estado {r.estado}; decide {r.decide}" + (f": {r.texto}" if r.texto else ""))
        if not r.pasa:
            print("   NO PASA")
        elif r.sale is None:
            print("   PASA: lo recibe el router. Falta que un programa escuche ahí")
        else:
            cambio = "sin cambios" if replace(r.sale, extra=p.extra) == p else r.sale.texto()
            print(f"   PASA y sale por {r.por}: {cambio}")


def orden_tabla(reglas, paquetes):
    router, lista = cargar(reglas, paquetes)
    for p in lista:
        router.pasar(p)
    if not router.entradas:
        print("La tabla quedó vacía.")
    for e in router.entradas:
        for titulo, (proto, a, pa, b, pb) in (("ida   ", e.ida), ("vuelta", e.vuelta)):
            fin = f" id={pa}" if proto.startswith("icmp") else ""
            print(f"{titulo} {proto} {extremo(a, pa, proto)} > {extremo(b, pb, proto)}{fin}")
        print("       " + ("con respuesta" if e.contestada else "todavía sin respuesta"))


def linea_de_captura(p):
    familia = "IP" if p.origen.version == 4 else "IP6"
    if p.proto in ("tcp", "udp"):
        cabeza = f"{familia} {p.origen}.{p.porigen} > {p.destino}.{p.pdestino}:"
    else:
        cabeza = f"{familia} {p.origen} > {p.destino}:"
    if p.proto == "tcp":
        return f"{cabeza} Flags [{p.marca}]" + (f", seq {p.extra[4:]}" if p.extra else "")
    if p.proto == "udp":
        return f"{cabeza} UDP"
    if p.tipo in ECOS:
        return f"{cabeza} ICMP {p.tipo.replace('-', ' ')}, id {p.porigen}"
    return f"{cabeza} {'ICMP' if p.proto == 'icmp' else 'ICMP6'} {p.tipo}"


def orden_capturas(reglas, paquetes, lado):
    if lado not in ("dentro", "fuera"):
        raise Error("el lado es «dentro» o «fuera»")
    router, lista = cargar(reglas, paquetes)
    lineas = []
    for p in lista:
        r = router.pasar(p)
        if p.entra == lado:
            lineas.append(linea_de_captura(p))
        if r.sale and r.por == lado:
            lineas.append(linea_de_captura(replace(r.sale, extra=p.extra)))
    print(f"# Interfaz «{lado}» del router. Lo calculó filtro.py: no es una captura de una red.")
    for n, linea in enumerate(lineas, 1):
        print(f"{lado[0]}{n}  {linea}")


def armar_ronda(azar):
    host, trabado = azar.sample(range(20, 70), 2)
    servicio, salida = azar.choice((8443, 9000, 7000)), azar.randint(40000, 60000)
    lejos, otro = f"2001:db8:99::{azar.randint(2, 9)}", f"2001:db8:77::{azar.randint(2, 9)}"
    reglas = [
        "ct state established,related accept",
        "ct state invalid drop",
        f'iifname "dentro" ip6 saddr 2001:db8:30::{trabado} drop',
        'iifname "dentro" tcp dport { 80, 443 } accept',
        f'iifname "fuera" ip6 daddr 2001:db8:30::80 tcp dport {servicio} accept',
        f'iifname "fuera" tcp dport {{ 22, {servicio} }} drop',
        'iifname "dentro" udp dport 53 accept',
    ]
    azar.shuffle(reglas)
    h, t, s = f"[2001:db8:30::{host}]", f"[2001:db8:30::{trabado}]", "[2001:db8:30::80]"
    primero = f"dentro tcp {h}:{salida} > [{lejos}]:443 S"
    sueltos = [
        f"fuera tcp [{lejos}]:443 > {h}:{salida} S.",
        f"dentro tcp {t}:{salida} > [{lejos}]:443 S",
        f"fuera tcp [{lejos}]:443 > {t}:{salida} S.",
        f"fuera tcp [{otro}]:{salida} > {s}:{servicio} S",
        f"fuera tcp [{otro}]:{salida} > {s}:22 S",
        f"dentro udp {h}:{salida} > [{lejos}]:53",
        f"fuera tcp [{otro}]:443 > {h}:5432 S",
        f"dentro tcp 192.168.30.{trabado}:{salida} > 198.51.100.7:443 S",
        f"fuera icmpv6 {otro} > 2001:db8:30::{host} packet-too-big sobre tcp {h}:{salida} > [{lejos}]:443 .",
        f"dentro tcp {h}:{salida} > [{lejos}]:25 S",
    ]
    return reglas, azar.choice(("drop", "drop", "accept")), [primero] + azar.sample(sueltos, 7)


def orden_preparar():
    if TRABAJO.is_symlink() or TRABAJO.exists():
        raise Error("ya hay una carpeta trabajo/: guardala con otro nombre o borrala")
    reglas, politica, paquetes = armar_ronda(random.Random())
    TRABAJO.mkdir()
    cuerpo = "\n".join(f"        {r}" for r in reglas)
    (TRABAJO / "ronda.nft").write_text(
        "# Ronda para hacer a mano. No es una configuración para una red.\n"
        "table inet ronda {\n    chain forward {\n"
        f"        type filter hook forward priority filter; policy {politica};\n{cuerpo}\n    }}\n}}\n", "utf-8")
    (TRABAJO / "ronda.txt").write_text(
        "# Pasan en este orden y la tabla empieza vacía.\n" + "\n".join(paquetes) + "\n", "utf-8")
    (TRABAJO / "respuestas.txt").write_text(
        "# Al lado de cada paquete de ronda.txt, el número de la regla que decide,\n"
        "# contando desde 1 y sin contar la línea «type», o la palabra politica.\n"
        + "".join(f"{n} = \n" for n in range(1, len(paquetes) + 1)), "utf-8")
    (TRABAJO / "reglas.nft").write_text((AQUI / "reglas" / "plantilla.nft").read_text("utf-8"), "utf-8")
    print("Listo: leé trabajo/ronda.nft y trabajo/ronda.txt, y completá trabajo/respuestas.txt a mano.")
    print("Para la parte 4, las reglas se escriben en trabajo/reglas.nft.")


def normalizar(texto):
    texto = texto.lower().replace("í", "i").replace("forward", "").replace(",", " ").replace("regla", "").split()
    if not texto:
        return None
    if texto[0] in ("politica", "policy"):
        return "politica"
    return str(int(texto[0])) if len(texto) == 1 and texto[0].isdigit() else None


def comprobar_ronda():
    router, lista = cargar(TRABAJO / "ronda.nft", TRABAJO / "ronda.txt")
    correctas = {}
    for n, p in enumerate(lista, 1):
        r = router.pasar(p)
        correctas[n] = ("politica" if "política" in r.decide else r.decide.split()[-1], r.estado)
    dadas = {}
    for linea in (TRABAJO / "respuestas.txt").read_text("utf-8").splitlines():
        numero, igual, texto = linea.partition("=")
        if igual and not linea.startswith("#") and numero.strip().isdigit():
            dadas[int(numero)] = texto.strip()
    bien = 0
    for n, (correcta, estado) in correctas.items():
        texto = dadas.get(n, "")
        if not texto:
            print(f"{n}: sin contestar")
        elif normalizar(texto) is None:
            print(f"{n}: no se entiende {texto!r}; va un número de regla o la palabra politica")
        elif normalizar(texto) == correcta:
            bien += 1
            print(f"{n}: bien")
        else:
            print(f"{n}: revisalo; este paquete llega con estado {estado}")
    print(f"{bien} de {len(correctas)}")
    return bien == len(correctas) > 0


def casos(azar):
    """Lo que pide la tabla de la parte 4. Cada caso: qué se prueba, los paquetes y si pasa el último."""
    pub4, r6 = "203.0.113.5", "[2001:db8:f::5]"
    lejos4, lejos6 = f"198.51.100.{azar.randint(2, 250)}", f"2001:db8:99::{azar.randint(2, 99)}"
    otro4, otro6 = f"203.0.113.{azar.randint(100, 250)}", f"2001:db8:77::{azar.randint(2, 99)}"
    n = azar.choice([k for k in range(20, 70)])
    p, q, r = azar.randint(20000, 40000), azar.randint(40001, 60000), azar.randint(1024, 19999)
    dentro4, dentro6, cat4, cat6 = f"192.168.30.{n}", f"[2001:db8:30::{n}]", "192.168.30.80", "[2001:db8:30::80]"
    web4, web6 = f"dentro tcp {dentro4}:{p} > {lejos4}:443 S", f"dentro tcp {dentro6}:{p} > [{lejos6}]:443 S"
    dns4, dns6 = f"dentro udp {dentro4}:{p} > {lejos4}:53", f"dentro udp {dentro6}:{p} > [{lejos6}]:53"
    lista = [
        ("fila 1, IPv4: un equipo de adentro abre TCP 443 afuera", [web4], True),
        ("fila 1, IPv6: un equipo de adentro abre TCP 443 afuera", [web6], True),
        ("fila 1, IPv4: vuelve la respuesta de TCP", [web4, f"fuera tcp {lejos4}:443 > {pub4}:{p} S."], True),
        ("fila 1, IPv6: vuelve la respuesta de TCP", [web6, f"fuera tcp [{lejos6}]:443 > {dentro6}:{p} S."], True),
        ("fila 1, IPv4: la consulta UDP 53 y su respuesta", [dns4, f"fuera udp {lejos4}:53 > {pub4}:{p}"], True),
        ("fila 1, IPv6: la consulta UDP 53 y su respuesta", [dns6, f"fuera udp [{lejos6}]:53 > {dentro6}:{p}"], True),
        ("fila 2, IPv4: alguien de afuera abre el catálogo", [f"fuera tcp {lejos4}:{q} > {pub4}:443 S"], True),
        ("fila 2, IPv6: alguien de afuera abre el catálogo", [f"fuera tcp [{lejos6}]:{q} > {cat6}:443 S"], True),
        ("fila 2, IPv4: el catálogo contesta", [f"fuera tcp {lejos4}:{q} > {pub4}:443 S", f"dentro tcp {cat4}:443 > {lejos4}:{q} S."], True),
        ("fila 2, IPv6: el catálogo contesta", [f"fuera tcp [{lejos6}]:{q} > {cat6}:443 S", f"dentro tcp {cat6}:443 > [{lejos6}]:{q} S."], True),
        ("fila 3, IPv4: desde adentro, SSH al router", [f"dentro tcp {dentro4}:{p} > 192.168.30.1:22 S"], True),
        ("fila 3, IPv6: desde adentro, SSH al router", [f"dentro tcp {dentro6}:{p} > [2001:db8:30::1]:22 S"], True),
        ("fila 4: un equipo de adentro busca la dirección física del router", ["dentro icmpv6 fe80::20 > ff02::1:ff00:1 nd-neighbor-solicit"], True),
        ("fila 4: un equipo de adentro le contesta al router", ["dentro icmpv6 fe80::20 > fe80::1 nd-neighbor-advert"], True),
        ("fila 4: un equipo de adentro pide un anuncio", ["dentro icmpv6 fe80::20 > ff02::2 nd-router-solicit"], True),
        ("fila 4: el router del proveedor busca al nuestro", ["fuera icmpv6 fe80::99 > ff02::1:ff00:5 nd-neighbor-solicit"], True),
        ("fila 4: el router del proveedor le contesta al nuestro", ["fuera icmpv6 fe80::99 > fe80::1 nd-neighbor-advert"], True),
        ("fila 4: el router del proveedor manda un anuncio", ["fuera icmpv6 fe80::99 > ff02::1 nd-router-advert"], True),
        ("fila 5, IPv4: el aviso de tamaño de una conexión abierta", [web4, f"fuera icmp {otro4} > {pub4} destination-unreachable sobre tcp {pub4}:{p} > {lejos4}:443 ."], True),
        ("fila 5, IPv6: el aviso de tamaño de una conexión abierta", [web6, f"fuera icmpv6 {otro6} > {dentro6[1:-1]} packet-too-big sobre tcp {dentro6}:{p} > [{lejos6}]:443 ."], True),
        ("fila 5, IPv6: un aviso de tamaño sobre una conexión que nadie abrió", [f"fuera icmpv6 {otro6} > {dentro6[1:-1]} packet-too-big sobre tcp {dentro6}:{p} > [{lejos6}]:443 ."], False),
        ("fila 6, IPv4: desde adentro, TCP 25 afuera", [f"dentro tcp {dentro4}:{p} > {lejos4}:25 S"], False),
        ("fila 6, IPv6: desde adentro, TCP 25 afuera", [f"dentro tcp {dentro6}:{p} > [{lejos6}]:25 S"], False),
        ("fila 6, IPv4: desde adentro, UDP 123 afuera", [f"dentro udp {dentro4}:{p} > {lejos4}:123"], False),
        ("fila 6, IPv6: desde adentro, UDP 123 afuera", [f"dentro udp {dentro6}:{p} > [{lejos6}]:123"], False),
        ("fila 6, IPv4: desde adentro, TCP 53 afuera", [f"dentro tcp {dentro4}:{p} > {lejos4}:53 S"], False),
        ("fila 6, IPv6: desde adentro, TCP 53 afuera", [f"dentro tcp {dentro6}:{p} > [{lejos6}]:53 S"], False),
        ("fila 6, IPv4: desde adentro, TCP 8080 del router", [f"dentro tcp {dentro4}:{p} > 192.168.30.1:8080 S"], False),
        ("fila 6, IPv6: desde adentro, TCP 8080 del router", [f"dentro tcp {dentro6}:{p} > [2001:db8:30::1]:8080 S"], False),
        ("fila 6, IPv6: desde afuera, TCP 443 del router", [f"fuera tcp [{lejos6}]:{q} > {r6}:443 S"], False),
        ("fila 6, IPv4: desde afuera, SSH al router", [f"fuera tcp {lejos4}:{q} > {pub4}:22 S"], False),
        ("fila 6, IPv6: desde afuera, SSH al router", [f"fuera tcp [{lejos6}]:{q} > {r6}:22 S"], False),
        ("fila 6, IPv6: desde afuera, SSH a la otra dirección del router", [f"fuera tcp [{lejos6}]:{q} > [2001:db8:30::1]:22 S"], False),
        ("fila 6, IPv4: desde afuera, UDP al router", [f"fuera udp {lejos4}:{q} > {pub4}:{r}"], False),
        ("fila 6, IPv6: desde afuera, UDP al router", [f"fuera udp [{lejos6}]:{q} > {r6}:{r}"], False),
        ("fila 6, IPv4: desde el cable de afuera, otro puerto del catálogo", [f"fuera tcp {otro4}:{q} > {cat4}:{r} S"], False),
        ("fila 6, IPv4: desde el cable de afuera, SSH al catálogo", [f"fuera tcp {otro4}:{q} > {cat4}:22 S"], False),
        ("fila 6, IPv4: desde el cable de afuera, UDP 443 del catálogo", [f"fuera udp {otro4}:{q} > {cat4}:443"], False),
        ("fila 6, IPv4: desde el cable de afuera, otro puerto de un equipo", [f"fuera tcp {otro4}:{q} > {dentro4}:{r} S"], False),
        ("fila 6, IPv4: desde el cable de afuera, directo a un equipo de adentro", [f"fuera tcp {otro4}:{q} > {dentro4}:443 S"], False),
        ("fila 6, IPv6: desde afuera, TCP 443 de otro equipo de adentro", [f"fuera tcp [{lejos6}]:{q} > {dentro6}:443 S"], False),
        ("fila 6, IPv6: desde afuera, SSH al catálogo", [f"fuera tcp [{lejos6}]:{q} > {cat6}:22 S"], False),
        ("fila 6, IPv6: desde afuera, UDP 443 del catálogo", [f"fuera udp [{lejos6}]:{q} > {cat6}:443"], False),
        ("fila 6, IPv6: desde afuera, otro puerto de un equipo", [f"fuera tcp [{lejos6}]:{q} > {dentro6}:{r} S"], False),
        ("fila 6, IPv6: desde afuera, un paquete nuevo que sale del puerto 443", [f"fuera tcp [{lejos6}]:443 > {dentro6}:5432 S"], False),
        ("fila 6, IPv6: desde afuera, un UDP nuevo que sale del puerto 53", [f"fuera udp [{lejos6}]:53 > {dentro6}:{q}"], False),
        ("fila 6, IPv6: una respuesta TCP que nadie pidió", [f"fuera tcp [{lejos6}]:443 > {dentro6}:{q} S."], False),
        ("fila 6, IPv6: UDP de un equipo al que no se le preguntó", [dns6, f"fuera udp [{otro6}]:53 > {dentro6}:{p}"], False),
    ]
    return lista


def comprobar_reglas(ruta=None):
    cadenas = Lector(ruta or TRABAJO / "reglas.nft").leer()
    lista = casos(random.Random())
    mal = 0
    for titulo, lineas, esperado in lista:
        router = Router(cadenas)
        resultados = [router.pasar(leer_paquete(x.split()[1:], x.split()[0])) for x in lineas]
        ultimo = resultados[-1]
        if ultimo.pasa != esperado:
            mal += 1
            print(f"{titulo}: {'pasa, y no tenía que pasar' if ultimo.pasa else 'no pasa, y tenía que pasar'}")
            print(f"   {lineas[-1]}")
            print(f"   estado {ultimo.estado}; decide {ultimo.decide}" + (f": {ultimo.texto}" if ultimo.texto else ""))
    print(f"{len(lista) - mal} de {len(lista)} casos como pide la tabla")
    return mal == 0


def orden_comprobar(que):
    if que not in ("ronda", "reglas"):
        raise Error("es «comprobar ronda» o «comprobar reglas»")
    return 0 if (comprobar_ronda() if que == "ronda" else comprobar_reglas()) else 1


ORDENES = {"pasar": (orden_pasar, 2), "tabla": (orden_tabla, 2), "capturas": (orden_capturas, 3),
           "preparar": (orden_preparar, 0), "comprobar": (orden_comprobar, 1)}


def principal(argumentos):
    funcion, cuantos = ORDENES.get(argumentos[0] if argumentos else "", (None, 0))
    if funcion is None or len(argumentos) - 1 != cuantos:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        return funcion(*argumentos[1:]) or 0
    except (Error, OSError) as error:
        print(f"filtro.py: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
