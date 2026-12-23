"""Revisa lo que escribiste en trabajo/. Lo llama check.sh. Calcula: no captura ni abre conexiones.

Trae las respuestas de la práctica: abrilo después de terminar.
"""
import hashlib
import re
import shlex
import sys
from ipaddress import ip_address, ip_network
from pathlib import Path

from avisar import leer_config
from ronda import ronda

LAB = Path(__file__).resolve().parent
PALABRAS = {"filtro": "filtro", "filter": "filtro", "sensor": "sensor", "regla": "regla", "rule": "regla",
            "registro": "registro", "log": "registro", "aviso": "aviso", "alerta": "aviso", "notice": "aviso",
            "alert": "aviso", "bien": "bien", "ok": "bien", "fine": "bien"}
ZONAS = {"taller": ("taller0", "10.16.1.11"), "oficina": ("ofi0", "10.16.2.21"), "agente": ("agente0", "10.16.3.31")}
INTERFACES = {red: interfaz for interfaz, red in
              (("taller0", "10.16.1."), ("ofi0", "10.16.2."), ("agente0", "10.16.3."), ("serv0", "10.16.4."))}
CATALOGO, PLANOS, COBROS = "10.16.4.10", "10.16.4.20", "10.16.4.30"


class NoEntiendo(Exception):
    pass


def interfaz(direccion):
    return INTERFACES[direccion[:8]]


# --- El filtro: una parte chica de nftables, para conexiones TCP nuevas por IPv4


def valores(palabras):
    """Lee un valor o un conjunto { a, b } y devuelve sus elementos, y si iba con !=."""
    niega = palabras[0] in ("!=", "==") and palabras.pop(0) == "!="
    if palabras[0] != "{":
        return [palabras.pop(0).strip('"')], niega
    palabras.pop(0)
    elementos = []
    while (p := palabras.pop(0)) != "}":
        if p != ",":
            elementos.append(p.strip('"'))
    return elementos, niega


def en_red(direccion, elemento):
    if "-" in elemento:
        desde, hasta = elemento.split("-")
        return ip_address(desde) <= ip_address(direccion) <= ip_address(hasta)
    return ip_address(direccion) in ip_network(elemento, strict=False)


def en_puertos(puerto, elemento):
    nombres = {"http": "80", "http-alt": "8080", "ssh": "22", "https": "443"}
    desde, _, hasta = nombres.get(elemento, elemento).partition("-")
    return int(desde) <= puerto <= int(hasta or desde)


def leer_regla(linea):
    """Devuelve una función que contesta accept, drop o None para (entra, sale, origen, destino, puerto)."""
    palabras = re.findall(r'"[^"]*"|[{},]|!=|==|[^\s{},"!=]+', linea)
    condiciones, veredicto = [], None

    def agregar(prueba, elementos, niega):
        for e in elementos:
            prueba(("taller0", "serv0", "10.16.1.11", PLANOS, 80), e)  # un valor que no se entiende se nota acá
        condiciones.append(lambda c: any(prueba(c, e) for e in elementos) != niega)

    while palabras:
        p = palabras.pop(0)
        if p == "meta" and palabras and palabras[0] in ("iifname", "oifname"):
            p = palabras.pop(0)
        dos = f"{p} {palabras[0]}" if palabras else p
        if p in ("accept", "drop", "reject"):
            veredicto = p
            if p == "reject":
                palabras.clear()
        elif p == "counter":
            while palabras and (palabras[0] in ("packets", "bytes") or palabras[0].isdigit()):
                palabras.pop(0)
        elif p == "log":
            while palabras and palabras[0] in ("prefix", "level"):
                del palabras[:2]
        elif p == "comment":
            palabras.pop(0)
        elif p in ("iifname", "oifname", "iif", "oif"):
            indice = 0 if p.startswith("i") else 1
            agregar(lambda c, e, i=indice: c[i] == e, *valores(palabras))
        elif dos in ("ip saddr", "ip daddr"):
            indice = 2 if palabras.pop(0) == "saddr" else 3
            agregar(lambda c, e, i=indice: en_red(c[i], e), *valores(palabras))
        elif dos in ("tcp dport", "th dport"):
            palabras.pop(0)
            agregar(lambda c, e: en_puertos(c[4], e), *valores(palabras))
        elif dos in ("ip protocol", "meta l4proto"):
            palabras.pop(0)
            agregar(lambda c, e: e in ("tcp", "6"), *valores(palabras))
        elif dos == "meta nfproto":
            palabras.pop(0)
            agregar(lambda c, e: e == "ipv4", *valores(palabras))
        elif dos == "ct state":
            palabras.pop(0)
            elementos, niega = valores(palabras)
            while palabras and palabras[0] == ",":
                palabras.pop(0)
                elementos.append(palabras.pop(0))
            agregar(lambda c, e: e == "new", elementos, niega)
        elif p in ("ip6", "udp", "icmpv6", "icmp"):
            return lambda c: None  # no habla de TCP por IPv4
        else:
            raise NoEntiendo(p)
    return lambda c: veredicto if all(cumple(c) for cumple in condiciones) else None


def leer_filtro(ruta):
    reglas, politica, cadena = [], None, False
    for n, linea in enumerate(ruta.read_text(encoding="utf-8").splitlines(), 1):
        linea = re.sub(r'^((?:[^"#]|"[^"]*")*)#.*$', r"\1", linea).strip().rstrip(";").strip()
        if not linea or linea == "flush ruleset" or re.fullmatch(r"table (inet|ip) \S+ \{", linea):
            continue
        if re.fullmatch(r"chain \S+ \{", linea):
            if cadena:
                raise NoEntiendo("más de una cadena")
            cadena = True
            continue
        if linea == "}":
            continue
        if linea.startswith("type filter hook forward"):
            politica = re.search(r"policy (accept|drop)", linea)
            politica = politica[1] if politica else "accept"
            continue
        if linea.startswith("policy "):
            politica = linea.split()[1]
            continue
        try:
            reglas.append(leer_regla(linea))
        except (NoEntiendo, IndexError, ValueError) as error:
            raise NoEntiendo(f"el renglón {n} de filtro.nft ({error})")
    if politica is None:
        raise NoEntiendo("filtro.nft: falta el renglón «type filter hook forward…»")

    def pasa(origen, destino, puerto):
        conexion = (interfaz(origen), interfaz(destino), origen, destino, puerto)
        return next((v for v in (regla(conexion) for regla in reglas) if v), politica) == "accept"
    return pasa


# --- El sensor: en qué interfaces captura


def leer_sensor(ruta):
    interfaces, archivos = [], []
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        partes = shlex.split(linea, comments=True)
        if not partes:
            continue
        if partes[0] == "sudo":
            partes.pop(0)
        if partes.pop(0) != "tcpdump":
            raise NoEntiendo(f"en sensor.txt, «{linea}»: cada renglón es un tcpdump")
        cual = archivo = None
        while partes:
            p = partes.pop(0)
            if p in ("-i", "--interface", "-w", "-Z", "-s"):
                if not partes:
                    raise NoEntiendo(f"en sensor.txt, a {p} le falta el valor")
                valor = partes.pop(0)
                cual = valor if p in ("-i", "--interface") else cual
                archivo = valor if p == "-w" else archivo
            elif re.match(r"--interface=.|-i.", p):
                cual = re.sub(r"^(--interface=|-i)", "", p)
            elif p not in ("-U", "-n", "-nn", "-p", "-v", "-s0", "--packet-buffered"):
                raise NoEntiendo(f"en sensor.txt, «{p}»: usá una interfaz por renglón, sin expresiones")
        if cual not in INTERFACES.values():
            raise NoEntiendo(f"en sensor.txt, la interfaz «{cual}»: tiene que ser una de red.txt")
        if not archivo or not re.fullmatch(r"(\./)?captura/[^/]+\.pcap", archivo):
            raise NoEntiendo(f"en sensor.txt, el sensor de {cual}: tiene que guardar un .pcap en captura/, donde lee Suricata")
        if archivo in archivos:
            raise NoEntiendo(f"en sensor.txt, dos sensores escriben {archivo}: uno pisa al otro")
        interfaces.append(cual)
        archivos.append(archivo)
    return interfaces


# --- La cadena entera


def leer_reglas():
    """Las de hojalata/vigilancia.rules, con lo justo para decidir si un pedido coincide."""
    reglas = {}
    for linea in (LAB / "hojalata/vigilancia.rules").read_text(encoding="utf-8").splitlines():
        origen, destino = re.match(r"alert http (\S+) any -> (\S+) any", linea).groups()
        metodo = re.search(r'http\.method; content:"(\w+)"', linea)
        ruta = re.search(r'http\.uri; content:"([^"]+)"; startswith', linea)[1]
        reglas[int(re.search(r"sid:(\d+)", linea)[1])] = (origen, destino, metodo and metodo[1], ruta)
    return reglas


def alerta(origen, destino, metodo, ruta):
    for sid, (o, d, m, r) in leer_reglas().items():
        if en_red(origen, o) and en_red(destino, d) and m in (None, metodo) and ruta.startswith(r):
            return sid


def necesaria(origen, destino, puerto):
    return ((origen.startswith("10.16.1.") and (destino, puerto) == (PLANOS, 80))
            or (origen, destino, puerto) in (("10.16.2.21", CATALOGO, 80), ("10.16.2.22", COBROS, 8080),
                                             ("10.16.3.31", CATALOGO, 80)))


def revisar_arreglo(destino):
    carpeta = destino / "arreglo"
    fallas = []
    pasa = leer_filtro(carpeta / "filtro.nft")
    interfaces = leer_sensor(carpeta / "sensor.txt")
    config = leer_config(carpeta / "avisar.txt")

    print("Accesos (calculados):")
    clientes = [f"10.16.{red}.{n}" for red, ns in ((1, (11, 12, 99)), (2, (21, 22, 99)), (3, (31, 99))) for n in ns]
    destinos = [CATALOGO, PLANOS, COBROS, "10.16.4.99"]
    cortadas, de_mas, bien = [], [], 0
    for origen in clientes:
        for a in destinos + [c for c in clientes if interfaz(c) != interfaz(origen)]:
            for puerto in (22, 80, 443, 8080, 9000):
                paso, hace_falta = pasa(origen, a, puerto), necesaria(origen, a, puerto)
                bien += paso == hace_falta
                if paso != hace_falta:
                    (cortadas if hace_falta else de_mas).append(f"{origen} -> {a}:{puerto}")
    print(f"  {bien} como en permisos.txt, {len(cortadas)} necesarias cortadas, {len(de_mas)} de más")
    if cortadas:
        fallas.append(f"El filtro corta algo que hace falta, como {cortadas[0]}.")
    if de_mas:
        fallas.append(f"El filtro deja pasar algo que no está en permisos.txt, como {de_mas[0]}.")

    def ve(origen, a, puerto, sensores):
        return interfaz(origen) in sensores or (pasa(origen, a, puerto) and interfaz(a) in sensores)

    pruebas = {int(sid) for sid, in config["prueba"]}
    avisan = {int(sid) for sid, in config["alerta"]}
    if 1001600 not in pruebas:
        fallas.append("En avisar.txt falta la regla que reconoce la prueba, o tiene otro número.")
    print("Un evento por alerta (calculado):")
    for origen, a, puerto, metodo, ruta in (("10.16.2.21", CATALOGO, 80, "PUT", "/precios/30"),
                                            ("10.16.1.11", PLANOS, 80, "DELETE", "/planos/9"),
                                            ("10.16.3.31", CATALOGO, 80, "GET", "/clientes?letra=b")):
        sid = alerta(origen, a, metodo, ruta)
        corte = not pasa(origen, a, puerto) or not ve(origen, a, puerto, interfaces) or sid not in avisan
        print(f"  {metodo} {ruta} desde {origen}: " + ("no llega a los avisos" if corte else "llega a los avisos"))
        if corte:
            fallas.append(f"{metodo} {ruta} desde {origen} no llega a los avisos.")

    def con_falla(sensores):
        lista = []
        for nombre, direccion in config["zona"]:
            servidor = PLANOS if direccion.startswith("10.16.1.") else CATALOGO
            if not ve(direccion, servidor, 80, sensores) or not pasa(direccion, servidor, 80):
                lista.append(nombre)
        return lista

    print("Si se apagan los sensores (calculado):")
    vigiladas = set()
    for nombre, direccion in config["zona"]:
        if direccion not in [d for _, d in ZONAS.values()]:
            raise NoEntiendo(f"en avisar.txt, la zona {nombre}: la prueba sale de torno, mostrador o asistente")
        vigiladas.add(interfaz(direccion))
    if con_falla(interfaces):
        fallas.append(f"Con todo encendido ya faltaría la prueba de: {', '.join(con_falla(interfaces))}.")
    for nombre in dict.fromkeys(interfaces):
        sin = [i for i in interfaces if i != nombre]
        faltan = con_falla(sin)
        print(f"  sin el de {nombre}: " + (f"FALLA de {', '.join(faltan)}" if faltan else "ninguna FALLA"))
    sin_prueba = [zona for zona, (i, _) in ZONAS.items() if i not in vigiladas]
    if sin_prueba:
        fallas.append(f"Si el sensor deja de ver {', '.join(sin_prueba)}, no se entera nadie: falta su prueba en avisar.txt.")
    sobran = sorted((avisan | pruebas) - set(leer_reglas()))
    if sobran and not fallas:
        print(f"Aparte: en avisar.txt, {', '.join(map(str, sobran))} no es de ninguna regla.")
    return fallas


# --- Las respuestas


def leer_respuestas(destino, nombres):
    dadas = {}
    for linea in (destino / "respuestas.txt").read_text(encoding="utf-8").splitlines():
        partes = linea.split("#")[0].replace(":", " ").split()
        if len(partes) > 1 and partes[0].lower() in [n.lower() for n in nombres]:
            dadas[partes[0].lower()] = partes[1].lower().strip(".,;")
    return dadas


def huella(id_, paso):
    return hashlib.sha256(f"hojalata {id_} {paso}".encode()).hexdigest()[:10]


HUELLAS = {"E1": "9995f9a907", "E2": "b03c43cc34", "E3": "e7e2be5b3a", "E4": "bf4d54cc61",
           "E5": "56661348ad", "E6": "f2ad369514", "E7": "713bad43f3", "E8": "12636e432e",
           "E9": "de23f511bb"}


def revisar_pasos(correctas, destino, pista):
    fallas, dadas = [], leer_respuestas(destino, correctas)
    for nombre, es_correcta in correctas.items():
        palabra = dadas.get(nombre.lower())
        if palabra is None:
            fallas.append(f"{nombre}: falta.")
        elif palabra not in PALABRAS:
            fallas.append(f"{nombre}: no entiendo «{palabra}». Va filtro, sensor, regla, registro, aviso o bien.")
        elif not es_correcta(PALABRAS[palabra]):
            fallas.append(f"{nombre}: revisalo. {pista}")
    return fallas


def main():
    que, destino = sys.argv[1], Path(sys.argv[2])
    partes = {
        "pasos": lambda: revisar_pasos({id_: (lambda p, i=id_, h=h: huella(i, p) == h) for id_, h in HUELLAS.items()}, destino,
                                       "Buscá el pedido en cada archivo, en orden, y compará con lo que esperabas."),
        "arreglo": lambda: revisar_arreglo(destino),
        "ronda": lambda: revisar_pasos(
            {letra: (lambda p, c=paso: p == c) for letra, (paso, _) in ronda(int((destino / "numero.txt").read_text())).items()},
            destino, "Compará «se espera» con cada renglón, de arriba abajo."),
    }
    mal = False
    for nombre in partes if que == "todo" else [que]:
        try:
            fallas = partes[nombre]()
        except NoEntiendo as error:
            fallas = [f"No entiendo {error}. Que este programa no lo conozca no quiere decir que esté mal: mirá el README."]
        except FileNotFoundError as error:
            fallas = [f"No encuentro {error.filename}."]
        print(f"{nombre}: " + ("bien." if not fallas else "todavía no."))
        for falla in fallas:
            print(f"  - {falla}")
        mal |= bool(fallas)
    sys.exit(mal)


if __name__ == "__main__":
    main()
