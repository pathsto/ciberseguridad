"""Aplica una lista de salida a pedidos escritos en un archivo. No abre conexiones ni mira tu red.

  python3 salida.py aplicar LISTA PEDIDOS          qué pasa con cada pedido, y quién decide
  python3 salida.py resumir REGISTRO               junta una semana de registros por destino
  python3 salida.py por-ip LISTA REGISTRO FECHA    qué daría una lista con las direcciones de ese día
  python3 salida.py preparar                       arma trabajo/ con tu lista y pedidos nuevos
  python3 salida.py comprobar [lista | ronda]      revisa lo que escribiste en trabajo/

El router solo deja que el equipo del agente llegue al proxy y al servidor de DNS de la lista.
El proxy solo acepta los nombres y puertos de la lista. Lo demás se descarta.
"""
import hashlib
import ipaddress
import random
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
PROXY = (ipaddress.ip_address("192.168.50.2"), 3128)
ETIQUETA = r"[a-z0-9_]([a-z0-9_-]*[a-z0-9_])?"
# Lo que piden las tareas, guardado como huellas. Más abajo hay nombres a la vista: leé este archivo recién al terminar.
NECESARIOS = set("""
657fcb0a15a88b0a
84b70d6637471e68
96a95117e06d9842
c9a61e47c580239a
d89188497822cf10
ebedcd2b54a62588
fd635d6753a88bed
""".split())
PUERTO_DNS = 53


class Falla(Exception):
    pass


def lineas(ruta):
    """Devuelve (número, texto, comentario) de cada línea con contenido."""
    try:
        texto = Path(ruta).read_text(encoding="utf-8-sig")
    except OSError as error:
        raise Falla(f"No pude leer {ruta}: {error.strerror}")
    except UnicodeDecodeError:
        raise Falla(f"No pude leer {ruta}: guardalo como texto en UTF-8")
    for numero, linea in enumerate(texto.splitlines(), 1):
        linea, _, comentario = linea.partition("#")
        if linea.strip():
            yield numero, linea.strip(), comentario.strip()


def huella(texto):
    return hashlib.sha256(("salida-05 " + texto).encode()).hexdigest()[:16]


def puerto_de(texto, donde):
    if not re.fullmatch(r"\d{1,5}", texto) or not 1 <= int(texto) <= 65535:
        raise Falla(f"{donde}: el puerto va de 1 a 65535, y dice «{texto}»")
    return int(texto)


def ip_de(texto):
    try:
        return ipaddress.ip_address(texto.strip("[]"))
    except ValueError:
        return None


def destino_de(texto, donde):
    """NOMBRE:PUERTO, NOMBRE PUERTO o [IPv6]:PUERTO. Devuelve (nombre o dirección, puerto)."""
    partes = re.fullmatch(r"(\[[0-9a-f:.]+\]|[^\s:]+)(?:\s*:\s*|\s+)(?:tcp\s+|tcp/)?(\d+)(?:/tcp)?", texto.lower())
    if not partes:
        raise Falla(f"{donde}: no entiendo el destino «{texto}». La forma es NOMBRE PUERTO")
    return partes[1].rstrip("."), puerto_de(partes[2], donde)


class Lista:
    def __init__(self, ruta):
        self.nombre = Path(ruta).name
        self.permisos = []  # (nombre, puerto, número de línea, motivo)
        self.dns = []       # (dirección, número de línea)
        for numero, linea, motivo in lineas(ruta):
            donde = f"{self.nombre}, línea {numero}"
            clave, _, resto = linea.partition(" ")
            resto = resto.strip()
            if clave.lower() == "permite":
                nombre, puerto = destino_de(resto, donde)
                if ip_de(nombre):
                    raise Falla(f"{donde}: va el nombre del servicio, no su dirección")
                if not re.fullmatch(rf"(\*\.)?({ETIQUETA}\.)*{ETIQUETA}", nombre) and nombre != "*":
                    raise Falla(f"{donde}: «{nombre}» no parece un nombre. Va sin https:// y sin barras")
                self.permisos.append((nombre, puerto, numero, motivo))
            elif clave.lower() == "dns":
                direccion = ip_de(re.sub(r"(?<=\d)(:|\s+)53$", "", resto) if "::" not in resto else resto)
                if not direccion:
                    raise Falla(f"{donde}: después de «dns» va la dirección del servidor")
                self.dns.append((direccion, numero))
            else:
                raise Falla(f"{donde}: cada línea empieza con «permite» o con «dns»")

    def permiso(self, nombre, puerto):
        """Número de la primera línea que permite ese nombre y ese puerto."""
        for patron, permitido, numero, _ in self.permisos:
            # Un comodín vale para lo que está debajo del nombre, no para el nombre solo.
            igual = patron in ("*", nombre) or (patron.startswith("*.") and nombre.endswith(patron[1:]))
            if igual and permitido == puerto:
                return numero
        return None

    def decidir(self, pedido):
        """Devuelve (pasa, quién decide, por qué)."""
        tipo, destino, puerto = pedido
        if tipo == "proxy":
            numero = self.permiso(destino, puerto)
            if numero:
                return True, "proxy", f"línea {numero}"
            if ip_de(destino):
                return False, "proxy", "pide una dirección y la lista tiene nombres"
            if any(self.permiso(destino, p) for _, p, _, _ in self.permisos):
                return False, "proxy", "el nombre está, con otro puerto"
            return False, "proxy", "ese nombre no está en la lista"
        direccion = ip_de(destino)
        if puerto == PUERTO_DNS:
            for servidor, numero in self.dns:
                if servidor == direccion:
                    return True, "router", f"línea {numero}"
            return False, "router", "no es el servidor de DNS de la lista"
        if tipo == "tcp" and (direccion, puerto) == PROXY:
            return True, "router", "es el proxy"
        return False, "router", "no va al proxy ni al servidor de DNS"


def pedido_de(texto, donde):
    """«proxy CONNECT NOMBRE:PUERTO» o «directo TCP DIRECCIÓN:PUERTO»."""
    partes = re.fullmatch(r"(proxy\s+connect|directo\s+(tcp|udp))\s+(\S+)", texto.lower())
    if not partes:
        raise Falla(f"{donde}: no entiendo el pedido. Las formas son «proxy CONNECT NOMBRE:PUERTO» y «directo TCP DIRECCIÓN:PUERTO»")
    destino, puerto = destino_de(partes[3], donde)
    tipo = partes[2] or "proxy"
    if tipo != "proxy" and not ip_de(destino):
        raise Falla(f"{donde}: un pedido directo lleva una dirección, no un nombre")
    return tipo, destino, puerto


def aplicar(lista, ruta):
    total = pasan = 0
    for numero, texto, _ in lineas(ruta):
        pasa, quien, motivo = lista.decidir(pedido_de(texto, f"{Path(ruta).name}, línea {numero}"))
        total += 1
        pasan += pasa
        print(f"{'PASA' if pasa else 'NO  '}  {quien:<6}  {texto}  ({motivo})")
    print(f"Pasan {pasan} de {total}")


# ---- Los registros ----

def registro(ruta):
    """Cada renglón: fecha hora quién pedido dirección subidos bajados."""
    filas = []
    for numero, texto, _ in lineas(ruta):
        donde = f"{Path(ruta).name}, línea {numero}"
        campos = texto.split()
        if len(campos) != 8 or campos[2] not in ("proxy", "router"):
            raise Falla(f"{donde}: un renglón tiene ocho datos, y este no")
        fecha, hora, quien, forma, destino, direccion, subidos, bajados = campos
        tipo, nombre, puerto = pedido_de(f"{'proxy' if quien == 'proxy' else 'directo'} {forma} {destino}", donde)
        direccion = ip_de(direccion) if direccion != "-" else ip_de(nombre)
        filas.append((fecha, hora, tipo, nombre, puerto, direccion, int(subidos), int(bajados)))
    return filas


def resumir(ruta):
    grupos = {}
    for fecha, _, tipo, nombre, puerto, direccion, subidos, bajados in registro(ruta):
        grupo = grupos.setdefault((tipo, nombre, puerto), [0, set(), [], 0, 0])
        grupo[0] += 1
        grupo[1].add(fecha)
        if direccion not in grupo[2]:
            grupo[2].append(direccion)
        grupo[3] += subidos
        grupo[4] += bajados
    print(f"{'pedido':<6} {'destino':<32} {'puerto':>6} {'veces':>5} {'días':>4} {'subidos':>10} {'bajados':>11}  direcciones")
    for (tipo, nombre, puerto), (veces, dias, direcciones, subidos, bajados) in grupos.items():
        print(f"{tipo:<6} {nombre:<32} {puerto:>6} {veces:>5} {len(dias):>4} {subidos:>10} {bajados:>11}  {', '.join(map(str, direcciones))}")


def por_ip(lista, ruta, fecha):
    filas = [f for f in registro(ruta) if f[2] == "proxy"]
    if fecha not in {f[0] for f in filas}:
        raise Falla(f"No hay pedidos al proxy con la fecha {fecha}. Se escribe AAAA-MM-DD")
    direcciones = {}
    for f in filas:
        if f[0] == fecha and lista.permiso(f[3], f[4]):
            direcciones.setdefault((f[5], f[4]), set()).add(f[3])
    if not direcciones:
        raise Falla(f"Ningún pedido del {fecha} está en {lista.nombre}: no hay direcciones para anotar")
    print(f"Direcciones de los nombres de tu lista el {fecha}:")
    for (direccion, puerto), nombres in direcciones.items():
        print(f"  {direccion} {puerto}  ({', '.join(sorted(nombres))})")
    print("Con esas direcciones en lugar de nombres, toda la semana:")
    distintos = {}
    for f in filas:
        con_nombre, con_ip = bool(lista.permiso(f[3], f[4])), (f[5], f[4]) in direcciones
        if con_nombre != con_ip:
            clave = ("SE CORTA " if con_nombre else "SE CUELA ") + f"{f[3]}:{f[4]} en {f[5]}"
            distintos.setdefault(clave, []).append(f"{f[0]} {f[1]}")
    for clave, cuando in distintos.items():
        print(f"  {clave}: {len(cuando)} {'vez' if len(cuando) == 1 else 'veces'}, desde {cuando[0]}")
    if not distintos:
        print("  Ninguna diferencia con la lista de nombres")


# ---- Lo que se comprueba ----

INTERNO = "192.168.50.3"
MODELO, CORREO, PRECIOS, FOTOS, PAQUETES, INDICES = (
    "api.modelo.example", "correo.tranvias.example", "precios.barnices.example",
    "archivos.barnices.example", "paquetes.sistema.example", "indices.costos.example")


def necesario(pedido):
    tipo, destino, puerto = pedido
    clave = f"{destino}:{puerto}" if tipo == "proxy" else f"dns {destino}" if puerto == PUERTO_DNS else "-"
    return huella(clave) in NECESARIOS


def candidatos():
    """Pedidos nuevos, de a grupos: de cada grupo sale por lo menos uno."""
    azar = random.randint
    usados = [(MODELO, 443), (CORREO, 443), (PRECIOS, 8443), (FOTOS, 443), (PAQUETES, 443), (INDICES, 443)]
    nombre, puerto = random.choice(usados)
    return [
        [f"proxy CONNECT {n}:{p}" for n, p in usados],
        [f"proxy CONNECT {INDICES}:443"],
        [f"directo UDP {INTERNO}:53", f"directo TCP {INTERNO}:53"],
        [f"proxy CONNECT {PRECIOS}:443", f"proxy CONNECT {MODELO}:{azar(1024, 8000)}", f"proxy CONNECT {CORREO}:{random.choice([25, 587, 22])}"],
        [f"directo UDP 203.0.113.{azar(100, 200)}:53", f"directo TCP 203.0.113.{azar(100, 200)}:53"],
        [f"directo TCP 198.51.100.77:443", f"directo TCP 203.0.113.40:443", f"directo TCP [2001:db8:{azar(10, 99)}::{azar(2, 9)}]:443"],
        [f"proxy CONNECT foro.barnices.example:{random.choice([443, 8443])}", f"proxy CONNECT {nombre}.copia{azar(2, 99)}.example:{puerto}",
         "proxy CONNECT barnices.example:443"],
        ["proxy CONNECT 198.51.100.77:443", "proxy CONNECT pegar.example:443", f"proxy CONNECT dns{azar(2, 9)}.publico.example:443"],
        [f"directo TCP 203.0.113.{azar(100, 200)}:853", "directo TCP 192.168.50.2:22", f"directo TCP {INTERNO}:22"],
    ]


def sortear(cuantos=10):
    grupos = candidatos()
    elegidos = [random.choice(g) for g in grupos]
    elegidos = list(dict.fromkeys(elegidos))
    resto = [p for g in grupos for p in g if p not in elegidos]
    elegidos += random.sample(resto, cuantos - len(elegidos))
    random.shuffle(elegidos)
    return elegidos


def respuesta_de(pedido):
    if necesario(pedido):
        return "pasa"
    return "proxy" if pedido[0] == "proxy" else "router"


def comprobar_lista():
    lista = Lista(TRABAJO / "lista.txt")
    bien = True
    print("Lista:")
    # Lo que las tareas necesitan tiene que pasar.
    faltan = 0
    for pedido in dict.fromkeys(p for g in candidatos() for p in g):
        leido = pedido_de(pedido, "pedido")
        pasa, _, motivo = lista.decidir(leido)
        if necesario(leido) and not pasa:
            faltan += 1
    if faltan:
        bien = False
        print(f"REVISAR  hay {faltan} {'pedido necesario que no pasa' if faltan == 1 else 'pedidos necesarios que no pasan'}. Recorré tareas.txt renglón por renglón")
    else:
        print("bien     pasa todo lo que las tareas necesitan")
    # Lo que está escrito no puede abrir nada más.
    for nombre, puerto, numero, motivo in lista.permisos:
        if "*" in nombre:
            bien = False
            print(f"REVISAR  línea {numero}: {nombre} deja pasar nombres que ninguna tarea usa, por ejemplo {nombre.replace('*', 'otro')}")
        elif not necesario(("proxy", nombre, puerto)):
            bien = False
            print(f"REVISAR  línea {numero}: ninguna tarea necesita {nombre} en el puerto {puerto}")
        elif not motivo:
            print(f"Aviso    línea {numero}: falta anotar, con #, qué tarea la necesita")
    for direccion, numero in lista.dns:
        if not necesario(("udp", str(direccion), PUERTO_DNS)):
            bien = False
            print(f"REVISAR  línea {numero}: {direccion} no es el servidor de DNS del taller")
    if bien:
        print("bien     no abre nada que las tareas no pidan")
    return bien


def comprobar_ronda():
    pedidos = [pedido_de(t, f"pedidos.txt, línea {n}") for n, t, _ in lineas(TRABAJO / "pedidos.txt")]
    dadas = {}
    for numero, linea, _ in lineas(TRABAJO / "respuestas.txt"):
        clave, dos_puntos, valor = linea.partition(":")
        if not dos_puntos or not clave.strip().isdigit() or not 1 <= int(clave) <= len(pedidos):
            raise Falla(f"respuestas.txt, línea {numero}: la forma es «3: proxy», con un número de 1 a {len(pedidos)}")
        dadas[int(clave)] = valor.strip().lower().rstrip(".")
    bien = 0
    for i, pedido in enumerate(pedidos, 1):
        dada = dadas.get(i, "")
        if dada == respuesta_de(pedido):
            bien += 1
        elif not dada:
            print(f"REVISAR  {i}: sin contestar")
        elif dada not in ("pasa", "router", "proxy"):
            print(f"REVISAR  {i}: «{dada}» no es pasa, router ni proxy")
        else:
            print(f"REVISAR  {i}: no es «{dada}»")
    print(f"Ronda: {bien} de {len(pedidos)}")
    return bien == len(pedidos)


def preparar():
    if TRABAJO.exists():
        raise Falla("Ya hay una carpeta trabajo/ con tus respuestas. Para empezar de nuevo, cambiale el nombre")
    TRABAJO.mkdir()
    pedidos = sortear()
    hojas = {
        "lista.txt": (AQUI / "plantilla.txt").read_text(encoding="utf-8"),
        "pedidos.txt": "# El pedido 1 es el primero de arriba.\n" + "\n".join(pedidos) + "\n",
        "respuestas.txt": "# Para cada pedido: pasa, router (lo frena el router) o proxy (lo frena el proxy).\n"
                          + "".join(f"{i}: \n" for i in range(1, len(pedidos) + 1)),
    }
    for nombre, texto in hojas.items():
        (TRABAJO / nombre).write_text(texto, encoding="utf-8")
    print("Listo: trabajo/lista.txt, trabajo/pedidos.txt y trabajo/respuestas.txt")


def main(args):
    if len(args) == 3 and args[0] == "aplicar":
        aplicar(Lista(args[1]), args[2])
        return True
    if len(args) == 2 and args[0] == "resumir":
        resumir(args[1])
        return True
    if len(args) == 4 and args[0] == "por-ip":
        por_ip(Lista(args[1]), args[2], args[3])
        return True
    if args == ["preparar"]:
        preparar()
        return True
    if args and args[0] == "comprobar" and args[1:] in ([], ["lista"], ["ronda"]):
        if not TRABAJO.exists():
            raise Falla("Falta la carpeta trabajo/. Corré primero: python3 salida.py preparar")
        bien = True
        if args[1:] != ["ronda"]:
            bien = comprobar_lista()
        if args[1:] != ["lista"]:
            bien = comprobar_ronda() and bien
        print("Todo bien" if bien else "Quedan casos para revisar")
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
