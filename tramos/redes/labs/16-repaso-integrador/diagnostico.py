#!/usr/bin/env python3
"""Calcula qué pasaría en una red chica escrita en un archivo de texto.

Calcula, no observa: no abre conexiones, no captura y no mira la red de la máquina.

    diagnostico.py pedir    RED EQUIPO URL [-4 | -6]           lo que ve un programa que pide esa página
    diagnostico.py nombre   RED EQUIPO NOMBRE                  qué le contesta el DNS a ese equipo
    diagnostico.py ping     RED EQUIPO DIRECCIÓN               si vuelve la respuesta, y con qué TTL
    diagnostico.py conectar RED EQUIPO DIRECCIÓN PUERTO        si se abre una conexión TCP
    diagnostico.py capturar RED EQUIPO DIRECCIÓN PUERTO PUNTO  ese intento, visto desde un punto
    diagnostico.py intentos RED PUNTO                          los intentos escritos en la red, desde un punto
    diagnostico.py mostrar  RED EQUIPO                         la configuración de un solo equipo
    diagnostico.py comprobar NOMBRE                            compara trabajo/NOMBRE.txt con su tabla
    diagnostico.py preparar                                    copia las redes a trabajo/, sin pisar nada

Un PUNTO es un equipo (planes) o una interfaz de un router (r1:oficina).
"""
import copy
import datetime
import ipaddress
import pathlib
import re
import shutil
import sys
from dataclasses import dataclass, field
from urllib.parse import urlsplit

AQUI = pathlib.Path(__file__).resolve().parent
TRABAJO = pathlib.Path("trabajo")
PUERTO_PROPIO = 41000                   # el puerto de quien pide, si nadie dice otro
SALTO = 0.0002                          # segundos que tarda cada tramo, para las capturas
VERSION = {"A": 4, "AAAA": 6}


class Error(Exception):
    pass


class Mal(ValueError):
    """Una línea mal escrita, con el motivo ya explicado."""


FORMAS = {                              # lo que se dice si el motivo no está explicado
    "hoy": "hoy 2026-04-20",
    "fila": "fila 1 | oficina | https://a.test:9443/ | planes | ipv4 ipv6",
    "interfaz": "interfaz equipos 10.112.40.26/24",
    "ruta": "ruta 10.9.0.0/16 via 10.112.40.1",
    "dns": "dns 10.112.40.53",
    "escucha": "escucha *:8080 http",
    "registro": "registro a.test A 10.112.40.26",
    "certificado": "certificado a.test | Autoridad | 2027-03-31",
    "regla": "regla iifname \"oficina\" ip daddr 10.112.40.26 tcp dport 9443 accept",
}


def leer_bloque(texto):
    """Una dirección o un bloque de red. Si le sobran bits, dice cuál es el de esa red."""
    justo = ipaddress.ip_network(texto, strict=False)
    if "/" in texto and ipaddress.ip_interface(texto).ip != justo.network_address:
        raise Mal(f"a ese bloque le sobran bits: el de esa red es {justo}")
    return justo


# ---------------------------------------------------------------- la red escrita

@dataclass
class Equipo:
    nombre: str
    router: bool
    lineas: list = field(default_factory=list)
    interfaces: list = field(default_factory=list)      # (red, dirección con prefijo)
    rutas: list = field(default_factory=list)           # (destino, siguiente)
    dns: list = field(default_factory=list)
    confia: set = field(default_factory=set)
    escucha: list = field(default_factory=list)         # (dirección o None, versiones, puerto, servicio)
    registros: list = field(default_factory=list)       # (nombre, tipo, dirección)
    certificado: tuple = None                           # (nombres, autoridad, fecha)
    politica: str = "accept"
    reglas: list = field(default_factory=list)

    def direcciones(self):
        return [i.ip for _, i in self.interfaces]

    def ruta(self, destino):
        """(red de salida, a quién se le entrega) o None. Gana el prefijo más largo."""
        mejor = None
        for red, i in self.interfaces:
            if destino in i.network and (mejor is None or i.network.prefixlen > mejor[0]):
                mejor = (i.network.prefixlen, red, destino)
        for bloque, via in self.rutas:
            if destino.version == bloque.version and destino in bloque:
                if mejor is None or bloque.prefixlen > mejor[0]:
                    for red, i in self.interfaces:
                        if via in i.network:
                            mejor = (bloque.prefixlen, red, via)
        return mejor and mejor[1:]

    def origen(self, red, version):
        return next((i.ip for r, i in self.interfaces if r == red and i.version == version), None)

    def atiende(self, destino, puerto):
        for direccion, versiones, p, servicio in self.escucha:
            if p == puerto and destino.version in versiones and direccion in (None, destino):
                return servicio
        return None


@dataclass
class Red:
    equipos: dict = field(default_factory=dict)
    hoy: datetime.date = None
    filas: list = field(default_factory=list)
    intentos: list = field(default_factory=list)

    def vecino(self, red, direccion):
        for e in self.equipos.values():
            if any(r == red and i.ip == direccion for r, i in e.interfaces):
                return e
        return None

    def equipo(self, nombre):
        if nombre not in self.equipos:
            raise Error(f"No hay ningún equipo «{nombre}». Están: {', '.join(self.equipos)}.")
        return self.equipos[nombre]


def leer_escucha(texto):
    m = re.fullmatch(r"(\*|\[[0-9a-fA-F:.]+\]|[0-9.]+):(\d+) (http|https|dns|otro)", texto)
    if not m:
        raise ValueError
    donde, puerto = m[1].strip("[]"), int(m[2])
    if donde == "*":
        return None, (4, 6), puerto, m[3]
    direccion = ipaddress.ip_address(donde)
    return (None if direccion.is_unspecified else direccion), (direccion.version,), puerto, m[3]


def leer(ruta):
    red, actual = Red(), None
    try:
        renglones = pathlib.Path(ruta).read_text("utf-8-sig").splitlines()
    except OSError as e:
        raise Error(f"No pude leer {ruta}: {e.strerror}.") from None
    for n, renglon in enumerate(renglones, 1):
        limpio = renglon.split("#")[0].strip()
        if not limpio:
            continue
        clave, _, resto = limpio.partition(" ")
        resto = " ".join(resto.split())
        try:
            if clave in ("equipo", "router"):
                if not re.fullmatch(r"[\w-]+", resto) or resto in red.equipos:
                    raise Mal("falta el nombre, o está repetido")
                actual = red.equipos[resto] = Equipo(resto, clave == "router", [renglon])
                continue
            if clave == "hoy":
                red.hoy = datetime.date.fromisoformat(resto)
                continue
            if clave == "fila":
                numero, desde, pide, hacia, versiones = (t.strip() for t in resto.split("|"))
                red.filas.append((numero, [d.strip() for d in desde.split(",")], pide, hacia,
                                  [int(v[-1]) for v in versiones.split()]))
                continue
            if clave == "intento":
                red.intentos.append(resto.split())
                continue
            if actual is None:
                raise Mal("esta línea va debajo de un equipo o de un router")
            actual.lineas.append(renglon)
            if clave == "interfaz":
                nombre, direccion = resto.split()
                if "/" not in direccion:
                    raise Mal("a la dirección le falta el prefijo")
                actual.interfaces.append((nombre, ipaddress.ip_interface(direccion)))
            elif clave == "ruta":
                destino, _, via = resto.partition(" via ")
                via = ipaddress.ip_address(via)
                por_defecto = "0.0.0.0/0" if via.version == 4 else "::/0"
                bloque = leer_bloque(por_defecto if destino == "default" else destino)
                if bloque.version != via.version:
                    raise Mal("el destino y el siguiente son de versiones distintas")
                actual.rutas.append((bloque, via))
            elif clave == "dns":
                actual.dns.append(ipaddress.ip_address(resto))
            elif clave == "confia":
                actual.confia.add(resto)
            elif clave == "escucha":
                actual.escucha.append(leer_escucha(resto))
            elif clave == "registro":
                nombre, tipo, direccion = resto.split()
                direccion = ipaddress.ip_address(direccion)
                if VERSION.get(tipo) != direccion.version:
                    raise Mal("A lleva una dirección IPv4 y AAAA, una IPv6")
                actual.registros.append((nombre.rstrip(".").lower(), tipo, direccion))
            elif clave == "certificado":
                nombres, autoridad, hasta = (t.strip() for t in resto.split("|"))
                actual.certificado = ([x.strip().lower() for x in nombres.split(",")], autoridad,
                                      datetime.date.fromisoformat(hasta))
            elif clave == "politica":
                if resto not in ("accept", "drop"):
                    raise Mal("la política es accept o drop")
                actual.politica = resto
            elif clave == "regla":
                actual.reglas.append(leer_regla(resto))
            else:
                raise Mal(f"no conozco «{clave}»")
        except ValueError as e:
            motivo = e if isinstance(e, Mal) else f"se escribe «{FORMAS[clave]}»"
            raise Error(f"{ruta}, línea {n}: {motivo}. Dice: {limpio}") from None
    usadas = {}
    for e in red.equipos.values():
        for direccion in e.direcciones():
            if usadas.setdefault(direccion, e.nombre) != e.nombre:
                raise Error(f"{ruta}: {direccion} está en dos equipos, {usadas[direccion]} y {e.nombre}.")
    return red


# ---------------------------------------------------------------- las reglas del router

VERSIONES = {"ipv4": 4, "ipv6": 6}
CAMPOS = {
    ("ip", "saddr"): "origen", ("ip", "daddr"): "destino",
    ("ip6", "saddr"): "origen", ("ip6", "daddr"): "destino",
    ("tcp", "sport"): "porigen", ("tcp", "dport"): "pdestino",
    ("udp", "sport"): "porigen", ("udp", "dport"): "pdestino",
    ("th", "sport"): "porigen", ("th", "dport"): "pdestino",
    ("ct", "state"): "estado", ("meta", "l4proto"): "proto", ("meta", "nfproto"): "version",
}
ESTADOS = {"new", "established", "related", "invalid"}


def valor(campo, texto, version):
    if campo in ("origen", "destino"):
        bloque = leer_bloque(texto)
        if bloque.version != version:
            raise Mal(f"{texto} no es de IPv{version}")
        return bloque
    if campo in ("porigen", "pdestino"):
        a, _, b = texto.partition("-")
        return range(int(a), int(b or a) + 1)
    if campo == "version":
        return VERSIONES[texto]
    if campo == "estado" and texto not in ESTADOS:
        raise Mal(f"no conozco el estado {texto}")
    return texto.strip('"')


def leer_regla(texto):
    """(condiciones, veredicto). Cada condición es (campo, negada, valores)."""
    piezas = re.findall(r'"[^"]*"|!=|[{},]|[^\s{},"]+', texto)
    condiciones, veredicto = [], None
    while piezas:
        p = piezas.pop(0)
        if veredicto:
            raise Mal(f"no entiendo «{p}» después de «{veredicto}»")
        if p == "counter":
            continue
        if p in ("accept", "drop"):
            veredicto = p
            continue
        if p == "reject":
            veredicto = "reject"
            if piezas:
                if piezas != ["with", "tcp", "reset"]:
                    raise Mal("de reject entiendo «reject» y «reject with tcp reset»")
                condiciones.append(("proto", False, ["tcp"]))
                piezas, veredicto = [], "reset"
            continue
        if p in ("iifname", "oifname"):
            campo = "entra" if p == "iifname" else "sale"
        elif piezas and (p, piezas[0]) in CAMPOS:
            campo = CAMPOS[p, piezas.pop(0)]
        else:
            raise Mal(f"no entiendo «{p}»")
        version = {"ip": 4, "ip6": 6}.get(p)
        if version:
            condiciones.append(("version", False, [version]))
        if p in ("tcp", "udp"):
            condiciones.append(("proto", False, [p]))
        elif p == "th":
            condiciones.append(("proto", False, ["tcp", "udp"]))
        negada = bool(piezas) and piezas[0] == "!="
        if negada:
            piezas.pop(0)
        valores = []
        if piezas and piezas[0] == "{":
            piezas.pop(0)
            while piezas and piezas[0] != "}":
                pieza = piezas.pop(0)
                if pieza != ",":
                    valores.append(pieza)
            if not piezas:
                raise Mal("falta cerrar una llave")
            piezas.pop(0)
        elif piezas:
            valores.append(piezas.pop(0))
            while campo == "estado" and piezas and piezas[0] == ",":
                piezas.pop(0)
                valores.append(piezas.pop(0) if piezas else "")
        if not valores:
            raise Mal(f"falta el valor de «{p}»")
        try:
            condiciones.append((campo, negada, [valor(campo, v, version) for v in valores]))
        except Mal:
            raise
        except (KeyError, ValueError):
            raise Mal(f"no entiendo «{', '.join(valores)}»") from None
    if not veredicto:
        raise Mal("falta accept, drop o reject al final")
    return condiciones, veredicto


def coincide(condicion, p, entra, sale):
    campo, negada, valores = condicion
    dato = {"entra": entra, "sale": sale}.get(campo) or getattr(p, campo, None)
    if dato is None:
        return False
    if campo in ("origen", "destino"):
        hay = any(dato.version == v.version and dato in v for v in valores)
    elif campo in ("porigen", "pdestino"):
        hay = any(dato in v for v in valores)
    else:
        hay = dato in valores
    return hay != negada


def filtrar(router, p, entra, sale):
    for condiciones, veredicto in router.reglas:
        if all(coincide(c, p, entra, sale) for c in condiciones):
            return veredicto
    return router.politica


# ---------------------------------------------------------------- los paquetes

@dataclass
class Paquete:
    origen: object
    destino: object
    proto: str                          # tcp, udp o icmp
    porigen: int = None
    pdestino: int = None
    estado: str = "new"
    dice: str = ""                      # lo que se lee en la captura, después de las direcciones
    aviso: str = ""                     # Host unreachable, Net unreachable o Port unreachable
    rst: str = ""                       # lo que diría el RST que contestara a este segmento
    ttl: int = 64

    @property
    def version(self):
        return self.origen.version

    def texto(self):
        def punta(direccion, puerto):
            return f"{direccion}.{puerto}" if self.proto != "icmp" else str(direccion)
        ip, vida = ("IP", "ttl") if self.version == 4 else ("IP6", "hlim")
        return (f"{ip} ({vida} {self.ttl}) {punta(self.origen, self.porigen)} > "
                f"{punta(self.destino, self.pdestino)}: {self.dice}")


@dataclass
class Vista:
    """Algo que pasó por el cable de una red: quién lo mandó y a quién le llegó (None, a todos)."""
    cuando: float
    red: str
    manda: str
    recibe: str
    texto: str


class Viaje:
    def __init__(self, red, cuando=0.0):
        self.red, self.cuando, self.vistas = red, cuando, []
        self.ultimo = None              # el último paquete que llegó a destino

    def anotar(self, red, manda, recibe, texto):
        self.cuando += SALTO
        self.vistas.append(Vista(self.cuando, red, manda, recibe, texto))

    def avisar(self, router, p, que):
        """Un router le avisa a quien mandó el paquete. No se avisa sobre un aviso."""
        salida = router.ruta(p.origen)
        if p.aviso or not salida:
            return
        a = Paquete(router.origen(salida[0], p.version), p.origen, "icmp", estado="related",
                    dice=f"{'ICMP' if p.version == 4 else 'ICMP6'} {que}", aviso=que)
        self.mandar(router, a)

    def mandar(self, equipo, p):
        """Lleva el paquete. Devuelve (qué pasó, equipo). «llegó» es la única que termina bien."""
        entra = None
        while True:
            if p.destino in equipo.direcciones() or p.destino.is_loopback:
                self.ultimo = p
                return "llegó", equipo
            if entra:
                if not equipo.router:
                    return "perdido", equipo
                p.ttl -= 1
                if p.ttl <= 0:
                    self.avisar(equipo, p, "Time exceeded")
                    return "perdido", equipo
            salida = equipo.ruta(p.destino)
            if not salida:
                if entra:
                    self.avisar(equipo, p, "Net unreachable")
                    return "perdido", equipo
                return "sin ruta", equipo
            red, siguiente = salida
            if entra:
                que = filtrar(equipo, p, entra, red)
                if que == "reset":
                    r = Paquete(p.destino, p.origen, "tcp", p.pdestino, p.porigen, "established",
                                p.rst)
                    self.mandar(equipo, r)
                elif que == "reject":
                    self.avisar(equipo, p, "Port unreachable")
                if que != "accept":
                    return "filtro", equipo
            vecino = self.red.vecino(red, siguiente)
            if not vecino:
                yo = equipo.origen(red, p.version)
                pregunta = (f"ARP, Request who-has {siguiente} tell {yo}" if p.version == 4 else
                            f"IP6 {yo} > (multicast): ICMP6, neighbor solicitation, who has {siguiente}")
                self.anotar(red, equipo.nombre, None, pregunta)
                if entra:
                    self.avisar(equipo, p, "Host unreachable")
                    return "perdido", equipo
                return "sin vecino", equipo
            self.anotar(red, equipo.nombre, vecino.nombre, p.texto())
            equipo, entra = vecino, red


def salida_de(equipo, destino):
    salida = equipo.ruta(destino)
    return equipo.origen(salida[0], destino.version) if salida else None


def numeros_rst(seq, ack, largo):
    """Los números de un RST para un segmento que no es de ninguna conexión: RFC 9293, §3.5.2."""
    if ack is not None:
        return f"Flags [R], seq {ack}, length 0"
    return f"Flags [R.], seq 0, ack {(seq + largo) % 2**32}, length 0"


def conectar(red, equipo, destino, puerto, propio=PUERTO_PROPIO, proto="tcp", seq=1000, viaje=None):
    """(resultado, servidor, viaje). Resultado: abre, rechazada, sin respuesta o el aviso que llegó."""
    viaje = viaje or Viaje(red)
    origen = salida_de(equipo, destino)
    if destino.is_loopback:
        origen = destino
    if origen is None:
        return "sin ruta: Network is unreachable", None, viaje
    abre = f"Flags [S], seq {seq}, length 0" if proto == "tcp" else "UDP, consulta"
    p = Paquete(origen, destino, proto, propio, puerto, dice=abre, rst=numeros_rst(seq, None, 1))
    paso, otro = viaje.mandar(equipo, p)
    if paso == "sin vecino":
        return "sin vecino: Host unreachable", None, viaje
    if paso == "llegó":
        servicio = otro.atiende(destino, puerto)
        vuelta = Paquete(destino, origen, proto, puerto, propio, "established")
        if servicio:
            vuelta.dice = f"Flags [S.], seq 5000, ack {seq + 1}, length 0" if proto == "tcp" else "UDP, respuesta"
        elif proto == "tcp":
            vuelta.dice = p.rst
        else:
            vuelta = Paquete(destino, origen, "icmp", estado="related",
                             dice="ICMP Port unreachable", aviso="Port unreachable")
        paso, quien = viaje.mandar(otro, vuelta)
        if paso != "llegó" or quien is not equipo:
            return "sin respuesta", None, viaje
        if not servicio:
            return "rechazada", otro, viaje
        if proto == "tcp":
            viaje.mandar(equipo, Paquete(origen, destino, "tcp", propio, puerto, "established",
                                         f"Flags [.], seq {seq + 1}, ack 5001, length 0"))
        return "abre", otro, viaje
    # No llegó. Puede haber vuelto un rechazo o un aviso de un router.
    u = viaje.ultimo
    if u is None or u.destino != origen or u is p:
        return "sin respuesta", None, viaje
    if u.proto == "tcp" or u.aviso == "Port unreachable":
        return "rechazada", None, viaje
    return f"aviso: {u.aviso}", None, viaje


def ping(red, equipo, destino):
    viaje, origen = Viaje(red), salida_de(equipo, destino)
    if origen is None:
        return "sin ruta: Network is unreachable"
    paso, otro = viaje.mandar(equipo, Paquete(origen, destino, "icmp", dice="ICMP echo request"))
    if paso == "sin vecino":
        return "sin vecino: Host unreachable"
    if paso == "llegó":
        r = Paquete(destino, origen, "icmp", estado="established", dice="ICMP echo reply")
        paso, quien = viaje.mandar(otro, r)
        return f"contesta, ttl {r.ttl}" if paso == "llegó" and quien is equipo else "sin respuesta"
    u = viaje.ultimo
    return f"aviso: {u.aviso}" if u is not None and u.aviso and u.destino == origen else "sin respuesta"


def preguntar(red, equipo, nombre):
    """({tipo: [direcciones]}, problema). Le pregunta por UDP a cada servidor de la lista, en orden."""
    nombre = nombre.rstrip(".").lower()
    if not equipo.dns:
        return {}, "este equipo no tiene ningún servidor DNS"
    for servidor in equipo.dns:
        que, otro, _ = conectar(red, equipo, servidor, 53, proto="udp")
        if que == "abre" and otro.atiende(servidor, 53) == "dns":
            dados = [(t, d) for n, t, d in otro.registros if n == nombre]
            if not dados:
                return {}, "NXDOMAIN: ese nombre no existe"
            return {t: [d for x, d in dados if x == t] for t in VERSION}, ""
    return {}, "el servidor DNS no contestó"


def cubre(nombres, pedido):
    for n in nombres:
        if n == pedido or (n.startswith("*.") and pedido.partition(".")[2] == n[2:]):
            return True
    return False


def pedir(red, equipo, url, versiones=(6, 4)):
    """(anduvo, mensaje, servidor). Prueba IPv6 y después IPv4, y del fracaso cuenta solo el último."""
    try:
        partes = urlsplit(url)
        nombre, puerto = partes.hostname, partes.port or {"http": 80, "https": 443}[partes.scheme]
    except (ValueError, KeyError):
        raise Error("La URL se escribe http://nombre.test:puerto/ o https://nombre.test:puerto/") from None
    try:
        candidatas = [ipaddress.ip_address(nombre)]
    except ValueError:
        dadas, problema = preguntar(red, equipo, nombre)
        if problema:
            return False, f"no se pudo resolver {nombre} ({problema})", None
        candidatas = dadas["AAAA"] + dadas["A"]
    candidatas = [c for c in candidatas if c.version in versiones]
    if not candidatas:
        return False, f"{nombre} no tiene ninguna dirección de esa versión", None
    for c in candidatas:
        que, otro, _ = conectar(red, equipo, c, puerto)
        if que == "abre":
            break
    else:
        return False, f"{nombre}, puerto {puerto}: {'conexión ' if que == 'rechazada' else ''}{que}", None
    servicio = otro.atiende(c, puerto)
    if partes.scheme == "https":
        if servicio != "https" or not otro.certificado:
            return False, "se conectó, y del otro lado no hablan TLS", otro
        nombres, autoridad, hasta = otro.certificado
        if autoridad not in equipo.confia:
            return False, "certificado rechazado: no conozco la autoridad que lo firmó", otro
        if not cubre(nombres, nombre):
            return False, "certificado rechazado: no vale para el nombre que pedí", otro
        if red.hoy and red.hoy > hasta:
            return False, "certificado rechazado: venció", otro
    elif servicio != "http":
        return False, "se conectó, y la respuesta no es HTTP", otro
    return True, f"200 OK. Contestó {c}", otro


# ---------------------------------------------------------------- las capturas

def punto(red, texto):
    nombre, _, interfaz = texto.partition(":")
    e = red.equipo(nombre)
    redes = [r for r, _ in e.interfaces]
    if e.router and not interfaz:
        raise Error(f"{nombre} tiene varias interfaces. Elegí una: "
                    + ", ".join(f"{nombre}:{r}" for r in dict.fromkeys(redes)))
    if interfaz and interfaz not in redes:
        raise Error(f"{nombre} no tiene una interfaz en «{interfaz}».")
    return nombre, interfaz or redes[0]


def ver_desde(vistas, donde):
    nombre, interfaz = donde
    return [v for v in vistas if v.red == interfaz and (v.recibe is None or nombre in (v.manda, v.recibe))]


def hora(texto):
    h, m, s = texto.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def reloj(segundos):
    t = round(segundos * 1_000_000)
    return f"{t // 3_600_000_000:02}:{t // 60_000_000 % 60:02}:{t // 1_000_000 % 60:02}.{t % 1_000_000:06}"


def intentos(red):
    """Los intentos de la red. Un SYN sin respuesta se repite al segundo y a los tres (RFC 6298)."""
    todo = []
    for datos in red.intentos:
        cuando, quien, destino, puerto = hora(datos[0]), red.equipo(datos[1]), datos[2], int(datos[3])
        mas = dict(zip(datos[4::2], map(int, datos[5::2])))
        destino = ipaddress.ip_address(destino)
        if "datos" in mas:
            v = Viaje(red, cuando)
            p = Paquete(salida_de(quien, destino), destino, "tcp", mas["desde"], puerto,
                        dice=f"Flags [P.], seq {mas['seq']}:{mas['seq'] + mas['datos']}, "
                             f"ack {mas['ack']}, length {mas['datos']}")
            paso, otro = v.mandar(quien, p)
            if paso == "llegó":
                v.mandar(otro, Paquete(destino, p.origen, "tcp", puerto, mas["desde"], "established",
                                       numeros_rst(mas["seq"], mas["ack"], mas["datos"])))
            todo += v.vistas
            continue
        for espera in (0, 1, 3):
            v = Viaje(red, cuando + espera)
            que, _, _ = conectar(red, quien, destino, puerto, mas["desde"], seq=mas["seq"], viaje=v)
            todo += v.vistas
            if que != "sin respuesta":
                break
    return sorted(todo, key=lambda v: v.cuando)


# ---------------------------------------------------------------- el comprobador

def otros_equipos(original, copia, red):
    """Dos equipos más en esa red, configurados como el que ya está: la fila habla de toda la red."""
    modelo = next(e for e in copia.equipos.values() if not e.router and e.dns
                  and any(r == red for r, _ in e.interfaces))
    ocupadas = {d for e in copia.equipos.values() for d in e.direcciones()}
    nuevos = [modelo]
    for lugar in (1 / 5, 9 / 10):
        otro = copy.deepcopy(modelo)
        otro.nombre = f"{modelo.nombre}-{lugar}"
        otro.interfaces = []
        for r, i in modelo.interfaces:
            bloque = next(x.network for e in original.equipos.values() if e.router
                          for s, x in e.interfaces if s == r and x.version == i.version)
            d = bloque[int(min(bloque.num_addresses, 2**20) * lugar)]
            while d in ocupadas:
                d += 1
            ocupadas.add(d)
            otro.interfaces.append((r, ipaddress.ip_interface(f"{d}/{i.network.prefixlen}")))
        nuevos.append(otro)
    return nuevos


def lo_que_no_se_toca(original, copia):
    def quieto(red):
        return {n: (e.router, sorted({r for r, _ in e.interfaces}), sorted({(p, s) for _, _, p, s in e.escucha}), e.dns,
                    sorted(map(str, e.interfaces)) if e.router else None)
                for n, e in red.equipos.items()}
    if copia.hoy != original.hoy or quieto(copia) != quieto(original):
        return ["Cambió algo que no se toca: los equipos, las redes, las direcciones del router, "
                "los puertos y servicios de cada equipo, el DNS que usa cada uno o la fecha."]
    if any(e.confia != original.equipos[n].confia for n, e in copia.equipos.items()):
        return ["Un equipo confía en otras autoridades que las del principio."]
    return []


def filas_que_fallan(original, copia):
    malas = []
    for numero, desde, pide, hacia, versiones in original.filas:
        for red in desde:
            bien = True
            for quien in otros_equipos(original, copia, red):
                probada = Red({**copia.equipos, quien.nombre: quien}, copia.hoy)
                for v in versiones:
                    if pide == "dns":
                        for d in (x for x in copia.equipos[hacia].direcciones() if x.version == v):
                            for proto in ("udp", "tcp"):
                                bien &= conectar(probada, quien, d, 53, proto=proto)[0] == "abre"
                    else:
                        anduvo, _, otro = pedir(probada, quien, pide, (v,))
                        bien &= anduvo and otro.nombre == hacia
                        # El DNS no tiene que dar, además, la dirección de otro equipo.
                        dadas, _ = preguntar(probada, quien, urlsplit(pide).hostname)
                        suyas = copia.equipos[hacia].direcciones()
                        bien &= all(d in suyas for ds in dadas.values() for d in ds if d.version == v)
            if not bien:
                malas.append(f"No se cumple la fila {numero}, desde {red}.")
    return malas


def pasa_de_mas(original, copia):
    """Interfaces por las que entra algo que ninguna fila permite. Prueba una muestra, no todo."""
    permitido = set()
    for _, desde, pide, hacia, versiones in original.filas:
        puerto = 53 if pide == "dns" else urlsplit(pide).port
        for d in copia.equipos[hacia].direcciones():
            for red in desde:
                for proto in (("udp", "tcp") if pide == "dns" else ("tcp",)):
                    if d.version in versiones:
                        permitido.add((red, d, proto, puerto))
    router = next(e for e in copia.equipos.values() if e.router)
    direcciones = {d for e in copia.equipos.values() for d in e.direcciones() if not d.is_loopback}
    puertos, propios = {22, 53, 80, 443, 41000}, {PUERTO_PROPIO, 53}
    for e in copia.equipos.values():
        puertos |= {p for _, _, p, _ in e.escucha}
    for condiciones, _ in router.reglas:
        for campo, _, valores in condiciones:
            if campo in ("origen", "destino"):
                direcciones |= {d for b in valores for d in (b[0], b[-1], b[b.num_addresses // 2])}
            elif campo in ("pdestino", "porigen"):
                borde = {x for r in valores for x in (r[0] - 1, r[0], r[-1], r[-1] + 1) if 0 < x < 65536}
                puertos |= borde
                propios |= borde
    for _, i in router.interfaces:
        direcciones |= {i.network[k] for k in (2, 99, 200)}
    direcciones |= {ipaddress.ip_address("192.0.2.9"), ipaddress.ip_address("2001:db8:ffff::9")}
    destinos = [(d, s[0]) for d in direcciones - set(router.direcciones()) if (s := router.ruta(d))]
    # El origen y el puerto propio cambian algo solo si alguna regla los mira.
    mira = {campo for condiciones, _ in router.reglas for campo, _, _ in condiciones}
    origenes = direcciones if "origen" in mira else {i.version: i.ip for _, i in router.interfaces}.values()
    propios = propios if "porigen" in mira else {PUERTO_PROPIO}
    estados = ("new", "invalid") if "estado" in mira else ("new",)
    malas = set()
    for entra in dict.fromkeys(r for r, _ in router.interfaces):
        for d, sale in destinos:
            for proto in ("tcp", "udp"):
                for puerto in puertos:
                    if sale == entra or (entra, d, proto, puerto) in permitido or entra in malas:
                        continue
                    if any(filtrar(router, Paquete(o, d, proto, q, puerto, estado), entra, sale) == "accept"
                           for o in origenes if o.version == d.version for q in propios for estado in estados):
                        malas.add(entra)
    return [f"Pasa algo que ninguna fila permite: entra por {r}." for r in sorted(malas)]


def comprobar(nombre):
    if not re.fullmatch(r"[\w-]+", nombre):
        raise Error("Va el nombre de la red, sin carpeta ni .txt.")
    original = leer(AQUI / "redes" / f"{nombre}.txt")
    if not original.filas:
        raise Error(f"{nombre} no tiene una tabla con la que comparar.")
    copia = leer(TRABAJO / f"{nombre}.txt")
    return lo_que_no_se_toca(original, copia) or (filas_que_fallan(original, copia) + pasa_de_mas(original, copia))


def preparar():
    TRABAJO.mkdir(exist_ok=True)
    for de in sorted((AQUI / "redes").glob("*.txt")):
        if not leer(de).filas:
            continue
        a = TRABAJO / de.name
        if a.exists():
            print(f"{a} ya está y no se toca.")
        else:
            shutil.copyfile(de, a)
            print(f"{a}, lista para trabajar.")


# ---------------------------------------------------------------- la línea de órdenes

def direccion(texto):
    try:
        return ipaddress.ip_address(texto)
    except ValueError:
        raise Error(f"«{texto}» no es una dirección IP.") from None


def main(a):
    versiones = (6, 4)
    if a and a[-1] in ("-4", "-6"):
        versiones = (int(a.pop()[1]),)
    orden, largo = (a[0] if a else ""), len(a)
    piden = {"pedir": 4, "nombre": 4, "ping": 4, "conectar": 5, "capturar": 6, "intentos": 3,
             "mostrar": 3, "comprobar": 2, "preparar": 1}
    if piden.get(orden) != largo or (len(versiones) == 1 and orden != "pedir"):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    if orden == "preparar":
        preparar()
        return 0
    if orden == "comprobar":
        malas = comprobar(a[1])
        print("\n".join(malas) or f"{a[1]}: se cumplen todas las filas y no pasa nada de más.")
        return 1 if malas else 0
    red = leer(a[1])
    if orden == "intentos":
        for v in ver_desde(intentos(red), punto(red, a[2])):
            print(reloj(v.cuando), v.texto)
        return 0
    equipo = red.equipo(a[2])
    if orden == "mostrar":
        print("\n".join(equipo.lineas))
        return 0
    if orden == "pedir":
        anduvo, mensaje, _ = pedir(red, equipo, a[3], versiones)
        print(mensaje)
        return 0 if anduvo else 1
    if orden == "nombre":
        dadas, problema = preguntar(red, equipo, a[3])
        for tipo, valores in dadas.items():
            print(f"{tipo:5}{', '.join(map(str, valores)) or '(sin registro)'}")
        if problema:
            print(problema)
        return 1 if problema else 0
    destino = direccion(a[3])
    if orden == "ping":
        que = ping(red, equipo, destino)
        print(que)
        return 0 if que.startswith("contesta") else 1
    if not a[4].isdecimal() or not 0 < int(a[4]) < 65536:
        raise Error("El puerto es un número entre 1 y 65535.")
    que, _, viaje = conectar(red, equipo, destino, int(a[4]))
    if orden == "conectar":
        print(que)
        return 0 if que == "abre" else 1
    vistas = ver_desde(viaje.vistas, punto(red, a[5]))
    print("\n".join(v.texto for v in vistas) or "(no pasó nada por ahí)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Error as error:
        print(error, file=sys.stderr)
        sys.exit(2)
    except BrokenPipeError:
        sys.exit(1)
