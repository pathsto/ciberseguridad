#!/usr/bin/env python3
"""Compara una tabla de «qué puede hablar con qué» con las reglas de un router.

Calcula, no observa: no abre conexiones, no mira la red de la máquina ni usa nftables.

    red.py filas    RED TABLA                                     cuántas pruebas pide la tabla
    red.py revisar  RED TABLA REGLAS                              qué filas no se cumplen y qué pasa de más
    red.py probar   RED REGLAS DESDE HACIA PROTOCOLO PUERTO IPVN  qué ve quien hace el pedido
    red.py mirar    RED REGLAS DESDE HACIA PROTOCOLO PUERTO IPVN  qué se ve en las dos interfaces
    red.py decide   RED REGLAS DESDE HACIA PROTOCOLO PUERTO IPVN  qué regla decidió el pedido
    red.py preparar                                               arma trabajo/ con las plantillas
    red.py comprobar tabla|reglas                                 revisa lo que escribiste en trabajo/

En lugar de REGLAS, un guion solo ( - ) es el router sin ningún filtro.
"""
import ipaddress
import pathlib
import re
import sys
from collections import namedtuple
from dataclasses import dataclass, field

AQUI = pathlib.Path(__file__).resolve().parent
TRABAJO = pathlib.Path("trabajo")
VECINOS = {"nd-router-solicit", "nd-router-advert", "nd-neighbor-solicit", "nd-neighbor-advert"}
AVISOS = {"destination-unreachable", "packet-too-big", "time-exceeded", "parameter-problem"}
TIPOS4 = {"echo-request", "echo-reply", "destination-unreachable", "time-exceeded", "parameter-problem"}
TIPOS6 = {"echo-request", "echo-reply", "mld-listener-query", "mld-listener-report", "mld-listener-done",
          "mld2-listener-report"} | AVISOS | VECINOS
ESTADOS = {"new", "established", "related", "invalid", "untracked"}
# Los puertos con los que Linux empieza una conexión, si nadie los cambió.
PROPIOS = range(32768, 61000)
OTRO_ICMP = "otro mensaje de ICMP"


class Error(Exception):
    pass


Paquete = namedtuple("Paquete", "entra sale proto origen destino porigen pdestino tipo estado")


def lineas(ruta):
    for n, linea in enumerate(pathlib.Path(ruta).read_text("utf-8-sig").splitlines(), 1):
        if linea.split("#")[0].strip():
            yield n, linea


# ---------------------------------------------------------------- la red

@dataclass
class Equipo:
    nombre: str
    red: str
    ip: dict                                    # versión -> dirección
    sin_router: set = field(default_factory=set)


@dataclass
class Red:
    interfaces: dict = field(default_factory=dict)      # nombre -> versión -> dirección/prefijo del router
    equipos: dict = field(default_factory=dict)
    escucha: set = field(default_factory=set)           # (equipo, protocolo, puerto, versión)
    no_reenvia: set = field(default_factory=set)

    def red_de(self, ip):
        for nombre, lado in self.interfaces.items():
            if ip.version in lado and ip in lado[ip.version].network:
                return nombre
        return None

    def es_router(self, ip):
        return any(ip == lado[ip.version].ip for lado in self.interfaces.values() if ip.version in lado)

    def nombre_de(self, ip):
        if self.es_router(ip):
            return "router"
        for e in self.equipos.values():
            if e.ip.get(ip.version) == ip:
                return e.nombre
        return f"otra dirección de {self.red_de(ip)}"


def version_de(texto):
    if texto not in ("ipv4", "ipv6"):
        raise ValueError(f"va ipv4 o ipv6, y dice {texto!r}")
    return int(texto[3])


def leer_red(ruta):
    red = Red()
    for n, linea in lineas(ruta):
        que, *p = linea.split("#")[0].split()
        try:
            if que == "interfaz":
                red.interfaces[p[0]] = {i.version: i for i in map(ipaddress.ip_interface, p[1:])}
            elif que == "equipo":
                nombre, lado, *resto = p
                e = Equipo(nombre, lado, {})
                for r in resto:
                    if r.startswith("sin-router-"):
                        e.sin_router.add(version_de(r[11:]))
                    else:
                        ip = ipaddress.ip_address(r)
                        if red.red_de(ip) != lado:
                            raise ValueError(f"{ip} no es de la red {lado!r}")
                        e.ip[ip.version] = ip
                red.equipos[nombre] = e
            elif que == "escucha":
                nombre, proto, donde = p
                direccion, _, puerto = donde.rpartition(":")
                versiones = {"*": (4, 6), "0.0.0.0": (4,), "[::]": (6,)}[direccion]
                if proto not in ("tcp", "udp") or (nombre != "router" and nombre not in red.equipos):
                    raise ValueError("no se entiende")
                red.escucha |= {(nombre, proto, int(puerto), v) for v in versiones}
            elif que == "router" and p[:1] == ["no-reenvia"]:
                red.no_reenvia.add(version_de(p[1]))
            else:
                raise ValueError("no se entiende")
        except (ValueError, KeyError, IndexError) as error:
            raise Error(f"{ruta}, línea {n}: {linea.strip()!r}: {error}") from None
    if len(red.interfaces) < 2:
        raise Error(f"{ruta}: hacen falta dos interfaces o más")
    return red


# ---------------------------------------------------------------- la tabla

Fila = namedtuple("Fila", "n origen destino protos puerto versiones pasa porque")


def leer_tabla(ruta, red):
    filas, problemas = [], []
    for n, linea in lineas(ruta):
        partes = [p.strip() for p in linea.split("|")]
        if len(partes) != 8:
            raise Error(f"{ruta}, línea {n}: van ocho columnas separadas con «|», y hay {len(partes)}")
        numero, origen, destino, protos, puerto, versiones, pasa, porque = partes
        try:
            if not numero.isdigit() or any(f.n == int(numero) for f in filas):
                raise ValueError("cada fila lleva un número, y no se repite")
            if origen not in red.interfaces and origen not in red.equipos:
                raise ValueError(f"no conozco el origen {origen!r}")
            if destino != "router" and destino not in red.interfaces and destino not in red.equipos:
                raise ValueError(f"no conozco el destino {destino!r}")
            protos = protos.replace(",", " ").split()
            if protos in (["ping"], ["vecinos"]):
                if puerto != "-":
                    raise ValueError(f"{protos[0]!r} no lleva puerto: va un guion")
                puerto = 0
            elif protos and set(protos) <= {"tcp", "udp"}:
                puerto = int(puerto) if puerto.isdigit() else 0
                if not 0 < puerto < 65536:
                    raise ValueError("va un número de puerto, uno por fila")
            else:
                raise ValueError("el protocolo es tcp, udp, los dos («udp tcp»), ping o vecinos")
            versiones = sorted({version_de(v) for v in versiones.replace(",", " ").lower().split()})
            if not versiones:
                raise ValueError("falta si es por ipv4, por ipv6 o por los dos")
            pasa = {"si": True, "sí": True, "no": False}[pasa.lower()]
            if protos == ["vecinos"] and (versiones != [6] or destino != "router" or not pasa or origen not in red.interfaces):
                raise ValueError("los mensajes de vecinos van de una red al router, por ipv6, y tienen que pasar")
        except KeyError:
            raise Error(f"{ruta}, línea {n}: en «¿pasa?» va si o no") from None
        except ValueError as error:
            raise Error(f"{ruta}, línea {n}: {error}") from None
        f = Fila(int(numero), origen, destino, tuple(protos), puerto, versiones, pasa, porque)
        if not porque:
            problemas.append(f"fila {f.n}: falta el porqué")
        if lado(red, origen) == lado(red, destino):
            problemas.append(f"fila {f.n}: origen y destino están en la misma red; no cruza el router y ninguna regla de acá la decide")
        filas.append(f)
    if not filas:
        raise Error(f"{ruta}: la tabla está vacía")
    for i, f in enumerate(filas):
        for g in filas[i + 1:]:
            if f.pasa != g.pasa and expandir(red, f) & expandir(red, g):
                problemas.append(f"filas {f.n} y {g.n}: dicen lo contrario sobre un mismo pedido")
    return filas, problemas


def lado(red, nombre):
    return red.equipos[nombre].red if nombre in red.equipos else nombre


def miembros(red, nombre):
    """Un equipo, o todos los de una red y además «cualquier otro» de esa red."""
    if nombre in red.interfaces:
        return {e.nombre for e in red.equipos.values() if e.red == nombre} | {f"otro de {nombre}"}
    return {nombre}


def expandir(red, f):
    return {(o, d, p, f.puerto, v) for o in miembros(red, f.origen) for d in miembros(red, f.destino)
            for p in f.protos for v in f.versiones}


# ---------------------------------------------------------------- las reglas

@dataclass
class Regla:
    texto: str
    condiciones: list
    orden: str


@dataclass
class Cadena:
    familia: str
    nombre: str
    hook: str = ""
    politica: str = "accept"
    reglas: list = field(default_factory=list)


class Lector:
    """Lee una parte chica de la sintaxis de nft. Lo que no conoce, lo rechaza."""

    def __init__(self, ruta):
        self.ruta, self.piezas, self.i = ruta, [], 0
        for n, linea in enumerate(pathlib.Path(ruta).read_text("utf-8-sig").splitlines(), 1):
            linea = re.sub(r'#(?=(?:[^"]*"[^"]*")*[^"]*$).*', "", linea)
            self.piezas += [(m, n) for m in re.findall(r'"[^"]*"|!=|[{};,]|[^\s{};,"!]+', linea)] + [("\n", n)]

    def error(self, mensaje):
        n = self.piezas[max(0, min(self.i, len(self.piezas)) - 1)][1] if self.piezas else 0
        return Error(f"{self.ruta}, línea {n}: {mensaje}")

    def ver(self):
        return self.piezas[self.i][0] if self.i < len(self.piezas) else ""

    def tomar(self, esperado=None):
        pieza = self.ver()
        self.i += 1
        if not pieza or (esperado is not None and pieza != esperado):
            hay = "el final" if not pieza else "el fin de la línea" if pieza == "\n" else repr(pieza)
            raise self.error(f"esperaba {esperado or 'algo más'} y hay {hay}")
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
            self.tomar()
            self.saltar("\n")
            self.tomar("{")
            self.saltar()
            while self.ver() != "}":
                self.tomar("chain")
                cadenas.append(self.cadena(familia))
                self.saltar()
            self.tomar("}")
            self.saltar()
        return cadenas

    def cadena(self, familia):
        c = Cadena(familia, self.tomar())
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
        self.tomar("filter")
        self.tomar("hook")
        c.hook = self.tomar()
        if c.hook not in ("input", "forward", "output"):
            raise self.error(f"este programa no conoce «hook {c.hook}»")
        self.tomar("priority")
        self.tomar()
        self.tomar(";")
        if self.ver() == "policy":
            self.tomar()
            c.politica = self.tomar()
            if c.politica not in ("accept", "drop"):
                raise self.error("la política es accept o drop")
            self.tomar(";")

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
        inicio, condiciones = self.i, []
        while True:
            palabra = self.tomar()
            if palabra in ("accept", "drop", "reject"):
                break
            if palabra != "counter":
                condiciones.append(self.condicion(palabra, c))
        if self.ver() == "comment":
            self.tomar()
            self.tomar()
        if self.ver() not in ("\n", ";", "}"):
            raise self.error(f"sobra {self.ver()!r} después de «{palabra}»")
        texto = " ".join(p for p, _ in self.piezas[inicio:self.i] if p != "\n").replace(" , ", ", ")
        return Regla(texto, condiciones, palabra)

    def condicion(self, palabra, c):
        """Una condición: qué campo mira, si es «distinto de» y con qué valores se compara."""
        if palabra in ("iifname", "oifname"):
            if (palabra, c.hook) in (("oifname", "input"), ("iifname", "output")):
                raise self.error(f"«{palabra}» no sirve en {c.hook}")
            return (palabra, *self.valores(str))
        if palabra in ("ip", "ip6"):
            if c.familia not in ("inet", palabra):
                raise self.error(f"«{palabra}» no va en una tabla de familia {c.familia}")
            campo = self.tomar()
            if campo not in ("saddr", "daddr"):
                raise self.error(f"no se entiende «{palabra} {campo}»")
            return (f"{palabra} {campo}", *self.valores(ipaddress.IPv4Network if palabra == "ip" else ipaddress.IPv6Network))
        if palabra in ("tcp", "udp", "th"):
            campo = self.tomar()
            if campo not in ("sport", "dport"):
                raise self.error(f"no se entiende «{palabra} {campo}»")
            return (f"{palabra} {campo}", *self.valores(puertos))
        if palabra in ("icmp", "icmpv6"):
            self.tomar("type")
            conocidos = TIPOS4 if palabra == "icmp" else TIPOS6
            return (palabra, *self.valores(lambda t: {k: k for k in conocidos}[t]))
        if palabra == "ct":
            self.tomar("state")
            return ("ct", *self.valores(lambda t: {k: k for k in ESTADOS}[t], coma=True))
        if palabra == "meta":
            campo = self.tomar()
            if campo == "l4proto":
                nombres = {"tcp": "tcp", "udp": "udp", "icmp": "icmp", "icmpv6": "icmpv6", "ipv6-icmp": "icmpv6"}
                return ("l4proto", *self.valores(nombres.__getitem__))
            if campo == "nfproto":
                return ("nfproto", *self.valores({"ipv4": 4, "ipv6": 6}.__getitem__))
            raise self.error(f"no se entiende «meta {campo}»")
        if palabra == "\n":
            raise self.error("la regla termina sin una orden: accept, drop o reject")
        raise self.error(f"{palabra!r}: este programa no conoce esa palabra; mirá en el README qué entiende")


def puertos(texto):
    a, _, b = texto.partition("-")
    if not 0 <= int(a) <= int(b or a) < 65536:
        raise ValueError(texto)
    return int(a), int(b or a)


def cumple(condicion, p):
    campo, no, valores = condicion
    if campo == "iifname":
        return (p.entra in valores) != no
    if campo == "oifname":
        return (p.sale in valores) != no
    if campo == "ct":
        return (p.estado in valores) != no
    if campo == "l4proto":
        return (p.proto in valores) != no
    if campo == "nfproto":
        return (p.origen.version in valores) != no
    if campo in ("icmp", "icmpv6"):
        return p.proto == campo and (p.tipo in valores) != no
    clase, que = campo.split()
    if clase in ("ip", "ip6"):
        ip = p.origen if que == "saddr" else p.destino
        return ip.version == (4 if clase == "ip" else 6) and any(ip in v for v in valores) != no
    puerto = p.porigen if que == "sport" else p.pdestino
    return p.proto in (("tcp", "udp") if clase == "th" else (clase,)) and any(a <= puerto <= b for a, b in valores) != no


class Reglas(list):
    """Las cadenas, y una memoria de qué reglas pueden coincidir con cada clase de paquete."""

    def __init__(self, cadenas=()):
        super().__init__(cadenas)
        self.memoria = {}
        self.vecinos = {}

    def candidatas(self, p):
        clave = (p.entra, p.sale, p.proto, p.origen.version, p.tipo, p.estado)
        if clave not in self.memoria:
            hook = "forward" if p.sale else "input"
            self.memoria[clave] = [
                (c, [(n, r, [x for x in r.condiciones if x[0] not in FIJOS]) for n, r in enumerate(c.reglas, 1)
                     if all(cumple(x, p) for x in r.condiciones if x[0] in FIJOS)])
                for c in self if c.hook == hook and c.familia in ("inet", "ip" if p.origen.version == 4 else "ip6")]
        return self.memoria[clave]

    def puede_pasar(self, p):
        """Falso si, con cualquier dirección y puerto, alguna cadena termina en su política drop."""
        return all(c.politica == "accept" or any(r.orden == "accept" for _, r, _ in reglas) for c, reglas in self.candidatas(p))


# Lo que no depende de las direcciones ni de los puertos.
FIJOS = {"iifname", "oifname", "ct", "l4proto", "nfproto", "icmp", "icmpv6"}


def recorrer(cadenas, p):
    """La orden final y quién la dio. Un drop termina; un accept sigue en la próxima cadena."""
    hook = "forward" if p.sale else "input"
    orden, decide = "accept", None
    for c, reglas in cadenas.candidatas(p):
        orden, decide = c.politica, (hook, c, 0, None)
        for n, r, condiciones in reglas:
            if all(cumple(x, p) for x in condiciones):
                orden, decide = r.orden, (hook, c, n, r)
                break
        if orden != "accept":
            break
    return orden, decide or (hook, None, 0, None)


def contar(decide):
    hook, c, n, r = decide
    if c is None:
        return f"ninguna regla: no hay una cadena de {hook} que mire este paquete"
    return f"{hook}, regla {n}: {r.texto}" if r else f"{hook}, política {c.politica}"


def pasa(cadenas, p):
    return recorrer(cadenas, p)[0] == "accept"


def leer_reglas(ruta):
    return Reglas() if ruta == "-" else Reglas(Lector(ruta).leer())


GRUPO_VECINOS = ipaddress.ip_network("ff02::1:ff00:0/104")      # solicited-node multicast
LINK_LOCAL = ipaddress.ip_network("fe80::/64")


def hay_vecinos(red, cadenas, interfaz):
    """Si el router acepta por esa interfaz las preguntas y las respuestas de los vecinos.

    Un equipo pregunta y contesta con su dirección link-local o con una global, y la pregunta
    va a un grupo multicast o directo al router. Si se corta una de esas formas, no alcanza.
    """
    clave = (id(red), interfaz)
    if clave not in cadenas.vecinos:
        otros, router = [ipaddress.ip_address("fe80::20")], [ipaddress.ip_address("fe80::1")]
        if 6 in red.interfaces[interfaz]:
            router.append(red.interfaces[interfaz][6].ip)
            otros += [e.ip[6] for e in red.equipos.values() if e.red == interfaz and 6 in e.ip]
            otros.append(red.interfaces[interfaz][6].network[0xfffe])     # un equipo que no está en el plano
        grupos = [ipaddress.IPv6Address(int(GRUPO_VECINOS[0]) + (int(ip) & 0xffffff)) for ip in router]
        cadenas.vecinos[clave] = all(
            pasa(cadenas, Paquete(interfaz, None, "icmpv6", o, d, 0, 0, tipo, "untracked"))
            for tipo, destinos in (("nd-neighbor-solicit", router + grupos), ("nd-neighbor-advert", router))
            for o in otros for d in destinos)
    return cadenas.vecinos[clave]


# ---------------------------------------------------------------- un pedido

def pedido(red, cadenas, desde, hacia, proto, puerto, v):
    """Lo que ve quien pide, lo que se ve en cada interfaz del router y quién decidió."""
    if desde not in red.equipos:
        raise Error(f"no conozco el equipo {desde!r}: el pedido sale de un equipo, no de una red")
    if hacia != "router" and hacia not in red.equipos:
        raise Error(f"no conozco el destino {hacia!r}")
    o = red.equipos[desde]
    entrada, salida = [], []

    def fin(ve, decide="el pedido no llegó a ninguna regla"):
        return ve, entrada, salida, decide

    if v not in o.ip:
        return fin(f"error: {desde} no tiene una dirección IPv{v}")
    if hacia == "router":
        destino, sale = red.interfaces[o.red][v].ip, None
    else:
        d = red.equipos[hacia]
        if v not in d.ip:
            return fin(f"error: {hacia} no tiene una dirección IPv{v}")
        destino, sale = d.ip[v], d.red
    contesta = proto == "ping" or (hacia, proto, puerto, v) in red.escucha
    if sale == o.red:
        return fin("contesta" if contesta else "rechazada", "no cruza el router: están en la misma red")
    if sale and v in o.sin_router:
        return fin("error: no tiene una ruta hacia esa red")
    if v == 6 and not hay_vecinos(red, cadenas, o.red):
        entrada.append("solo mensajes de vecinos")
        return fin("error: no averigua la dirección física del router")
    entrada.append("el pedido")
    icmp = "icmp" if v == 4 else "icmpv6"
    if proto == "ping":
        p = Paquete(o.red, sale, icmp, o.ip[v], destino, 0, 0, "echo-request", "new")
    else:
        p = Paquete(o.red, sale, proto, o.ip[v], destino, 40000, puerto, "", "new")
    if sale and v in red.no_reenvia:
        return fin("sin respuesta", f"no llega a forward: el router no reenvía IPv{v}")
    orden, decide = recorrer(cadenas, p)
    decide = contar(decide)
    if orden == "drop":
        return fin("sin respuesta", decide)
    if orden == "reject":
        entrada.append("un aviso de rechazo")
        return fin("rechazada", decide)
    respuesta = "la respuesta" if contesta else "un aviso de rechazo"
    if sale is None:
        entrada.append(respuesta)
        return fin("contesta" if contesta else "rechazada", decide)
    if v == 6 and not hay_vecinos(red, cadenas, sale):
        salida.append("solo mensajes de vecinos")
        entrada.append("un aviso de que no se llega")
        return fin("error: avisan que no se llega a ese equipo", decide)
    salida.append("el pedido")
    if v in d.sin_router:
        return fin("sin respuesta", decide)
    salida.append(respuesta)
    if contesta or proto == "tcp":
        vuelta = Paquete(sale, o.red, p.proto, destino, o.ip[v], p.pdestino, p.porigen,
                         "echo-reply" if proto == "ping" else "", "established")
    else:
        vuelta = Paquete(sale, o.red, icmp, destino, o.ip[v], 0, 0, "destination-unreachable", "related")
    orden, quien = recorrer(cadenas, vuelta)
    if orden != "accept":
        return fin("sin respuesta", f"{decide}\n   y a la respuesta: {contar(quien)}")
    entrada.append(respuesta)
    return fin("contesta" if contesta else "rechazada", decide)


def orden_pedido(que, red, reglas, desde, hacia, proto, puerto, version):
    red, cadenas = leer_red(red), leer_reglas(reglas)
    if proto not in ("tcp", "udp", "ping"):
        raise Error("el protocolo es tcp, udp o ping")
    if proto == "ping" and puerto != "-" or proto != "ping" and not (puerto.isdigit() and 0 < int(puerto) < 65536):
        raise Error("va un número de puerto; con ping, un guion")
    try:
        v = version_de(version.lower())
    except ValueError as error:
        raise Error(str(error)) from None
    ve, entrada, salida, decide = pedido(red, cadenas, desde, hacia, proto, 0 if proto == "ping" else int(puerto), v)
    if que == "probar":
        print(f"{desde} ve: {ve}")
    elif que == "mirar":
        origen = red.equipos[desde].red
        print(f"en «{origen}», por donde entra: {', '.join(entrada) or 'nada'}")
        if hacia != "router" and red.equipos[hacia].red != origen:
            print(f"en «{red.equipos[hacia].red}», por donde sale: {', '.join(salida) or 'nada'}")
    else:
        print(f"decide: {decide}")


# ---------------------------------------------------------------- la tabla contra las reglas

def representantes(desde, hasta, cortes):
    """Un valor de cada tramo en que los cortes dividen a [desde, hasta]."""
    bordes = sorted({c for c in cortes if desde < c <= hasta} | {desde, hasta + 1})
    return [a + (b - a) // 2 for a, b in zip(bordes, bordes[1:])]


class Universo:
    """Los pedidos que estas reglas y esta tabla pueden distinguir, con un ejemplo de cada clase.

    Una regla solo compara campos con valores escritos. Entre dos valores escritos,
    todas las direcciones y todos los puertos dan lo mismo: alcanza con probar uno.
    """

    def __init__(self, red, filas, cadenas):
        self.red = red
        condiciones = [c for cad in cadenas for r in cad.reglas for c in r.condiciones]
        self.direcciones = {}
        for v in (4, 6):
            cortes = set()
            for campo, _, valores in condiciones:
                if campo.startswith("ip " if v == 4 else "ip6 "):
                    for n in valores:
                        cortes |= {int(n[0]), int(n[-1]) + 1}
            propias = [e.ip[v] for e in red.equipos.values() if v in e.ip]
            propias += [i[v].ip for i in red.interfaces.values() if v in i]
            for ip in propias:
                cortes |= {int(ip), int(ip) + 1}
            fabricar = ipaddress.IPv4Address if v == 4 else ipaddress.IPv6Address
            self.direcciones[v] = {
                nombre: [fabricar(x) for x in representantes(int(i[v].network[0]), int(i[v].network[-1]), cortes)]
                for nombre, i in red.interfaces.items() if v in i}
            if v == 6:
                # Todas las interfaces tienen una link-local, también las del router, y el plano no las nombra.
                self.locales = [fabricar(x) for x in representantes(int(LINK_LOCAL[0]) + 1, int(LINK_LOCAL[-1]), cortes)]
        self.puertos = {}
        for campo in ("sport", "dport"):
            cortes = {x for c, _, valores in condiciones if c.endswith(campo) for a, b in valores for x in (a, b + 1)}
            if campo == "dport":
                cortes |= {x for f in filas for x in (f.puerto, f.puerto + 1) if f.puerto}
            else:
                cortes |= {PROPIOS.start, PROPIOS.stop}
            # Si ninguna regla mira el puerto de origen, da lo mismo cuál sea.
            sobra = campo == "sport" and cortes == {PROPIOS.start, PROPIOS.stop}
            self.puertos[campo] = [40000] if sobra else representantes(1, 65535, cortes)

    def origenes(self, nombre, v):
        """Las direcciones de una red, o la de un equipo."""
        if nombre in self.red.equipos:
            ip = self.red.equipos[nombre].ip.get(v)
            return [ip] if ip else []
        return [ip for ip in self.direcciones[v].get(nombre, []) if not self.red.es_router(ip)]

    def destinos(self, nombre, v, entra):
        if nombre == "router":
            return [(self.red.interfaces[entra][v].ip, None)] if v in self.red.interfaces[entra] else []
        return [(ip, lado(self.red, nombre)) for ip in self.origenes(nombre, v)]

    def pedidos(self, proto, v, dport, propios):
        """Los paquetes que empiezan un pedido, salvo sus direcciones."""
        icmp = "icmp" if v == 4 else "icmpv6"
        if proto == "ping":
            return [(icmp, 0, 0, "echo-request")]
        if proto == OTRO_ICMP:
            return [(icmp, 0, 0, "timestamp-request" if v == 4 else "node-information-query")]
        if proto == "gre":
            return [("gre", 0, 0, "")]
        sports = [s for s in self.puertos["sport"] if not propios or s in PROPIOS]
        return [(proto, s, d, "") for s in sports for d in ([dport] if dport else self.puertos["dport"])]


def anda(red, cadenas, p):
    """Un pedido permitido: tiene que pasar él, lo que sigue, la respuesta y los avisos que hablan de él."""
    if not pasa(cadenas, p):
        return False
    if p.origen.version == 6 and not all(hay_vecinos(red, cadenas, i) for i in (p.entra, p.sale) if i):
        return False
    if not pasa(cadenas, p._replace(estado="established")):
        return False
    if p.sale is None:
        return True      # lo que contesta el router sale por output, y eso no se mira
    vuelta = Paquete(p.sale, p.entra, p.proto, p.destino, p.origen, p.pdestino, p.porigen,
                     "echo-reply" if p.tipo else "", "established")
    aviso = vuelta._replace(proto="icmp" if p.origen.version == 4 else "icmpv6", porigen=0, pdestino=0,
                            tipo="destination-unreachable", estado="related")
    return pasa(cadenas, vuelta) and pasa(cadenas, aviso)


def revisar(red, filas, cadenas):
    """Las filas que no se cumplen y lo que pasa sin que ninguna fila lo permita."""
    u = Universo(red, filas, cadenas)
    mal, avisadas = [], []
    for f in filas:
        for v in f.versiones:
            if f.protos == ("vecinos",):
                bien = hay_vecinos(red, cadenas, f.origen)
            else:
                entra = lado(red, f.origen)
                origenes, destinos = u.origenes(f.origen, v), u.destinos(f.destino, v, entra)
                if v == 6 and not f.pasa and f.destino == "router":
                    # Al router también se llega con una link-local, de los dos lados.
                    origenes = origenes + u.locales
                    destinos = destinos + [(ip, None) for ip in u.locales]
                pruebas = [Paquete(entra, sale, pr, o, d, s, dp, tipo, "new")
                           for proto in f.protos for o in origenes
                           for d, sale in destinos
                           for pr, s, dp, tipo in u.pedidos(proto, v, f.puerto, f.pasa)]
                if not pruebas:
                    mal.append(f"fila {f.n}, IPv{v}: no se puede probar: falta una dirección en la red")
                    continue
                if f.pasa:
                    bien = all(anda(red, cadenas, p) for p in pruebas)
                else:
                    bien = not any(pasa(cadenas, p) for p in pruebas)
                    if not bien:
                        avisadas.append((f, v))
            if not bien:
                mal.append(f"fila {f.n}, IPv{v}: " + ("tiene que pasar y no pasa" if f.pasa else "no tiene que pasar y pasa"))
    return mal, de_mas(red, filas, cadenas, u, avisadas)


# El origen de una fila es la interfaz por la que entra el pedido: esa la pone el router.
# La dirección de origen la escribe quien manda.
def cubre(red, f, entra, origen, destino, sale, proto, puerto, v):
    if v not in f.versiones or proto not in f.protos or (f.puerto and f.puerto != puerto) or lado(red, f.origen) != entra:
        return False
    if f.origen in red.equipos and red.equipos[f.origen].ip.get(v) != origen:
        return False
    if f.destino == "router" or sale is None:
        return f.destino == "router" and sale is None
    return f.destino == sale or (f.destino in red.equipos and red.equipos[f.destino].ip.get(v) == destino)


LOCAL = "link-local"
ROUTER_LOCAL = "router, por su dirección link-local"


def de_mas(red, filas, cadenas, u, avisadas):
    grupos = {}
    for v in (4, 6):
        # Una link-local llega hasta el router y no se reenvía. Vale como origen y como destino.
        locales = u.locales if v == 6 else []
        for entra in u.direcciones[v]:
            for red_origen in [*u.direcciones[v], *([LOCAL] if locales else [])]:
                for origen in locales if red_origen == LOCAL else u.origenes(red_origen, v):
                    for hacia in [*u.direcciones[v], *([LOCAL] if locales else [])]:
                        for destino in locales if hacia == LOCAL else u.direcciones[v][hacia]:
                            sale = None if hacia == LOCAL or red.es_router(destino) else hacia
                            if sale == entra or (sale and red_origen == LOCAL):
                                continue
                            a = ROUTER_LOCAL if hacia == LOCAL else red.nombre_de(destino)
                            for proto in ("tcp", "udp", "ping", OTRO_ICMP, "gre"):
                                for pr, s, dp, tipo in u.pedidos(proto, v, 0, False):
                                    p = Paquete(entra, sale, pr, origen, destino, s, dp, tipo, "new")
                                    suelta = p._replace(estado="invalid", tipo="echo-reply" if tipo else "")
                                    nuevo = cadenas.puede_pasar(p) and pasa(cadenas, p)
                                    if not nuevo and (proto not in ("tcp", "ping") or not cadenas.puede_pasar(suelta)
                                                      or not pasa(cadenas, suelta)):
                                        continue
                                    if any(f.pasa and cubre(red, f, entra, origen, destino, sale, proto, dp, v) for f in filas):
                                        continue
                                    if any(w == v and cubre(red, f, entra, origen, destino, sale, proto, dp, v) for f, w in avisadas):
                                        continue
                                    clave = (v, entra, red_origen, a, proto, "" if nuevo else ", una respuesta que nadie pidió")
                                    grupos.setdefault(clave, set()).add(dp)
    sal = []
    escritos = {f.puerto for f in filas} | {p for _, _, p, _ in red.escucha}
    for (v, entra, red_origen, a, proto, nota), ps in grupos.items():
        de = entra
        if red_origen != entra:
            if (v, entra, entra, a, proto, nota) in grupos:
                continue        # ya pasa con cualquier dirección: basta decirlo una vez
            de = f"{entra}, con una dirección {LOCAL if red_origen == LOCAL else 'de ' + red_origen},"
        if a == ROUTER_LOCAL and any((v, entra, o, "router", proto, nota) in grupos for o in (entra, red_origen)):
            continue
        ejemplo = min(ps & escritos or ps)
        sal.append(f"de más, IPv{v}: de {de} a {a}, " + (proto if proto not in ("tcp", "udp") else f"{proto} {ejemplo}")
                   + (" y otros puertos" if len(ps) > 1 else "") + nota)
    return sal


def mostrar(mal, demas, tope=8):
    for renglon in mal:
        print(renglon)
    for renglon in demas[:tope]:
        print(renglon)
    if len(demas) > tope:
        print(f"y más cosas que pasan sin que una fila lo permita: {len(demas) - tope}")
    print("La tabla se cumple, y no pasa nada más de lo que este programa prueba." if not mal + demas else "Las reglas no cumplen la tabla.")
    return not mal + demas


def leer_tabla_sana(ruta, red):
    filas, problemas = leer_tabla(ruta, red)
    if problemas:
        raise Error("\n".join([f"{ruta}: hay que corregir la tabla"] + problemas))
    return filas


def orden_filas(red, tabla):
    filas = leer_tabla_sana(tabla, leer_red(red))
    si = sum(len(f.versiones) * len(f.protos) for f in filas if f.pasa)
    no = sum(len(f.versiones) * len(f.protos) for f in filas if not f.pasa)
    print(f"{len(filas)} filas: {si} pruebas que tienen que pasar y {no} que tienen que fallar")


def orden_revisar(red, tabla, reglas):
    red = leer_red(red)
    return 0 if mostrar(*revisar(red, leer_tabla_sana(tabla, red), leer_reglas(reglas))) else 1


# ---------------------------------------------------------------- lo que escribe quien estudia

# Lo que piden las notas de la parte 2, por número. Cada una: origen, destino, protocolos y puerto.
PEDIDOS = {
    1: [("trabajo", "socios", "tcp", 8443)],
    2: [("trabajo", "cartelera", "tcp", 8080), ("invitados", "cartelera", "tcp", 8080)],
    3: [(o, "nombres", p, 53) for o in ("trabajo", "invitados") for p in ("udp", "tcp")],
    5: [("tesoreria", "copias", "tcp", 9000)],
    6: [("trabajo", "router", "tcp", 22)],
}


def negados(red, f):
    """Los pedidos distintos que pone a prueba una fila del «no»: solo los que alguien contestaría."""
    if f.protos == ("ping",):
        return {(lado(red, f.origen), f.destino, "ping", 0)}
    return {(lado(red, f.origen), quien, p, f.puerto) for quien in miembros(red, f.destino)
            for p in f.protos for v in f.versiones if (quien, p, f.puerto, v) in red.escucha}


def comprobar_tabla(callar=False):
    red = leer_red(AQUI / "red.txt")
    filas, problemas = leer_tabla(TRABAJO / "tabla.txt", red)
    dicho = set().union(*(expandir(red, f) for f in filas if f.pasa), set())
    previsto = set()
    for n, pedidos in PEDIDOS.items():
        pide = set().union(*(expandir(red, Fila(0, o, d, (p,), puerto, [4, 6], True, "")) for o, d, p, puerto in pedidos))
        previsto |= pide
        if not pide <= dicho:
            problemas.append(f"nota {n}: hay algo que necesita y tu tabla no lo permite")
    if {f.origen for f in filas if f.protos == ("vecinos",)} != set(red.interfaces):
        problemas.append("nota 7: hay algo que necesita y tu tabla no lo permite")
    for f in filas:
        # El ping queda a criterio de quien escribe la tabla.
        if f.pasa and f.protos not in (("vecinos",), ("ping",)) and not expandir(red, f) <= previsto:
            problemas.append(f"fila {f.n}: permite algo que ninguna nota necesita")
    niegan = [f for f in filas if not f.pasa]
    dicho_no = set().union(*(expandir(red, f) for f in niegan), set())
    if not all(any(("cartelera", d, "tcp", 22, v) in dicho_no for d in miembros(red, "trabajo")) for v in (4, 6)):
        problemas.append("nota 8: es un pedido que no se concede, y falta la fila que lo prueba")
    distintos = set().union(*(negados(red, f) for f in niegan), set())
    if len(distintos) < 4 or len({p[0] for p in distintos}) < 2:
        problemas.append("faltan filas que tengan que fallar: van cuatro pedidos distintos o más, a un puerto donde algo escucha, y no todos desde la misma red")
    if callar:
        return not problemas
    for p in problemas:
        print(p)
    for f in niegan:
        for v in f.versiones:
            if f.protos != ("ping",) and f.destino in [*red.equipos, "router"] and not any((f.destino, p, f.puerto, v) in red.escucha for p in f.protos):
                print(f"ojo, fila {f.n}, IPv{v}: en esa red nadie escucha ahí. La fila vale, pero no cuenta entre las cuatro")
    print("La tabla dice lo que piden las notas." if not problemas else "La tabla todavía no dice lo que piden las notas.")
    return not problemas


def comprobar_reglas():
    if not comprobar_tabla(callar=True):
        print("Primero la tabla: corré «bash check.sh tabla».")
        return False
    red = leer_red(AQUI / "red.txt")
    return mostrar(*revisar(red, leer_tabla(TRABAJO / "tabla.txt", red)[0], leer_reglas(TRABAJO / "reglas.nft")))


def orden_comprobar(que):
    if que not in ("tabla", "reglas"):
        raise Error("es «comprobar tabla» o «comprobar reglas»")
    return 0 if (comprobar_tabla() if que == "tabla" else comprobar_reglas()) else 1


def orden_preparar():
    if TRABAJO.is_symlink() or TRABAJO.exists():
        raise Error("ya hay una carpeta trabajo/: guardala con otro nombre o borrala")
    TRABAJO.mkdir()
    for nombre in ("tabla.txt", "reglas.nft"):
        (TRABAJO / nombre).write_text((AQUI / "plantillas" / nombre).read_text("utf-8"), "utf-8")
    print("Listo: la tabla va en trabajo/tabla.txt y las reglas, después, en trabajo/reglas.nft.")


ORDENES = {"filas": (orden_filas, 2), "revisar": (orden_revisar, 3), "preparar": (orden_preparar, 0),
           "comprobar": (orden_comprobar, 1)}
for _que in ("probar", "mirar", "decide"):
    ORDENES[_que] = (lambda *a, que=_que: orden_pedido(que, *a), 7)


def principal(argumentos):
    funcion, cuantos = ORDENES.get(argumentos[0] if argumentos else "", (None, 0))
    if funcion is None or len(argumentos) - 1 != cuantos:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        return funcion(*argumentos[1:]) or 0
    except (Error, OSError, UnicodeDecodeError) as error:
        print(f"red.py: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
