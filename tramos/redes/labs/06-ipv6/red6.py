#!/usr/bin/env python3
"""Calcula direcciones y recorridos de IPv6 a partir de redes escritas en texto.

No abre conexiones ni mira la red de la máquina: calcula, no observa.

    red6.py escribir DIRECCION...                 forma completa y forma fija
    red6.py formar PREFIJO mac MAC                parte final hecha con la MAC
    red6.py formar PREFIJO estable INTERFAZ CLAVE parte final con un hash
    red6.py formar PREFIJO temporal               parte final al azar
    red6.py direcciones RED EQUIPO                qué direcciones tiene y de dónde salen
    red6.py probar RED ORIGEN DESTINO             la ida y la vuelta
    red6.py pedir RED ORIGEN DESTINO PUERTO       un pedido a un programa, por nombre o dirección
    red6.py preparar                              arma una ronda en trabajo/
    red6.py comprobar ronda | red                 revisa trabajo/

Con --sin-ipv4 al principio, «direcciones», «probar» y «pedir» quitan antes IPv4
de todos los equipos.
"""
import hashlib
import ipaddress
import pathlib
import random
import secrets
import sys

SALTOS_MAXIMOS = 16
TRABAJO = pathlib.Path("trabajo")
LINK_LOCAL = ipaddress.ip_network("fe80::/64")


class Error(Exception):
    pass


# --- Direcciones ---------------------------------------------------------

def leer_mac(texto):
    partes = texto.lower().replace("-", ":").split(":")
    if len(partes) != 6 or not all(len(p) == 2 and set(p) <= set("0123456789abcdef") for p in partes):
        raise ValueError(f"{texto!r} no es una MAC")
    return bytes(int(p, 16) for p in partes)


def final_con_mac(mac):
    """RFC 4291, apéndice A: ff:fe en el medio y el segundo bit más bajo del primer byte, invertido."""
    return int.from_bytes(bytes([mac[0] ^ 2]) + mac[1:3] + b"\xff\xfe" + mac[3:], "big")


def final_estable(prefijo, interfaz, clave):
    """La idea del RFC 7217: un hash del prefijo, la interfaz y una clave secreta.

    No es el código de Linux: con los mismos datos, Linux da otros números.
    """
    datos = prefijo.network_address.packed[:8] + f"|{interfaz}|0|{clave}".encode()
    return int.from_bytes(hashlib.sha256(datos).digest()[-8:], "big")


def unir(prefijo, final):
    if prefijo.version != 6 or prefijo.prefixlen != 64:
        raise ValueError(f"{prefijo} no es un prefijo /64 de IPv6")
    return prefijo.network_address + final


# --- La red escrita en un archivo ------------------------------------------

class Interfaz:
    def __init__(self, nombre, cable, mac):
        self.nombre, self.cable, self.mac = nombre, cable, mac
        self.a_mano = []     # ip_interface
        self.anuncia = []    # prefijos
        self.anuncia_dns = []


class Equipo:
    def __init__(self, nombre, es_router):
        self.nombre, self.es_router = nombre, es_router
        self.interfaces = []
        self.reenvia = set()
        self.clave = None       # None: parte final con la MAC
        self.temporal = None
        self.rutas = []         # (red, siguiente salto, nombre de interfaz o None)
        self.dns = []
        self.escucha = []       # (dirección, puerto)


class Red:
    def __init__(self):
        self.equipos, self.nombres, self.ipv4 = {}, {}, True

    def routers_que_anuncian(self, cable):
        return [(e, i) for e in self.equipos.values() if e.es_router
                for i in e.interfaces if i.cable == cable and i.anuncia]

    def direcciones(self, equipo, interfaz):
        """Pares (ip_interface, de dónde sale)."""
        def final(prefijo):
            if equipo.clave is None:
                return final_con_mac(interfaz.mac)
            return final_estable(prefijo, interfaz.nombre, equipo.clave)

        manera = "hecha con la MAC" if equipo.clave is None else "estable y opaca"
        lista = [(ipaddress.ip_interface((unir(LINK_LOCAL, final(LINK_LOCAL)), 64)),
                  f"la arma el equipo solo, parte final {manera}")]
        for ip in interfaz.a_mano:
            if ip.version == 6 or self.ipv4:
                lista.append((ip, "puesta a mano"))
        if not equipo.es_router:
            for router, suya in self.routers_que_anuncian(interfaz.cable):
                for prefijo in suya.anuncia:
                    lista.append((ipaddress.ip_interface((unir(prefijo, final(prefijo)), 64)),
                                  f"prefijo que anuncia {router.nombre}, parte final {manera}"))
                    if equipo.temporal is not None:
                        lista.append((ipaddress.ip_interface((unir(prefijo, equipo.temporal), 64)),
                                      f"prefijo que anuncia {router.nombre}, parte final temporal"))
        return lista

    def tiene(self, equipo, ip):
        return any(ip == propia.ip for i in equipo.interfaces for propia, _ in self.direcciones(equipo, i))

    def vecino(self, cable, ip):
        for equipo in self.equipos.values():
            for i in equipo.interfaces:
                if i.cable == cable and any(ip == propia.ip for propia, _ in self.direcciones(equipo, i)):
                    return equipo, i
        return None

    def tabla(self, equipo, version):
        """Filas (red, siguiente salto o None, interfaz)."""
        filas = []
        for i in equipo.interfaces:
            for ip, _ in self.direcciones(equipo, i):
                if ip.version == version and not ip.ip.is_link_local:
                    filas.append((ip.network, None, i))
            if version == 6 and not equipo.es_router:
                for router, suya in self.routers_que_anuncian(i.cable):
                    filas.append((ipaddress.ip_network("::/0"), self.direcciones(router, suya)[0][0].ip, i))
        for red, salto, nombre in equipo.rutas:
            if red.version != version or (version == 4 and not self.ipv4):
                continue
            for i in equipo.interfaces:
                conectada = any(salto in ip.network for ip, _ in self.direcciones(equipo, i)
                                if ip.version == version)
                if conectada and nombre in (None, i.nombre):
                    filas.append((red, salto, i))
                    break
        return filas

    def dns_de(self, equipo):
        lista = list(equipo.dns)
        if not equipo.es_router:
            for i in equipo.interfaces:
                for _, suya in self.routers_que_anuncian(i.cable):
                    lista += suya.anuncia_dns
        return lista


def leer(ruta):
    red, equipo, interfaz = Red(), None, None
    for numero, linea in enumerate(pathlib.Path(ruta).read_text("utf-8").splitlines(), 1):
        partes = linea.split("#")[0].split()
        if not partes:
            continue
        orden, resto = partes[0], partes[1:]
        try:
            if orden in ("equipo", "router") and len(resto) == 1:
                if resto[0] in red.equipos:
                    raise ValueError("nombre repetido")
                equipo = red.equipos[resto[0]] = Equipo(resto[0], orden == "router")
                interfaz = None
            elif orden == "nombre" and len(resto) == 2:
                red.nombres.setdefault(resto[0].lower(), []).append(ipaddress.ip_address(resto[1]))
            elif equipo is None:
                raise ValueError("falta un equipo antes")
            elif orden == "interfaz" and len(resto) == 3:
                interfaz = Interfaz(resto[0], resto[1], leer_mac(resto[2]))
                equipo.interfaces.append(interfaz)
            elif orden == "ip" and len(resto) == 1 and interfaz:
                if "/" not in resto[0]:
                    raise ValueError("falta el prefijo, como /64")
                interfaz.a_mano.append(ipaddress.ip_interface(resto[0]))
            elif orden == "anuncia" and len(resto) == 1 and interfaz and equipo.es_router:
                prefijo = ipaddress.ip_network(resto[0])
                unir(prefijo, 0)
                interfaz.anuncia.append(prefijo)
            elif orden == "anuncia-dns" and len(resto) == 1 and interfaz and equipo.es_router:
                interfaz.anuncia_dns.append(ipaddress.IPv6Address(resto[0]))
            elif orden == "reenvia" and resto and set(resto) <= {"ipv4", "ipv6"}:
                equipo.reenvia = {int(v[-1]) for v in resto}
            elif orden == "final" and resto == ["mac"]:
                equipo.clave = None
            elif orden == "final" and len(resto) == 2 and resto[0] == "estable":
                equipo.clave = resto[1]
            elif orden == "temporal" and len(resto) == 1:
                equipo.temporal = int(ipaddress.IPv6Address("::" + resto[0]))
            elif orden == "ruta" and len(resto) == 3 and resto[1] == "via":
                salto, _, nombre = resto[2].partition("%")
                salto = ipaddress.ip_address(salto)
                if salto.version == 6 and salto.is_link_local and not nombre:
                    raise ValueError("a una link-local le falta la interfaz, como %eth0")
                equipo.rutas.append((ipaddress.ip_network(resto[0]), salto, nombre or None))
            elif orden == "dns" and len(resto) == 1:
                equipo.dns.append(ipaddress.ip_address(resto[0]))
            elif orden == "escucha" and len(resto) == 2:
                equipo.escucha.append((ipaddress.ip_address(resto[0]), int(resto[1])))
            else:
                raise ValueError("no se entiende")
        except ValueError as error:
            raise Error(f"{ruta}, línea {numero}: {linea.strip()!r}: {error}") from None
    vistas = {}
    for e in red.equipos.values():
        if not e.interfaces:
            raise Error(f"{ruta}: a {e.nombre!r} le falta una línea «interfaz»")
        for i in e.interfaces:
            for ip, _ in red.direcciones(e, i):
                otro = vistas.setdefault((i.cable, ip.ip), (e, i))
                if otro != (e, i):
                    raise Error(f"{ruta}: {ip.ip} está repetida en el cable {i.cable}: {otro[0].nombre} y {e.nombre}")
    return red


# --- Recorridos --------------------------------------------------------------

def separar(texto):
    """«fe80::1%eth0» -> (dirección, "eth0")."""
    direccion, _, zona = texto.partition("%")
    try:
        return ipaddress.ip_address(direccion), zona or None
    except ValueError:
        raise Error(f"{texto!r} no es una dirección IP") from None


def equipo_de(red, nombre):
    if nombre not in red.equipos:
        raise Error(f"no hay un equipo {nombre!r}; están: {', '.join(red.equipos)}")
    return red.equipos[nombre]


def viaje(red, origen, destino, zona):
    """Sigue un paquete. Devuelve (equipo que lo recibe o None, interfaz de entrada, interfaz de salida, pasos)."""
    if red.tiene(origen, destino):
        return origen, None, None, [f"{origen.nombre}: es para él"]
    if destino.is_link_local:
        if zona is None:
            return None, None, None, [f"{origen.nombre}: falta decir por qué interfaz, como {destino}%eth0"]
        salida = next((i for i in origen.interfaces if i.nombre == zona), None)
        if salida is None:
            return None, None, None, [f"{origen.nombre}: no tiene una interfaz {zona}"]
        pasos = [f"{origen.nombre}: lo entrega en el cable {salida.cable}, sin router"]
        otro = red.vecino(salida.cable, destino)
        if otro is None:
            return None, None, salida, pasos + [f"nadie en el cable {salida.cable} tiene {destino}"]
        return otro[0], otro[1], salida, pasos + [f"{otro[0].nombre}: es para él"]
    actual, entrada, primera, pasos = origen, None, None, []
    for _ in range(SALTOS_MAXIMOS):
        if red.tiene(actual, destino):
            return actual, entrada, primera, pasos + [f"{actual.nombre}: es para él"]
        if actual is not origen and destino.version not in actual.reenvia:
            return None, None, primera, pasos + [f"{actual.nombre}: no es para él y no reenvía IPv{destino.version}"]
        filas = [f for f in red.tabla(actual, destino.version) if destino in f[0]]
        if not filas:
            return None, None, primera, pasos + [f"{actual.nombre}: no tiene ruta de IPv{destino.version} hacia {destino}"]
        fila = max(filas, key=lambda f: f[0].prefixlen)
        salto = fila[1] or destino
        zona_salto = f"%{fila[2].nombre}" if salto.is_link_local else ""
        pasos.append(f"{actual.nombre}: {fila[0]} " + (f"via {salto}{zona_salto}" if fila[1] else "conectada"))
        primera = primera or fila[2]
        otro = red.vecino(fila[2].cable, salto)
        if otro is None:
            return None, None, primera, pasos + [f"nadie en el cable {fila[2].cable} tiene {salto}"]
        actual, entrada = otro
    return None, None, primera, pasos + [f"sigue dando vueltas después de {SALTOS_MAXIMOS} saltos"]


def direccion_de_salida(red, equipo, interfaz, destino):
    """Con qué dirección sale un pedido: mismo alcance que el destino y, si hay, la temporal."""
    if interfaz is None:
        return destino
    propias = [(ip.ip, texto) for ip, texto in red.direcciones(equipo, interfaz) if ip.version == destino.version]
    if destino.version == 6:
        mismas = [p for p in propias if p[0].is_link_local == destino.is_link_local]
        propias = sorted(mismas or propias, key=lambda p: "temporal" not in p[1])
    return propias[0][0] if propias else None


def ida_y_vuelta(red, origen, destino, zona):
    """Devuelve (equipo que recibe, si vuelve la respuesta, renglones)."""
    recibe, entrada, salida, pasos = viaje(red, origen, destino, zona)
    renglones = [f"IDA: de {origen.nombre} a {destino}" + (f"%{zona}" if zona else "")] + ["   " + p for p in pasos]
    if recibe is None:
        return None, False, renglones + ["   NO LLEGA"]
    renglones.append("   LLEGA")
    if recibe is origen:
        return recibe, True, renglones
    desde = direccion_de_salida(red, origen, salida, destino)
    if desde is None:
        return recibe, False, renglones + [f"{origen.nombre} no tiene una dirección de IPv{destino.version} para salir"]
    llega, _, _, pasos = viaje(red, recibe, desde, entrada.nombre if desde.is_link_local else None)
    renglones += [f"VUELTA: de {recibe.nombre} a {desde}"] + ["   " + p for p in pasos]
    renglones.append("   LLEGA" if llega is origen else "   NO LLEGA")
    return recibe, llega is origen, renglones


def acepta(equipo, destino, puerto):
    """0.0.0.0 acepta IPv4; en este programa, :: acepta solo IPv6."""
    return any(p == puerto and (d == destino or (d.is_unspecified and d.version == destino.version))
               for d, p in equipo.escucha)


def buscar_nombre(red, origen, nombre):
    """Pregunta a cada servidor de nombres, en orden, hasta que uno conteste."""
    servidores, renglones = red.dns_de(origen), []
    if not servidores:
        renglones.append(f"NOMBRE: {origen.nombre} no tiene a quién preguntarle")
    for servidor in servidores:
        recibe, vuelve, _ = ida_y_vuelta(red, origen, servidor, None)
        if vuelve and acepta(recibe, servidor, 53):
            respuesta = sorted(red.nombres.get(nombre.lower(), []), key=lambda d: -d.version)
            texto = ", ".join(map(str, respuesta)) or "no tiene direcciones"
            return respuesta, renglones + [f"NOMBRE: {servidor} contesta: {texto}"]
        renglones.append(f"NOMBRE: {servidor} no contesta")
    return [], renglones


def pedir(red, origen, destino, puerto):
    """Devuelve (equipo que atendió o None, renglones). Prueba primero IPv6."""
    try:
        opciones, renglones = [separar(destino)], []
    except Error:
        encontradas, renglones = buscar_nombre(red, origen, destino)
        opciones = [(d, None) for d in encontradas]
    for direccion, zona in opciones:
        recibe, vuelve, recorrido = ida_y_vuelta(red, origen, direccion, zona)
        renglones += recorrido
        if recibe is None:
            renglones.append(f"PUERTO {puerto}: el pedido no llegó")
        else:
            si = acepta(recibe, direccion, puerto)
            renglones.append(f"PUERTO {puerto}: {recibe.nombre} " + ("acepta" if si else "rechaza")
                             + ("" if vuelve else f", pero {origen.nombre} no se entera"))
            if si and vuelve:
                return recibe, renglones + [f"ANDA, por {direccion}"]
    return None, renglones + ["NO ANDA"]


# --- La ronda ------------------------------------------------------------------

def completa(numeros):
    return ":".join(f"{n:04x}" for n in numeros)


def orden_preparar():
    if TRABAJO.is_symlink() or TRABAJO.exists():
        raise Error("ya hay una carpeta trabajo/: guardala con otro nombre o borrala")
    azar = random.Random()
    corto = lambda: azar.randint(0x1, 0xff)
    largo = lambda: azar.randint(0x1000, 0xffff)
    base = [0x2001, 0xdb8]
    macs = [bytes([0, 0, 0x5e, 0, 0x53, n]) for n in azar.sample(range(0x10, 0x100), 4)]
    mac = lambda m: ":".join(f"{b:02x}" for b in m)
    abreviar = [base + [0, 0, corto(), 0, 0, corto()],
                base + [0, largo(), 0, 0, 0, corto()],
                base + [corto(), 0, largo(), corto(), largo(), largo()]]
    azar.shuffle(abreviar)
    entera = ipaddress.IPv6Address(completa(base + [corto(), 0, 0, 0, largo(), corto()]))
    prefijo = lambda: ipaddress.ip_network((completa(base + [corto(), corto(), 0, 0, 0, 0]), 64))
    casos = [(unir(prefijo(), final_con_mac(macs[1])), macs[1]),
             (unir(prefijo(), final_con_mac(macs[2])), macs[3]),
             (unir(prefijo(), azar.getrandbits(64) | 1 << 62), macs[1])]
    azar.shuffle(casos)
    lineas = [f"abreviar {completa(n)}" for n in abreviar] + [f"completar {entera}", f"link-local {mac(macs[0])}"]
    lineas += [f"sale-de-la-mac {d} {mac(m)}" for d, m in casos]
    lineas = [f"{letra} {linea}" for letra, linea in zip("abcdefgh", lineas)]
    inmobiliaria = pathlib.Path("redes/inmobiliaria.txt").read_text("utf-8")
    TRABAJO.mkdir()
    (TRABAJO / "ronda.txt").write_text(
        "# abreviar: la forma fija. completar: los ocho grupos de cuatro cifras.\n"
        "# link-local: la que arma un equipo con esa MAC. sale-de-la-mac: si o no.\n"
        + "\n".join(lineas) + "\n", "utf-8")
    (TRABAJO / "respuestas.txt").write_text(
        "# Completá a mano, mirando trabajo/ronda.txt.\n" + "".join(f"{x} = \n" for x in "abcdefgh"), "utf-8")
    (TRABAJO / "inmobiliaria.txt").write_text(inmobiliaria, "utf-8")
    print("Listo: leé trabajo/ronda.txt y completá trabajo/respuestas.txt a mano.")


def revisar(tarea, datos, respuesta):
    """Devuelve «bien» o qué revisar, sin dar la respuesta."""
    if not respuesta:
        return "sin contestar"
    if tarea == "sale-de-la-mac":
        clara = {"si": True, "sí": True, "yes": True, "no": False}.get(respuesta.lower())
        if clara is None:
            return "no se entiende; escribí si o no"
        final = int(ipaddress.IPv6Address(datos[0])) & (1 << 64) - 1
        return "bien" if clara == (final == final_con_mac(leer_mac(datos[1]))) else "revisala; compará la mitad final con la MAC, byte por byte"
    try:
        dada = ipaddress.IPv6Address(respuesta.split("%")[0].split("/")[0])
    except ValueError:
        return "no es una dirección IPv6: contá los grupos y los «::»"
    if tarea == "link-local":
        buena = unir(LINK_LOCAL, final_con_mac(leer_mac(datos[0])))
        return "bien" if dada == buena else "revisala; mirá el ff:fe del medio y el primer byte"
    buena = ipaddress.IPv6Address(datos[0])
    if dada != buena:
        return "es otra dirección"
    if tarea == "abreviar":
        return "bien" if respuesta == buena.compressed else "es la misma dirección, pero no es la forma fija"
    return "bien" if respuesta.lower() == buena.exploded else "es la misma dirección, pero no está completa"


def comprobar_ronda():
    tareas = {}
    for linea in (TRABAJO / "ronda.txt").read_text("utf-8").splitlines():
        if linea and not linea.startswith("#"):
            letra, tarea, *datos = linea.split()
            tareas[letra] = (tarea, datos)
    respuestas = {}
    for linea in (TRABAJO / "respuestas.txt").read_text("utf-8").splitlines():
        if "=" in linea and not linea.startswith("#"):
            letra, valor = (parte.strip() for parte in linea.split("=", 1))
            respuestas[letra] = valor
    bien = 0
    for letra, (tarea, datos) in tareas.items():
        resultado = revisar(tarea, datos, respuestas.get(letra, ""))
        bien += resultado == "bien"
        print(f"{letra}: {resultado}")
    print(f"Ronda: {bien} de {len(tareas)}")
    return len(tareas) == 8 and bien == 8


def comprobar_red():
    original, mia = leer("redes/inmobiliaria.txt"), leer(TRABAJO / "inmobiliaria.txt")

    def aparatos(red):
        return {(e.nombre, e.es_router, i.nombre, i.cable, i.mac) for e in red.equipos.values() for i in e.interfaces}

    if aparatos(original) != aparatos(mia):
        print("Red: cambiaste equipos, cables o MAC; la reparación no los necesita")
        return False
    bien = True
    recepcion = equipo_de(mia, "recepcion")
    viejas = [d for d in original.nombres["contratos.inmo.test"] if d.version == 4]
    if pedir(mia, recepcion, str(viejas[0]), 8080)[0] is not mia.equipos["contratos"]:
        print("Red: por IPv4, el pedido de recepcion a contratos dejó de andar")
        bien = False
    mia.ipv4 = False
    if pedir(mia, recepcion, "contratos.inmo.test", 8080)[0] is not mia.equipos["contratos"]:
        print("Red: sin IPv4, el pedido de recepcion a contratos.inmo.test todavía no anda")
        bien = False
    if bien:
        print("Red: bien")
    return bien


# --- Órdenes -----------------------------------------------------------------

def orden_escribir(*textos):
    for texto in textos:
        direccion, zona = separar(texto)
        if direccion.version != 6:
            raise Error(f"{texto!r} es una dirección de IPv4")
        print(f"{direccion.exploded}\n   forma fija: {direccion.compressed}")
        if zona:
            print(f"   interfaz:   {zona}")


def orden_formar(prefijo, metodo, *datos):
    try:
        prefijo = ipaddress.ip_network(prefijo)
        if metodo == "mac" and len(datos) == 1:
            final = final_con_mac(leer_mac(datos[0]))
        elif metodo == "estable" and len(datos) == 2:
            final = final_estable(prefijo, *datos)
        elif metodo == "temporal" and not datos:
            final = secrets.randbits(64)
        else:
            raise Error("el método es «mac MAC», «estable INTERFAZ CLAVE» o «temporal»")
        print(unir(prefijo, final))
    except ValueError as error:
        raise Error(error) from None


def orden_direcciones(red, nombre):
    equipo = equipo_de(red, nombre)
    for i in equipo.interfaces:
        print(f"{nombre} {i.nombre}, cable {i.cable}, MAC {':'.join(f'{b:02x}' for b in i.mac)}")
        for ip, texto in red.direcciones(equipo, i):
            print(f"   {ip}: {texto}")


def orden_probar(red, origen, destino):
    direccion, zona = separar(destino)
    print("\n".join(ida_y_vuelta(red, equipo_de(red, origen), direccion, zona)[2]))


def orden_pedir(red, origen, destino, puerto):
    if not puerto.isdigit():
        raise Error(f"{puerto!r} no es un puerto")
    print("\n".join(pedir(red, equipo_de(red, origen), destino, int(puerto))[1]))


def orden_comprobar(que):
    if que not in ("ronda", "red"):
        raise Error("se comprueba «ronda» o «red»")
    return 0 if (comprobar_ronda() if que == "ronda" else comprobar_red()) else 1


ORDENES = {"escribir": (orden_escribir, 1, 99), "formar": (orden_formar, 2, 4),
           "direcciones": (orden_direcciones, 2, 2), "probar": (orden_probar, 3, 3),
           "pedir": (orden_pedir, 4, 4), "preparar": (orden_preparar, 0, 0),
           "comprobar": (orden_comprobar, 1, 1)}


def principal(argumentos):
    sin_ipv4 = argumentos[:1] == ["--sin-ipv4"]
    argumentos = argumentos[sin_ipv4:]
    orden = argumentos[0] if argumentos else ""
    funcion, minimo, maximo = ORDENES.get(orden, (None, 0, 0))
    con_red = orden in ("direcciones", "probar", "pedir")
    if funcion is None or not minimo <= len(argumentos) - 1 <= maximo or (sin_ipv4 and not con_red):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        datos = argumentos[1:]
        if con_red:
            datos[0] = leer(datos[0])
            datos[0].ipv4 = not sin_ipv4
        return funcion(*datos) or 0
    except (Error, OSError) as error:
        print(f"red6.py: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
