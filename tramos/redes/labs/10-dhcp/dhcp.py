#!/usr/bin/env python3
"""Arma y lee mensajes DHCP escritos en texto, y calcula qué anda con lo entregado.

No abre conexiones ni mira la red de la máquina: calcula, no observa.

    dhcp.py leer ARCHIVO [N]                 muestra los mensajes de un archivo, o solo el N
    dhcp.py intercambio RED CLIENTE          los mensajes entre un cliente y el servidor
    dhcp.py probar RED CLIENTE               qué recibió y a qué destinos llega
    dhcp.py tiempos DURACION [DESDE HASTA]   la renovación, con el servidor callado entre dos horas
    dhcp.py guardar RED CLIENTE CARPETA      los mensajes en mensajes.txt y mensajes.pcap
    dhcp.py preparar                         arma una ronda y la red de la parte 5 en trabajo/
    dhcp.py comprobar ronda|red              revisa trabajo/
"""
import ipaddress
import pathlib
import random
import re
import struct
import sys
import zlib

AQUI = pathlib.Path(__file__).resolve().parent
TRABAJO = pathlib.Path("trabajo")
TIPOS = {1: "DISCOVER", 2: "OFFER", 3: "REQUEST", 4: "DECLINE", 5: "ACK", 6: "NAK", 7: "RELEASE", 8: "INFORM"}
OPCIONES = {1: "máscara", 3: "router", 6: "servidores DNS", 50: "dirección pedida", 51: "duración",
            53: "tipo de mensaje", 54: "servidor", 55: "datos que pide", 58: "renovar (T1)", 59: "volver a pedir (T2)"}
MARCA = bytes([99, 130, 83, 99])  # con estos cuatro bytes empiezan las opciones
CERO, TODOS = ipaddress.ip_address("0.0.0.0"), ipaddress.ip_address("255.255.255.255")
MAC_TODOS = "ff:ff:ff:ff:ff:ff"
MINIMO = 300  # el mensaje se completa con ceros hasta este largo, como en BOOTP
SECCION_DHCP = ("rango", "mascara", "router", "dns", "duracion")


class Error(Exception):
    pass


# ---- Duraciones

def segundos(texto):
    partes = re.fullmatch(r"(\d+)\s*(h|hs|horas?|m|min|minutos?|s|seg|segundos?)?", texto.strip().lower())
    if not partes:
        raise ValueError(f"no se entiende la duración {texto!r}; va como 8h, 90m o 3600")
    return int(partes[1]) * {"h": 3600, "m": 60, "s": 1}[(partes[2] or "s")[0]]


def en_horas(total):
    total = round(total)
    partes = ((total // 3600, "h"), (total % 3600 // 60, "min"), (total % 60, "s"))
    return " ".join(f"{valor} {unidad}" for valor, unidad in partes if valor) or "0 s"


# ---- La red en texto

class Red:
    def __init__(self):
        self.prefijo = None
        self.equipos = {}      # nombre: (dirección, dirección física, reenvía)
        self.clientes = {}     # nombre: dirección física
        self.afuera = {}       # nombre: dirección en otra red
        self.nombres = {}      # nombre de DNS: dirección
        self.resuelven = []    # quiénes contestan consultas de nombres
        self.libres = None     # entre qué direcciones se sabe que no hay ninguna puesta a mano
        self.servidor = None   # dirección del servidor DHCP, o None si nadie contesta
        self.entrega = {}      # lo que está escrito en la sección del servidor
        self.tienen = {}       # cliente: configuración que recibió antes
        self.fijo = []         # las líneas que describen la red, sin lo que se puede reparar

    def quien(self, direccion):
        return next((n for n, datos in self.equipos.items() if datos[0] == direccion), None)


def ip(texto):
    return ipaddress.ip_address(texto)


def mac(texto):
    if not re.fullmatch(r"([0-9a-f]{2}:){5}[0-9a-f]{2}", texto):
        raise ValueError(f"{texto!r} no es una dirección física como 00:00:5e:00:53:21")
    return texto


def largo_de_mascara(mascara):
    """De 255.255.255.0 a 24. Rechaza una máscara con ceros en el medio."""
    bits = f"{int(ip(str(mascara))):032b}"
    if "01" in bits:
        raise ValueError(f"{mascara} no es una máscara: los unos van todos juntos al principio")
    return bits.count("1")


def leer_red(ruta):
    red = Red()
    for numero, linea in enumerate(pathlib.Path(ruta).read_text("utf-8").splitlines(), 1):
        partes = linea.split("#")[0].split()
        if not partes:
            continue
        clave, datos = partes[0], partes[1:]
        try:
            if clave == "red" and len(datos) == 1:
                red.prefijo = ipaddress.ip_network(datos[0])
            elif clave == "equipo" and (len(datos) == 3 or len(datos) == 4 and datos[3] == "reenvia"):
                red.equipos[datos[0]] = (ip(datos[1]), mac(datos[2]), len(datos) == 4)
            elif clave == "cliente" and len(datos) == 2:
                red.clientes[datos[0]] = mac(datos[1])
            elif clave == "afuera" and len(datos) == 2:
                red.afuera[datos[0]] = ip(datos[1])
            elif clave == "nombre" and len(datos) == 2:
                red.nombres[datos[0]] = ip(datos[1])
            elif clave == "resuelve" and len(datos) == 1:
                red.resuelven.append(ip(datos[0]))
            elif clave == "libres" and len(datos) == 2:
                red.libres = (ip(datos[0]), ip(datos[1]))
            elif clave == "dhcp" and len(datos) == 1:
                red.servidor = ip(datos[0])
            elif clave == "rango" and len(datos) == 2 and ip(datos[0]) <= ip(datos[1]):
                red.entrega[clave] = (ip(datos[0]), ip(datos[1]))
            elif clave == "mascara" and len(datos) == 1:
                red.entrega[clave] = largo_de_mascara(datos[0])
            elif clave in ("router", "dns") and datos:
                red.entrega[clave] = [ip(d) for d in datos]
            elif clave == "duracion" and datos:
                red.entrega[clave] = segundos(" ".join(datos))
                if not 0 < red.entrega[clave] < 2 ** 32:
                    raise ValueError("la duración no entra en la opción")
            elif clave == "tiene" and len(datos) == 6 and datos[2] == "router" and datos[4] == "dns":
                direccion = ipaddress.ip_interface(datos[1])
                red.tienen[datos[0]] = {"direccion": direccion.ip, "largo": direccion.network.prefixlen,
                                        "router": [ip(datos[3])], "dns": [ip(datos[5])]}
            else:
                raise ValueError("no se entiende")
        except ValueError as error:
            raise Error(f"{ruta}, línea {numero}: {linea.strip()!r}: {error}") from None
        if clave not in SECCION_DHCP and clave != "tiene":
            red.fijo.append(" ".join(partes))
    if red.prefijo is None:
        raise Error(f"{ruta}: falta la línea «red»")
    if red.servidor:
        faltan = [clave for clave in ("rango", "mascara", "duracion") if clave not in red.entrega]
        if faltan:
            raise Error(f"{ruta}: al servidor le falta {', '.join(faltan)}")
        if red.quien(red.servidor) is None:
            raise Error(f"{ruta}: ningún equipo tiene la dirección del servidor, {red.servidor}")
    return red


def cliente_de(red, nombre):
    if nombre not in red.clientes:
        raise Error(f"no hay un cliente {nombre!r}; están: {', '.join(red.clientes)}")
    return red.clientes[nombre]


def repartir(red):
    """Qué dirección le toca a cada cliente, en el orden en que están escritos."""
    usadas = {datos["direccion"] for datos in red.tienen.values()}
    usadas |= {datos[0] for datos in red.equipos.values()}
    tocan = {}
    if red.servidor:
        desde, hasta = red.entrega["rango"]
        libres = (ip(n) for n in range(int(desde), int(hasta) + 1))
        for nombre in red.clientes:
            if nombre not in red.tienen:
                tocan[nombre] = next((d for d in libres if d not in usadas), None)
    return tocan


def configuracion(red, nombre):
    """Lo que usa un cliente: lo que ya tenía, lo que le entregan ahora o None."""
    if nombre in red.tienen:
        return red.tienen[nombre]
    direccion = repartir(red).get(nombre)
    if direccion is None:
        return None
    return {"direccion": direccion, "largo": red.entrega["mascara"],
            "router": red.entrega.get("router", []), "dns": red.entrega.get("dns", [])}


# ---- Los bytes

def suma(datos):
    """Checksum de internet: complemento a uno de la suma de a 16 bits."""
    datos += b"\0" * (len(datos) % 2)
    total = sum(struct.unpack(f"!{len(datos) // 2}H", datos))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return total ^ 0xFFFF


def en_bytes(fisica):
    return bytes.fromhex(fisica.replace(":", ""))


def armar(tipo, fisica, opciones, *, xid, asignada=CERO, de=CERO, para=TODOS, de_fisica=None, relleno=MINIMO):
    """Una trama con un mensaje DHCP. Las opciones son pares (código, bytes)."""
    pedido = tipo in (1, 3)
    mensaje = struct.pack("!BBBBIHH4s4s4s4s16s64s128s", 1 if pedido else 2, 1, 6, 0, xid, 0, 0,
                          CERO.packed, asignada.packed, CERO.packed, CERO.packed, en_bytes(fisica), b"", b"")
    mensaje += MARCA + bytes([53, 1, tipo])
    for codigo, valor in opciones:
        mensaje += bytes([codigo, len(valor)]) + valor
    mensaje = (mensaje + b"\xff").ljust(relleno, b"\0")
    puertos = (68, 67) if pedido else (67, 68)
    udp = struct.pack("!HHHH", *puertos, 8 + len(mensaje), 0) + mensaje
    control = suma(de.packed + para.packed + struct.pack("!BBH", 0, 17, len(udp)) + udp) or 0xFFFF
    udp = udp[:6] + struct.pack("!H", control) + udp[8:]
    cabecera = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(udp), 0, 0, 64, 17, 0, de.packed, para.packed)
    cabecera = cabecera[:10] + struct.pack("!H", suma(cabecera)) + cabecera[12:]
    destino = MAC_TODOS if para == TODOS else fisica
    return en_bytes(destino) + en_bytes(fisica if pedido else de_fisica) + b"\x08\x00" + cabecera + udp


def lista(direcciones):
    return b"".join(d.packed for d in direcciones)


def intercambio(red, nombre):
    """Las tramas del intercambio. Si nadie puede entregar una dirección, solo el DISCOVER."""
    fisica = cliente_de(red, nombre)
    xid = zlib.crc32(nombre.encode())  # un cliente de verdad lo elige al azar
    pide = (55, bytes([1, 3, 6]))
    tramas = [armar(1, fisica, [pide], xid=xid)]
    direccion = repartir(red).get(nombre)
    if direccion is None:
        return tramas
    de, de_fisica, _ = red.equipos[red.quien(red.servidor)]
    dura = red.entrega["duracion"]
    entrega = [(54, de.packed), (51, struct.pack("!I", dura)), (58, struct.pack("!I", dura // 2)),
               (59, struct.pack("!I", dura * 7 // 8)),
               (1, ipaddress.ip_network(f"0.0.0.0/{red.entrega['mascara']}").netmask.packed)]
    entrega += [(codigo, lista(red.entrega[clave])) for codigo, clave in ((3, "router"), (6, "dns")) if clave in red.entrega]
    respuesta = {"xid": xid, "asignada": direccion, "de": de, "para": direccion, "de_fisica": de_fisica}
    return tramas + [armar(2, fisica, entrega, **respuesta),
                     armar(3, fisica, [(54, de.packed), (50, direccion.packed), pide], xid=xid),
                     armar(5, fisica, entrega, **respuesta)]


def fisica_en_texto(datos):
    return ":".join(f"{b:02x}" for b in datos)


def abrir(trama):
    """Separa una trama en campos y opciones. Avisa si no es un mensaje DHCP."""
    if len(trama) < 34 or trama[12:14] != b"\x08\x00" or trama[23] != 17:
        raise Error("no es una trama de Ethernet con IPv4 y UDP")
    inicio = 14 + (trama[14] & 15) * 4
    puertos = struct.unpack("!HH", trama[inicio:inicio + 4])
    mensaje = trama[inicio + 8:14 + struct.unpack("!H", trama[16:18])[0]]
    if len(mensaje) < 240 or mensaje[236:240] != MARCA:
        raise Error("no es un mensaje DHCP: faltan los bytes 63 82 53 63 delante de las opciones")
    opciones, i = [], 240
    while i < len(mensaje) and mensaje[i] != 255:
        if mensaje[i] == 0:
            i += 1
            continue
        if i + 1 >= len(mensaje) or i + 2 + mensaje[i + 1] > len(mensaje):
            raise Error(f"la opción {mensaje[i]} dice un largo que no entra en el mensaje")
        opciones.append((mensaje[i], mensaje[i + 2:i + 2 + mensaje[i + 1]]))
        i += 2 + mensaje[i + 1]
    if i >= len(mensaje):
        raise Error("falta el byte ff que cierra las opciones")
    return {"destino": fisica_en_texto(trama[:6]), "origen": fisica_en_texto(trama[6:12]),
            "de": ip(trama[26:30]), "para": ip(trama[30:34]), "puertos": puertos,
            "xid": mensaje[4:8].hex(), "ciaddr": ip(mensaje[12:16]), "yiaddr": ip(mensaje[16:20]),
            "chaddr": fisica_en_texto(mensaje[28:34]), "opciones": opciones}


def explicar(codigo, valor):
    if codigo == 53 and len(valor) == 1:
        return TIPOS.get(valor[0], "desconocido")
    if codigo in (51, 58, 59) and len(valor) == 4:
        numero = int.from_bytes(valor, "big")
        return f"{numero} s ({en_horas(numero)})"
    if codigo == 1 and len(valor) == 4:
        return f"{ip(valor)} (/{largo_de_mascara(ip(valor))})"
    if codigo in (3, 6, 50, 54) and valor and len(valor) % 4 == 0:
        return ", ".join(str(ip(valor[i:i + 4])) for i in range(0, len(valor), 4))
    if codigo == 55:
        return "opciones " + ", ".join(map(str, valor))
    return valor.hex(" ")


def mostrar(numero, trama):
    m = abrir(trama)
    tipo = next((explicar(c, v) for c, v in m["opciones"] if c == 53), "sin tipo")
    print(f"Mensaje {numero}: {tipo}")
    print(f"   Ethernet  {m['origen']} > {m['destino']}")
    print(f"   IP        {m['de']} > {m['para']}")
    print(f"   UDP       {m['puertos'][0]} > {m['puertos'][1]}")
    print(f"   xid {m['xid']}   ciaddr {m['ciaddr']}   yiaddr {m['yiaddr']}   chaddr {m['chaddr']}")
    for codigo, valor in m["opciones"]:
        print(f"   opción {codigo:<3} {OPCIONES.get(codigo, 'otra')}: {explicar(codigo, valor)}")


def en_hexadecimal(tramas, titulo):
    """Con la forma de tcpdump -xx."""
    salida = [f"# {titulo}", "# Armado con dhcp.py. No se capturó en una red."]
    for numero, trama in enumerate(tramas, 1):
        salida += ["", f"Mensaje {numero}, {len(trama)} bytes"]
        for i in range(0, len(trama), 16):
            fila = trama[i:i + 16].hex()
            salida.append(f"\t0x{i:04x}:  " + " ".join(fila[j:j + 4] for j in range(0, len(fila), 4)))
    return "\n".join(salida) + "\n"


def leer_tramas(ruta):
    tramas = []
    for linea in pathlib.Path(ruta).read_text("utf-8").splitlines():
        if linea.startswith("Mensaje"):
            tramas.append(b"")
        elif linea.strip().startswith("0x") and tramas:
            try:
                tramas[-1] += bytes.fromhex(linea.split(":", 1)[1])
            except (ValueError, IndexError):
                raise Error(f"{ruta}: no se entiende {linea.strip()!r}") from None
    if not tramas:
        raise Error(f"{ruta}: no hay ningún mensaje")
    return tramas


# ---- Qué anda con lo entregado

def llegar(red, nombre, usa, destino):
    """Devuelve (llega, explicación). Mira la ida: supone que el resto de la red sabe volver."""
    propia = ipaddress.ip_network(f"{usa['direccion']}/{usa['largo']}", strict=False)
    vecinos = {datos[0] for datos in red.equipos.values()}
    if destino in propia:
        if destino in vecinos:
            return True, "está en su red: se lo entrega directo"
        if destino in red.prefijo:
            return False, f"nadie tiene {destino} en esta red: pregunta por ARP y no le contestan"
        return False, f"cree que {destino} está en su red ({propia}): pregunta por ARP y no le contestan"
    if not usa["router"]:
        return False, "no está en su red y no tiene router: no hay ruta, el programa recibe un error enseguida"
    router = usa["router"][0]
    if router not in propia:
        return False, f"el router {router} no está en su red ({propia}): qué hace con él depende del cliente"
    equipo = red.quien(router)
    if equipo is None:
        return False, f"busca al router {router}: pregunta por ARP y no le contestan"
    if not red.equipos[equipo][2]:
        return False, f"se lo da a {router}, que es {equipo} y no reenvía"
    if destino in vecinos or destino in red.afuera.values():
        return True, f"se lo da a {router}, que lo reenvía"
    return False, f"{destino} no está en el plano"


def resolver(red, nombre, usa, buscado):
    """Devuelve (dirección o None, explicación)."""
    if not usa["dns"]:
        return None, "no tiene servidor DNS a quien preguntarle"
    motivos = []
    for servidor in usa["dns"]:
        bien, motivo = llegar(red, nombre, usa, servidor)
        if bien and servidor in red.resuelven:
            return red.nombres[buscado], f"{servidor} contesta {red.nombres[buscado]}"
        motivos.append(f"{servidor}, que no contesta consultas de nombres" if bien else f"{servidor}: {motivo}")
    return None, "le pregunta a " + "; después a ".join(motivos)


def pruebas(red, nombre, usa):
    """Pares (qué se prueba, llega, explicación)."""
    for destino, direccion in [(n, d[0]) for n, d in red.equipos.items()] + list(red.afuera.items()):
        yield f"{destino} ({direccion})", *llegar(red, nombre, usa, direccion)
    for buscado in red.nombres:
        direccion, motivo = resolver(red, nombre, usa, buscado)
        if direccion is None:
            yield buscado, False, motivo
        else:
            bien, camino = llegar(red, nombre, usa, direccion)
            yield buscado, bien, f"{motivo}. Para llegar: {camino}"


def escribir(direcciones):
    return ", ".join(map(str, direcciones)) or "ninguno"


# ---- Órdenes

def orden_leer(archivo, cual=None):
    tramas = leer_tramas(archivo)
    if cual is not None and not (cual.isdigit() and 1 <= int(cual) <= len(tramas)):
        raise Error(f"hay {len(tramas)} mensajes: elegí un número de 1 a {len(tramas)}")
    for numero, trama in enumerate(tramas, 1):
        if cual is None or int(cual) == numero:
            mostrar(numero, trama)


def orden_intercambio(archivo, nombre):
    red = leer_red(archivo)
    tramas = intercambio(red, nombre)
    for numero, trama in enumerate(tramas, 1):
        mostrar(numero, trama)
    if len(tramas) == 1:
        motivo = "el rango no tiene direcciones libres" if red.servidor else "no hay ningún servidor DHCP"
        print(f"Nadie contesta: {motivo}. {nombre} sigue sin dirección y vuelve a preguntar.")
    if nombre in red.tienen:
        print(f"Ojo: {nombre} todavía usa lo que recibió antes. Ver «probar».")


def orden_probar(archivo, nombre):
    red = leer_red(archivo)
    cliente_de(red, nombre)
    usa = configuracion(red, nombre)
    if usa is None:
        print(f"{nombre}: no recibió ninguna configuración. Sin una dirección de esta red no llega a ningún destino.")
        return
    cuando = "de antes" if nombre in red.tienen else "recién entregado"
    print(f"{nombre}: {usa['direccion']}/{usa['largo']}  router {escribir(usa['router'])}  dns {escribir(usa['dns'])}  ({cuando})")
    for que, bien, motivo in pruebas(red, nombre, usa):
        print(f"   {'LLEGA   ' if bien else 'NO LLEGA'}  {que}: {motivo}")


def orden_tiempos(duracion, desde=None, hasta=None):
    try:
        dura = segundos(duracion)
        callado = (segundos(desde), segundos(hasta)) if hasta else None
    except ValueError as error:
        raise Error(error) from None
    if dura < 120 or desde and not hasta or callado and callado[0] >= callado[1]:
        raise Error("va una duración de 2 minutos o más y, si querés, desde cuándo y hasta cuándo calla el servidor")
    t1, t2 = dura / 2, dura * 7 / 8
    print("0 s: recibe el ACK. Las horas se cuentan desde acá.")
    if callado is None:
        print(f"{en_horas(t1)}: T1, le pide la renovación a su servidor")
        print(f"{en_horas(t2)}: T2, si no contestó, le pregunta a cualquiera")
        print(f"{en_horas(dura)}: vence; si nadie contestó, deja de usar la dirección")
        return
    ahora = t1
    while ahora < dura:
        a_quien = "a su servidor" if ahora < t2 else "a todos"
        if not callado[0] <= ahora < callado[1]:
            print(f"{en_horas(ahora)}: REQUEST {a_quien}: contesta. Renueva hasta {en_horas(ahora + dura)}")
            return
        print(f"{en_horas(ahora)}: REQUEST {a_quien}: sin respuesta, sigue usando la dirección")
        limite = t2 if ahora < t2 else dura
        ahora = min(limite, ahora + max(60, (limite - ahora) / 2))
    print(f"{en_horas(dura)}: vence. Deja de usar la dirección y empieza de nuevo con un DISCOVER")


def orden_guardar(archivo, nombre, carpeta):
    tramas = intercambio(leer_red(archivo), nombre)
    carpeta = pathlib.Path(carpeta)
    (carpeta / "mensajes.txt").write_text(en_hexadecimal(tramas, f"Intercambio de {nombre}"), "utf-8")
    datos = struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
    for numero, trama in enumerate(tramas):
        datos += struct.pack("<IIII", 0, numero * 1000, len(trama), len(trama)) + trama
    (carpeta / "mensajes.pcap").write_bytes(datos)


# ---- La ronda

PREGUNTAS = ("direccion", "prefijo", "router", "dns", "duracion", "servidor", "falla")


def orden_preparar():
    if TRABAJO.is_symlink() or TRABAJO.exists():
        raise Error("ya hay una carpeta trabajo/: guardala con otro nombre o borrala")
    azar = random.Random()
    largo = azar.choice((23, 24, 25, 26))
    red = ipaddress.ip_network(f"10.{azar.randint(1, 250)}.{azar.randint(1, 120) * 2}.0/{largo}")
    router, servidor, dns, intruso, cliente = (red[n] for n in azar.sample(range(1, red.num_addresses - 1), 5))
    falla = azar.choice(("ninguna", "prefijo", "router", "router", "dns"))
    mascara, entregado, nombres = largo, [router], [dns]
    if falla == "prefijo":
        mascara = azar.choice([n for n in (16, 20, 21, 22) if n < largo])
    elif falla == "router":
        entregado = azar.choice(([intruso], [servidor], []))
    elif falla == "dns":
        nombres = [intruso]
    dura = azar.choice((1800, 3600, 7200, 14400, 43200, 86400))
    medio = [(51, struct.pack("!I", dura)), (58, struct.pack("!I", dura // 2)), (59, struct.pack("!I", dura * 7 // 8)),
             (54, servidor.packed)]
    azar.shuffle(medio)
    red_y_dns = [(1, ipaddress.ip_network(f"0.0.0.0/{mascara}").netmask.packed)]
    red_y_dns += [(3, lista(entregado))] if entregado else []
    red_y_dns.insert(azar.randint(0, len(red_y_dns)), (6, lista(nombres)))
    corte = azar.randint(0, len(medio))
    trama = armar(5, "00:00:5e:00:53:44", medio[:corte] + red_y_dns + medio[corte:], xid=azar.getrandbits(32),
                  asignada=cliente, de=servidor, para=cliente, de_fisica="00:00:5e:00:53:05")
    TRABAJO.mkdir()
    (TRABAJO / "ack.txt").write_text(en_hexadecimal([trama], "El ACK de la ronda"), "utf-8")
    (TRABAJO / "plano.txt").write_text(
        f"# Lo que tendría que recibir un equipo de esta red.\nred {red}\nrouter {router}\ndns {dns}\n", "utf-8")
    (TRABAJO / "respuestas.txt").write_text(
        "# Lo que dice ack.txt. Si un dato no está en el mensaje, escribí ninguno.\n"
        "# En «falla» va ninguna, prefijo, router o dns: qué no coincide con plano.txt.\n"
        + "".join(f"{pregunta} = \n" for pregunta in PREGUNTAS), "utf-8")
    (TRABAJO / "centro.txt").write_text((AQUI / "redes" / "centro.txt").read_text("utf-8"), "utf-8")
    print("Listo: leé trabajo/ack.txt y trabajo/plano.txt, y completá trabajo/respuestas.txt a mano.")
    print("trabajo/centro.txt es para la parte 5.")


def entender(pregunta, texto):
    """La respuesta en una forma que se puede comparar."""
    texto = texto.strip().lower()
    if pregunta == "falla":
        return texto.replace("ninguno", "ninguna").replace("máscara", "prefijo").replace("mascara", "prefijo")
    if pregunta == "duracion":
        return segundos(texto)
    if pregunta == "prefijo":
        texto = texto.lstrip("/")
        return int(texto) if texto.isdigit() else largo_de_mascara(texto)
    if texto in ("ninguno", "ninguna"):
        return frozenset()
    return frozenset(ip(parte) for parte in re.split(r"[,\s]+", texto))


def leer_plano(ruta):
    plano = dict(linea.split(maxsplit=1) for linea in ruta.read_text("utf-8").splitlines()
                 if linea.strip() and not linea.startswith("#"))
    return ipaddress.ip_network(plano["red"]), ip(plano["router"]), ip(plano["dns"])


def comprobar_ronda():
    red, router, dns = leer_plano(TRABAJO / "plano.txt")
    m = abrir(leer_tramas(TRABAJO / "ack.txt")[0])
    opciones = dict(m["opciones"])

    def direcciones(codigo):
        valor = opciones.get(codigo, b"")
        return frozenset(ip(valor[i:i + 4]) for i in range(0, len(valor), 4))

    va = {"direccion": frozenset([m["yiaddr"]]), "prefijo": largo_de_mascara(ip(opciones[1])), "router": direcciones(3),
          "dns": direcciones(6), "duracion": int.from_bytes(opciones[51], "big"), "servidor": direcciones(54)}
    va["falla"] = next((nombre for nombre, bien in (("prefijo", va["prefijo"] == red.prefixlen),
                                                    ("router", va["router"] == {router}),
                                                    ("dns", va["dns"] == {dns})) if not bien), "ninguna")
    dadas = {}
    for linea in (TRABAJO / "respuestas.txt").read_text("utf-8").splitlines():
        if "=" in linea and not linea.startswith("#"):
            clave, valor = linea.split("=", 1)
            dadas[clave.strip()] = valor.strip()
    bien = 0
    for pregunta in PREGUNTAS:
        if not dadas.get(pregunta):
            print(f"{pregunta}: sin contestar")
            continue
        try:
            acierto = entender(pregunta, dadas[pregunta]) == va[pregunta]
        except ValueError:
            print(f"{pregunta}: no se entiende {dadas[pregunta]!r}")
            continue
        bien += acierto
        print(f"{pregunta}: {'bien' if acierto else 'revisala'}")
    print(f"Ronda: {bien} de {len(PREGUNTAS)}")
    return bien == len(PREGUNTAS)


def comprobar_red():
    red, original = leer_red(TRABAJO / "centro.txt"), leer_red(AQUI / "redes" / "centro.txt")
    problemas = []
    if sorted(red.fijo) != sorted(original.fijo):
        problemas.append("cambiaste algo que no es la entrega: solo se tocan las líneas del servidor DHCP y las de «tiene»")
    if any(usa != original.tienen.get(nombre) for nombre, usa in red.tienen.items()):
        problemas.append("una línea «tiene» se borra, no se edita: muestra lo que el cliente ya había recibido")
    if red.servidor:
        (desde, hasta), (primera, ultima) = red.entrega["rango"], original.libres
        if desde < primera or hasta > ultima:
            problemas.append(f"el rango incluye direcciones que no se sabe si están libres; se sabe de {primera} a {ultima}")
        if red.entrega["mascara"] != red.prefijo.prefixlen:
            problemas.append("el prefijo que se entrega no es el de esta red")
    for nombre in red.clientes:
        usa = configuracion(red, nombre)
        if usa is None:
            problemas.append(f"{nombre} no recibe nada")
            continue
        cuantas = sum(not bien for _, bien, _ in pruebas(red, nombre, usa))
        if cuantas:
            de = " con lo que recibió antes" if nombre in red.tienen else ""
            problemas.append(f"{nombre} no llega a {cuantas} de los destinos{de}")
    for problema in problemas:
        print(f"Red: {problema}")
    if not problemas:
        print("Red: los tres clientes reciben lo que necesitan.")
        # No se rechaza: el cliente llega con el otro. Pero ese dato sobra.
        for clave, sirven in (("router", [d[0] for d in red.equipos.values() if d[2]]), ("dns", red.resuelven)):
            for sobra in red.entrega.get(clave, []):
                if sobra not in sirven:
                    print(f"Ojo: en «{clave}» también se entrega {sobra}, que no cumple esa función en esta red.")
    return not problemas


def orden_comprobar(que):
    if que not in ("ronda", "red"):
        raise Error("se comprueba «ronda» o «red»")
    return 0 if (comprobar_ronda() if que == "ronda" else comprobar_red()) else 1


ORDENES = {"leer": (orden_leer, 1, 2), "intercambio": (orden_intercambio, 2, 2), "probar": (orden_probar, 2, 2),
           "tiempos": (orden_tiempos, 1, 3), "guardar": (orden_guardar, 3, 3),
           "preparar": (orden_preparar, 0, 0), "comprobar": (orden_comprobar, 1, 1)}


def principal(argumentos):
    funcion, minimo, maximo = ORDENES.get(argumentos[0] if argumentos else "", (None, 0, 0))
    if funcion is None or not minimo <= len(argumentos) - 1 <= maximo:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        return funcion(*argumentos[1:]) or 0
    except (Error, OSError) as error:
        print(f"dhcp.py: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
