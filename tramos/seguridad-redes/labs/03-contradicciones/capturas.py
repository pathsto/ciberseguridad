#!/usr/bin/env python3
"""Lee capturas guardadas y revisa tus respuestas. No abre conexiones ni mira tu red.

  python3 capturas.py ver capturas/arp.pcap    muestra los paquetes, numerados
  python3 capturas.py preparar                 arma trabajo/
  python3 capturas.py comprobar casos          revisa trabajo/casos.txt
  python3 capturas.py comprobar ronda          revisa trabajo/ronda.txt
  python3 capturas.py comprobar medida         revisa trabajo/medida.txt
"""
import re
import shutil
import struct
import sys
from datetime import datetime, timezone
from ipaddress import ip_address, ip_network
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
TIPOS = ("arp", "dhcp", "anuncios")
DHCP = {1: "DISCOVER", 2: "OFFER", 3: "REQUEST", 4: "DECLINE", 5: "ACK", 6: "NAK", 7: "RELEASE", 8: "INFORM"}


class Falla(Exception):
    pass


def leer(ruta):
    try:
        return Path(ruta).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        raise Falla(f"No pude leer {ruta}: {error}") from None


# --- Leer una captura -------------------------------------------------------

def mac(datos):
    return ":".join(f"{b:02x}" for b in datos)


def ip(datos):
    return str(ip_address(bytes(datos)))


def opciones_dhcp(datos):
    opciones, i = {}, 0
    while i < len(datos) and datos[i] != 255:
        if datos[i] == 0:
            i += 1
            continue
        largo = datos[i + 1]
        opciones[datos[i]] = datos[i + 2:i + 2 + largo]
        i += 2 + largo
    return opciones


def entender_dhcp(p, m):
    o = opciones_dhcp(m[240:])
    p.update(clase="dhcp", mensaje=DHCP.get(o.get(53, b"\0")[0], "?"), xid=m[4:8].hex(), cliente=mac(m[28:34]),
             ofrece=ip(m[16:20]), servidor=ip(o[54]) if 54 in o else "", pide=ip(o[50]) if 50 in o else "",
             router=ip(o[3][:4]) if 3 in o else "", dns=ip(o[6][:4]) if 6 in o else "")
    partes = [f"DHCP {p['mensaje']} xid {p['xid']}"]
    if p["mensaje"] in ("OFFER", "ACK"):
        partes += [f"para {p['cliente']}", f"dirección {p['ofrece']}", f"servidor {p['servidor']}",
                   f"router {p['router']}", f"dns {p['dns']}"]
    else:
        partes += [f"pide {p['pide']}"] if p["pide"] else []
        partes += [f"al servidor {p['servidor']}"] if p["servidor"] else []
    p["texto"] = ", ".join(partes)


def entender_icmp6(p, m):
    if m[0] == 133:
        p.update(clase="nd", texto="pregunta qué routers hay")
    elif m[0] == 134:
        prefijos, i = [], 16
        while i + 1 < len(m) and m[i + 1]:
            if m[i] == 3:
                prefijos.append(f"{ip(m[i + 16:i + 32])}/{m[i + 2]}")
            i += m[i + 1] * 8
        dura = struct.unpack("!H", m[6:8])[0]
        p.update(clase="anuncio", prefijos=prefijos, dura=dura,
                 texto=f"anuncio de router: prefijo {', '.join(prefijos)}, sirve como router {dura} s")
    elif m[0] == 135:
        p.update(clase="nd", busca=ip(m[8:24]))
        libre = " (comprueba que esté libre)" if p["ip_origen"] == "::" else ""
        p["texto"] = f"pregunta quién tiene {p['busca']}{libre}"
    elif m[0] in (128, 129):
        p.update(clase="ping", texto="ping, " + ("pedido" if m[0] == 128 else "respuesta"))
    else:
        p.update(clase="otro", texto=f"ICMPv6 tipo {m[0]}")


def entender(numero, cuando, d):
    tipo = struct.unpack("!H", d[12:14])[0]
    p = {"n": numero, "hora": cuando, "a": mac(d[:6]), "de": mac(d[6:12]), "clase": "otro",
         "texto": f"tipo {tipo:#06x}", "ip_origen": "", "ip_destino": ""}
    c = d[14:]
    if tipo == 0x0806:
        p.update(clase="arp", dice_mac=mac(c[8:14]), dice_ip=ip(c[14:18]), busca=ip(c[24:28]))
        if c[7] == 2:
            p["texto"] = f"ARP respuesta: {p['dice_ip']} está en {p['dice_mac']}"
        elif p["dice_ip"] == p["busca"]:
            p["texto"] = f"ARP aviso para todos: {p['dice_ip']} está en {p['dice_mac']}"
        elif p["dice_ip"] == "0.0.0.0":
            p["texto"] = f"ARP pregunta: ¿alguien usa {p['busca']}? Pregunta {p['dice_mac']}, todavía sin dirección"
        else:
            p["texto"] = f"ARP pregunta: ¿quién tiene {p['busca']}? Pregunta {p['dice_ip']}, que está en {p['dice_mac']}"
    elif tipo == 0x0800:
        p.update(ip_origen=ip(c[12:16]), ip_destino=ip(c[16:20]))
        cuerpo = c[(c[0] & 15) * 4:]
        if c[9] == 17 and {67, 68} == set(struct.unpack("!HH", cuerpo[:4])):
            entender_dhcp(p, cuerpo[8:])
        elif c[9] == 1:
            p.update(clase="ping", texto="ping, " + ("pedido" if cuerpo[0] == 8 else "respuesta"))
    elif tipo == 0x86DD:
        p.update(ip_origen=ip(c[8:24]), ip_destino=ip(c[24:40]))
        if c[6] == 58:
            entender_icmp6(p, c[40:])
    return p


def abrir(ruta):
    try:
        datos = Path(ruta).read_bytes()
    except OSError as error:
        raise Falla(f"No pude leer {ruta}: {error}") from None
    if datos[:4] != b"\xd4\xc3\xb2\xa1":
        raise Falla(f"{ruta} no es una captura de esta clase (.pcap)")
    paquetes, i = [], 24
    while i < len(datos):
        segundos, micros, guardado, _ = struct.unpack("<IIII", datos[i:i + 16])
        hora = datetime.fromtimestamp(segundos, timezone.utc).strftime("%H:%M:%S") + f".{micros // 1000:03d}"
        paquetes.append(entender(len(paquetes) + 1, hora, datos[i + 16:i + 16 + guardado]))
        i += 16 + guardado
    return paquetes


def ver(ruta):
    for p in abrir(ruta):
        print(f"{p['n']:>2}  {p['hora']}  {p['de']} > {p['a']}")
        camino = f"{p['ip_origen']} > {p['ip_destino']}  " if p["ip_origen"] else ""
        print(f"    {camino}{p['texto']}")


# --- Comparar con la lista --------------------------------------------------

class Lista:
    def __init__(self, ruta):
        self.macs, self.nombre = {}, {}
        self.dhcp, self.anuncio = None, None
        ips = {}
        for numero, cruda in enumerate(leer(ruta).splitlines(), 1):
            linea = cruda.split("#")[0].strip()
            if not linea:
                continue
            campos = [c.strip() for c in linea.split("|")]
            try:
                if campos[0].startswith("cambio "):
                    equipo = campos[0].split()[1]
                    self.macs[ips[equipo]].add(campos[1])
                    self.nombre[campos[1]] = equipo
                elif campos[0] == "dhcp":
                    self.dhcp = tuple(c.split()[1] for c in campos[1:4]) + (campos[4].split()[-1],)
                elif campos[0] == "anuncio":
                    self.anuncio = (ip_network(campos[1].split()[1]), campos[2].replace("lo mandan", "").replace(",", " ").split())
                else:
                    ips[campos[0]] = campos[1]
                    self.macs[campos[1]] = {campos[2]}
                    self.nombre[campos[2]] = campos[0]
            except (IndexError, KeyError, ValueError):
                raise Falla(f"{ruta}, línea {numero}: no entiendo la línea") from None


def contradicciones(paquetes, tipo, lista):
    """Devuelve ({paquete que contradice la lista: MAC de quien lo mandó}, {paquetes que muestran una consecuencia})."""
    malos, efectos = {}, set()
    for p in paquetes:
        if tipo == "arp" and p["clase"] == "arp" and p["dice_ip"] != "0.0.0.0":
            if p["dice_mac"] not in lista.macs.get(p["dice_ip"], ()):
                malos[p["n"]] = p["dice_mac"]
        elif tipo == "dhcp" and p["clase"] == "dhcp" and p["mensaje"] in ("OFFER", "ACK", "NAK"):
            servidor, router, dns, quien = lista.dhcp
            distinto = p["mensaje"] != "NAK" and (p["router"], p["dns"]) != (router, dns)
            if lista.nombre.get(p["de"]) != quien or p["servidor"] != servidor or distinto:
                malos[p["n"]] = p["de"]
        elif tipo == "anuncios" and p["clase"] == "anuncio":
            prefijo, quienes = lista.anuncio
            if lista.nombre.get(p["de"]) not in quienes or any(ip_network(x) != prefijo for x in p["prefijos"]):
                malos[p["n"]] = p["de"]
    ajenas = set(malos.values())
    for p in paquetes:
        if p["n"] in malos:
            continue
        if tipo == "arp" and p["clase"] == "ping" and p["a"] in ajenas:
            efectos.add(p["n"])
        if tipo == "dhcp" and p.get("mensaje") == "REQUEST" and p["servidor"] not in ("", lista.dhcp[0]):
            efectos.add(p["n"])
        if tipo == "anuncios" and malos:
            direcciones = [x for x in (p.get("busca", ""), p["ip_origen"]) if x.startswith("2001:db8:")]
            if any(ip_address(x) not in lista.anuncio[0] for x in direcciones):
                efectos.add(p["n"])
    return malos, efectos


# --- Revisar respuestas -----------------------------------------------------

def renglones(ruta, claves):
    dadas = {}
    for numero, cruda in enumerate(leer(ruta).splitlines(), 1):
        linea = cruda.split("#")[0].strip()
        if not linea:
            continue
        clave, dos, valor = linea.partition(":")
        clave = " ".join(clave.lower().split())
        if not dos or clave not in claves:
            raise Falla(f"{ruta.name}, línea {numero}: no entiendo «{linea}». Dejá lo que está antes de los dos puntos como vino")
        if clave in dadas:
            raise Falla(f"{ruta.name}, línea {numero}: «{clave}» está dos veces")
        dadas[clave] = valor.strip().lower()
    faltan = [c for c in claves if c not in dadas]
    if faltan:
        raise Falla(f"{ruta.name}: falta el renglón «{faltan[0]}:»")
    return dadas


def numeros(texto, donde):
    partes = [x for x in re.split(r"[\s,;y]+", texto) if x]
    if not all(re.fullmatch(r"[0-9]{1,4}", x) for x in partes):
        raise Falla(f"{donde}: escribí números separados por comas, o dejalo vacío")
    return {int(x) for x in partes}


def misma_mac(dada, buena):
    limpia = re.sub(r"[^0-9a-f]", "", dada)
    return limpia == buena.replace(":", "") or limpia == buena[-2:]


def revisar(archivo, captura_de, lista):
    claves = [f"{t} {c}" for t in TIPOS for c in ("paquetes", "mac")]
    dadas = renglones(TRABAJO / archivo, claves)
    bien = 0
    for tipo in TIPOS:
        paquetes = abrir(captura_de(tipo))
        malos, efectos = contradicciones(paquetes, tipo, lista)
        dichos, quien = dadas[f"{tipo} paquetes"], dadas[f"{tipo} mac"]
        problemas, notas = [], []
        if not dichos and not quien:
            problemas.append("sin contestar")
        elif dichos.startswith("ningun") or quien.startswith("ningun"):
            if malos:
                problemas.append("hay al menos un paquete que no coincide con la lista")
            elif not (dichos.startswith("ningun") and quien.startswith("ningun")):
                problemas.append("si no hay contradicción, van los dos renglones con «ninguna»")
        else:
            elegidos = numeros(dichos, f"{archivo}, {tipo} paquetes")
            for n in sorted(elegidos - set(malos)):
                if n in efectos:
                    notas.append(f"el {n} muestra una consecuencia, no quién lo dijo")
                elif 1 <= n <= len(paquetes):
                    problemas.append(f"el {n} no contradice la lista")
                else:
                    problemas.append(f"no hay un paquete {n}")
            acertados = elegidos & set(malos)
            if not acertados and not problemas:
                problemas.append("falta el paquete que contradice la lista")
            if acertados and not any(misma_mac(quien, malos[n]) for n in acertados):
                problemas.append("esa no es la MAC que figura en el paquete que elegiste")
        bien += not problemas
        print(f"{'REVISAR' if problemas else 'bien   '}  {tipo}: " + "; ".join(problemas + notas or ["coincide"]))
    print(f"Capturas: {bien} de {len(TIPOS)}")
    return bien == len(TIPOS)


# --- La medida --------------------------------------------------------------

PUERTOS = {"router": 1, "reparto": 2, "planos": 3, "costura": 4, "mesa": 5, "plotter": 6, "respaldo": 9, "catalogo": 10}
ESCRITORIO = ("mesa", "costura", "catalogo")
TAREAS = [(o, d) for o in ESCRITORIO for d in ("router", "reparto", "planos")] + [("mesa", "plotter"), ("costura", "plotter")]


def comprobar_medida():
    dadas = renglones(TRABAJO / "medida.txt", ["aislar", "dhcp solo desde", "anuncios solo desde", "vigilar"])
    puertos = {}
    for clave in ("aislar", "dhcp solo desde", "anuncios solo desde"):
        puertos[clave] = numeros(dadas[clave], f"medida.txt, {clave}")
        ajenos = [n for n in puertos[clave] if not 1 <= n <= 10]
        if ajenos:
            raise Falla(f"medida.txt, {clave}: el switch tiene puertos del 1 al 10, no el {ajenos[0]}")
    if dadas["vigilar"] not in ("si", "sí", "no"):
        raise Falla("medida.txt, vigilar: escribí si o no")
    vigila = dadas["vigilar"] != "no"
    aislados = puertos["aislar"]

    def llega(tipo, desde, hasta):
        if desde in aislados and hasta in aislados:
            return False
        permitidos = {"dhcp": puertos["dhcp solo desde"], "anuncios": puertos["anuncios solo desde"]}.get(tipo)
        return not permitidos or desde in permitidos

    if not (aislados or puertos["dhcp solo desde"] or puertos["anuncios solo desde"] or vigila):
        print("Todavía no elegiste ninguna medida.")
    bien = True
    print("Qué pasa con cada contradicción:")
    for tipo, nombre, puerto in (("arp", "ARP, desde el 7", 7), ("dhcp", "DHCP, desde el 8", 8), ("anuncios", "anuncio, desde el 8", 8)):
        alcanza = [e for e in ESCRITORIO if llega(tipo, puerto, PUERTOS[e])]
        if not alcanza:
            print(f"  frenada    {nombre}: no llega a {', '.join(ESCRITORIO)}")
        elif vigila:
            print(f"  vigilada   {nombre}: llega a {', '.join(alcanza)}, y hay alguien mirando")
        else:
            print(f"  REVISAR    {nombre}: llega a {', '.join(alcanza)}, y nadie se entera")
            bien = False
    print("El trabajo:")
    cortes = [f"{o} con {d}" for o, d in TAREAS if not llega("tarea", PUERTOS[o], PUERTOS[d])]
    cortes += [f"{e} no recibe {que} de {de}" for tipo, de, que in
               (("dhcp", "reparto", "DHCP"), ("anuncios", "router", "el anuncio"), ("anuncios", "respaldo", "el anuncio"))
               for e in ESCRITORIO if not llega(tipo, PUERTOS[de], PUERTOS[e])]
    for corte in cortes:
        print(f"  REVISAR    se cortó: {corte}")
    if not cortes:
        print("  sigue todo")
    return bien and not cortes


# --- Comandos ---------------------------------------------------------------

def preparar():
    if TRABAJO.exists():
        raise Falla("Ya hay una carpeta trabajo/. Si querés empezar de nuevo, cambiale el nombre.")
    import armar
    TRABAJO.mkdir()
    for nombre in ("casos.txt", "medida.txt"):
        shutil.copyfile(AQUI / "plantillas" / nombre, TRABAJO / nombre)
    shutil.copyfile(AQUI / "plantillas" / "casos.txt", TRABAJO / "ronda.txt")
    armar.ronda(TRABAJO / "ronda")
    print("Listo: trabajo/ tiene casos.txt, ronda.txt, medida.txt y la carpeta ronda/")


def comprobar(que):
    if not TRABAJO.is_dir():
        raise Falla("Falta la carpeta trabajo/. Corré primero: bash preparar.sh")
    if que == "casos":
        return revisar("casos.txt", lambda t: AQUI / "capturas" / f"{t}.pcap", Lista(AQUI / "equipos.txt"))
    if que == "ronda":
        carpeta = TRABAJO / "ronda"
        return revisar("ronda.txt", lambda t: carpeta / f"{t}.pcap", Lista(carpeta / "equipos.txt"))
    return comprobar_medida()


def main(args):
    if len(args) == 2 and args[0] == "ver":
        ver(args[1])
        return True
    if args == ["preparar"]:
        preparar()
        return True
    if args and args[0] == "comprobar" and args[1:] in ([], ["casos"], ["ronda"], ["medida"]):
        bien = True
        for que in args[1:] or ["casos", "ronda", "medida"]:
            print(f"== {que}")
            bien = comprobar(que) and bien
        print("Todo bien" if bien else "Quedan cosas para revisar")
        return bien
    print(__doc__.strip())
    return not args


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        sys.exit(0 if main(sys.argv[1:]) else 1)
    except Falla as falla:
        print(falla, file=sys.stderr)
        sys.exit(2)
