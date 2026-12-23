#!/usr/bin/env python3
"""Sigue un paquete por una red escrita en texto y dice quién avisa si no llega.

Calcula con reglas: no abre conexiones ni mira la red de la máquina.

    avisos.py mandar RED ORIGEN DESTINO [datos=56] [df=si|no] [ttl=64]
                                     un pedido de ping, su respuesta y sus avisos
    avisos.py trazar RED ORIGEN DESTINO    qué vería traceroute, sin los tiempos
    avisos.py preparar                     arma una ronda en trabajo/
    avisos.py comprobar                    revisa trabajo/respuestas.txt

DESTINO es una dirección o el nombre de un equipo.
"""
import dataclasses
import ipaddress
import pathlib
import random
import sys
import unicodedata

TRABAJO = pathlib.Path("trabajo")
CABECERA_IP = {4: 20, 6: 40}
CABECERA_ICMP = 8
SONDEO = {4: 60, 6: 80}  # tamaño de cada paquete de traceroute
# Por cada falla: tipo y código en ICMP y en ICMPv6, cómo se lee y la marca de traceroute.
FALLAS = {
    "sin-ruta": ({4: "3/0", 6: "1/0"}, "no hay ruta hacia el destino", "!N"),
    "ausente": ({4: "3/1", 6: "1/3"}, "nadie contesta por esa dirección en la red conectada", "!H"),
    "ttl": ({4: "11/0", 6: "3/0"}, "se agotó el TTL", ""),
    "mtu": ({4: "3/4", 6: "2/0"}, "el paquete no entra en el enlace que sigue", "!F"),
}


class Error(Exception):
    pass


class Equipo:
    def __init__(self, nombre, reenvia):
        self.nombre = nombre
        self.reenvia = reenvia
        self.calla = False  # no manda avisos propios
        self.filtra = False  # no deja pasar los avisos de otros
        self.interfaces = []  # pares (dirección con prefijo, MTU)
        self.rutas = []  # pares (red de destino, siguiente salto o None)

    def direcciones(self):
        return [interfaz.ip for interfaz, _ in self.interfaces]


@dataclasses.dataclass
class Paquete:
    origen: object
    destino: object
    largo: int  # cabecera IP incluida
    df: bool = True
    ttl: int = 64
    es_aviso: bool = False


@dataclasses.dataclass
class Falla:
    equipo: Equipo
    clase: str  # una clave de FALLAS, o "" si se descarta sin que corresponda avisar
    mtu: int = 0


def leer(ruta):
    """Lee una red. Cada interfaz agrega sola la fila de su red conectada."""
    equipos, actual = {}, None
    for numero, linea in enumerate(pathlib.Path(ruta).read_text("utf-8").splitlines(), 1):
        partes = linea.split("#")[0].split()
        if not partes:
            continue
        try:
            if partes[0] in ("equipo", "router") and len(partes) == 2:
                if partes[1] in equipos:
                    raise ValueError("nombre repetido")
                actual = equipos[partes[1]] = Equipo(partes[1], partes[0] == "router")
            elif actual is None:
                raise ValueError("falta una línea «equipo» o «router» antes")
            elif partes[0] == "interfaz" and (len(partes) == 2 or len(partes) == 4 and partes[2] == "mtu"):
                interfaz = ipaddress.ip_interface(partes[1])
                mtu = int(partes[3]) if len(partes) == 4 else 1500
                if mtu < (1280 if interfaz.version == 6 else 68):
                    raise ValueError("ese MTU es menor que el mínimo")
                actual.interfaces.append((interfaz, mtu))
                actual.rutas.append((interfaz.network, None))
            elif partes[0] == "ruta" and len(partes) == 4 and partes[2] == "via":
                actual.rutas.append((ipaddress.ip_network(partes[1]), ipaddress.ip_address(partes[3])))
            elif partes == ["calla"]:
                actual.calla = True
            elif partes == ["filtra"]:
                actual.filtra = True
            else:
                raise ValueError("no se entiende")
        except ValueError as error:
            raise Error(f"{ruta}, línea {numero}: {linea.strip()!r}: {error}") from None
    for equipo in equipos.values():
        if not equipo.interfaces:
            raise Error(f"{ruta}: a {equipo.nombre!r} le falta una línea «interfaz»")
    return equipos


def salida(equipo, destino):
    """El vecino que sigue, y la dirección y el MTU con que se sale hacia él."""
    filas = [fila for fila in equipo.rutas if destino in fila[0]]
    if not filas:
        return None
    vecino = max(filas, key=lambda fila: fila[0].prefixlen)[1] or destino
    for interfaz, mtu in equipo.interfaces:
        if vecino in interfaz.network:
            return vecino, interfaz.ip, mtu
    raise Error(f"{equipo.nombre}: {vecino} no está en ninguna de sus redes conectadas")


def viaje(equipos, creador, paquete):
    """Sigue un paquete. Devuelve quién lo recibió, o None, la falla y los pasos."""
    actual, ttl, largo, pasos = creador, paquete.ttl, paquete.largo, []
    while True:
        if paquete.destino in actual.direcciones():
            return actual, None, pasos + [f"{actual.nombre}: es para él"]
        if actual is not creador and not actual.reenvia:
            return None, Falla(actual, ""), pasos + [f"{actual.nombre}: no es para él y no reenvía; lo descarta"]
        if actual is not creador and paquete.es_aviso and actual.filtra:
            return None, Falla(actual, ""), pasos + [f"{actual.nombre}: filtra los avisos; lo descarta"]
        # El orden es el de Linux: ruta, TTL, MTU y recién al final el vecino.
        siguiente = salida(actual, paquete.destino)
        if siguiente is None:
            return None, Falla(actual, "sin-ruta"), pasos + [f"{actual.nombre}: ninguna fila incluye a {paquete.destino}"]
        vecino, _, mtu = siguiente
        if actual is not creador:
            if ttl <= 1:
                return None, Falla(actual, "ttl"), pasos + [f"{actual.nombre}: recibe TTL {ttl}, lo baja a 0 y lo descarta"]
            ttl -= 1
        nota = ""
        if largo > mtu:
            if paquete.df or paquete.destino.version == 6:
                return None, Falla(actual, "mtu", mtu), pasos + [
                    f"{actual.nombre}: el paquete mide {largo} y el enlace que sigue admite {mtu}"]
            # Los datos de cada fragmento, menos el último, van en múltiplos de 8.
            largo = CABECERA_IP[4] + (mtu - CABECERA_IP[4]) // 8 * 8
            nota = f"; no entra en {mtu} y no lleva DF: lo parte"
        vecino_equipo = next((e for e in equipos.values() if vecino in e.direcciones()), None)
        if vecino_equipo is None:
            return None, Falla(actual, "ausente"), pasos + [f"{actual.nombre}: nadie contesta por {vecino}"]
        pasos.append(f"{actual.nombre}: a {vecino_equipo.nombre}, con TTL {ttl}{nota}")
        actual = vecino_equipo


def avisar(equipos, falla, creador, paquete):
    """Quién se entera de la falla. Devuelve si se entera el creador, desde qué dirección y los pasos."""
    if not falla.clase:
        return False, None, ["por esto no corresponde ningún aviso"]
    if falla.equipo is creador:
        return True, None, [f"no salió de {creador.nombre}: se lo dice su propio sistema"]
    if paquete.es_aviso:
        return False, None, ["era un aviso, y de un aviso perdido no se avisa"]
    if falla.equipo.calla:
        return False, None, [f"{falla.equipo.nombre} no manda avisos"]
    siguiente = salida(falla.equipo, paquete.origen)
    if siguiente is None:
        return False, None, [f"{falla.equipo.nombre} no tiene ruta hacia {paquete.origen}: el aviso no sale"]
    desde = siguiente[1]
    aviso = Paquete(desde, paquete.origen, 68, df=False, es_aviso=True)
    recibe, _, pasos = viaje(equipos, falla.equipo, aviso)
    return recibe is creador, desde, pasos


def mensaje(falla, version):
    numeros, texto, _ = FALLAS[falla.clase]
    tipo, codigo = numeros[version].split("/")
    return f"{texto} (tipo {tipo}, código {codigo})" + (f", MTU {falla.mtu}" if falla.clase == "mtu" else "")


def equipo_de(equipos, nombre):
    if nombre not in equipos:
        raise Error(f"no hay un equipo {nombre!r}; están: {', '.join(equipos)}")
    return equipos[nombre]


def direccion_de(equipos, texto):
    if texto in equipos:
        return equipos[texto].direcciones()[0]
    try:
        return ipaddress.ip_address(texto)
    except ValueError:
        raise Error(f"{texto!r} no es una dirección ni un equipo de la red") from None


def origen_hacia(equipo, destino):
    siguiente = salida(equipo, destino)
    if siguiente:
        return siguiente[1]
    return next((d for d in equipo.direcciones() if d.version == destino.version), equipo.direcciones()[0])


def leer_opciones(textos):
    opciones = {"datos": 56, "df": True, "ttl": 64}
    for texto in textos:
        clave, _, valor = texto.partition("=")
        if clave == "df" and valor in ("si", "sí", "no"):
            opciones["df"] = valor != "no"
        elif clave == "datos" and valor.isdigit() and int(valor) <= 65000:
            opciones["datos"] = int(valor)
        elif clave == "ttl" and valor.isdigit() and 1 <= int(valor) <= 255:
            opciones["ttl"] = int(valor)
        else:
            raise Error(f"no se entiende {texto!r}: va datos=1400, df=no o ttl=2")
    return opciones


def pedido_de(equipos, creador, destino, opciones):
    largo = CABECERA_IP[destino.version] + CABECERA_ICMP + opciones["datos"]
    return Paquete(origen_hacia(creador, destino), destino, largo, opciones["df"], opciones["ttl"])


def mostrar(titulo, pasos):
    print(titulo)
    if len(pasos) > 9:  # un bucle: alcanza con ver cómo empieza y cómo termina
        pasos = pasos[:5] + [f"... {len(pasos) - 7} pasos más ..."] + pasos[-2:]
    for paso in pasos:
        print("  ", paso)


def orden_mandar(red, nombre, texto, *textos):
    equipos = leer(red)
    creador, destino = equipo_de(equipos, nombre), direccion_de(equipos, texto)
    opciones = leer_opciones(textos)
    pedido = pedido_de(equipos, creador, destino, opciones)
    ip = CABECERA_IP[destino.version]
    marca = "" if destino.version == 6 else f", DF {'sí' if opciones['df'] else 'no'}"
    recibe, falla, pasos = viaje(equipos, creador, pedido)
    mostrar(f"PEDIDO de {nombre} a {destino}: {ip} + {CABECERA_ICMP} + {opciones['datos']} = {pedido.largo} bytes{marca}", pasos)
    if recibe:
        # La respuesta del kernel de Linux sale sin DF y con el mismo largo.
        respuesta = Paquete(destino, pedido.origen, pedido.largo, df=False)
        vuelve, falla, pasos = viaje(equipos, recibe, respuesta)
        mostrar(f"RESPUESTA de {recibe.nombre} a {respuesta.destino}", pasos)
        if vuelve:
            print(f"{nombre} VE: la respuesta")
            return
        se_entera, _, pasos = avisar(equipos, falla, recibe, respuesta)
        mostrar(f"AVISO para {recibe.nombre}, que creó la respuesta", pasos)
        print(f"{nombre} VE: nada")
        return
    se_entera, desde, pasos = avisar(equipos, falla, creador, pedido)
    mostrar(f"AVISO para {nombre}, que creó el pedido", pasos)
    if not se_entera:
        print(f"{nombre} VE: nada")
    elif desde is None:
        texto = FALLAS[falla.clase][1] + (f", MTU {falla.mtu}" if falla.clase == "mtu" else "")
        print(f"{nombre} VE: un error de su propio sistema: {texto}")
    else:
        print(f"{nombre} VE: un aviso de {desde} ({falla.equipo.nombre}): {mensaje(falla, destino.version)}")


def orden_trazar(red, nombre, texto):
    equipos = leer(red)
    creador, destino = equipo_de(equipos, nombre), direccion_de(equipos, texto)
    print(f"De {nombre} a {destino}, 8 saltos como máximo. Calculado con avisos.py: no hay tiempos.")
    for ttl in range(1, 9):
        sondeo = Paquete(origen_hacia(creador, destino), destino, SONDEO[destino.version], ttl=ttl)
        recibe, falla, _ = viaje(equipos, creador, sondeo)
        if recibe:
            # El destino contesta con otro aviso: nadie escucha en ese puerto.
            falla = Falla(recibe, "ttl")
        se_entera, desde, _ = avisar(equipos, falla, creador, sondeo)
        if not se_entera:
            print(f"{ttl:2}  * * *")
            continue
        marca = "" if recibe else FALLAS[falla.clase][2]
        print(f"{ttl:2}  {destino if recibe else desde or sondeo.origen} {marca}".rstrip())
        if recibe or marca:
            return


def ronda_nueva(azar):
    """Una fila de tres routers y siete envíos, cada uno con una falla o ninguna."""
    a, c = azar.sample(range(10, 200), 2)
    b, x = azar.randint(1, 250), azar.randint(16, 31)
    mtu = azar.randrange(1280, 1484, 4)
    angosto = azar.choice((1, 2))  # el enlace entre r1 y r2 o entre r2 y r3
    calla = azar.choice((1, 2, 3))
    sin_ruta = azar.choice((1, 2, 3))
    enlace = {n: f" mtu {mtu}" if n == angosto else "" for n in (1, 2)}
    base = f"10.{b}.0"
    texto = f"""equipo origen
  interfaz 192.168.{a}.20/24
  ruta 0.0.0.0/0 via 192.168.{a}.1

router r1
  interfaz 192.168.{a}.1/24
  interfaz {base}.1/30{enlace[1]}
  ruta 192.168.{c}.0/24 via {base}.2

router r2
  interfaz {base}.2/30{enlace[1]}
  interfaz {base}.5/30{enlace[2]}
  ruta 192.168.{a}.0/24 via {base}.1
  ruta 192.168.{c}.0/24 via {base}.6

router r3
  interfaz {base}.6/30{enlace[2]}
  interfaz 192.168.{c}.1/24
  ruta 192.168.{a}.0/24 via {base}.5

equipo destino
  interfaz 192.168.{c}.30/24
  ruta 0.0.0.0/0 via 192.168.{c}.1
"""
    texto = texto.replace(f"router r{calla}\n", f"router r{calla}\n  calla\n")
    for n, vecino in ((1, 2), (2, 6)):
        if n < sin_ruta:  # el que se queda sin fila es el primero sin esta
            fila = f"  ruta 172.{x}.0.0/16 via {base}.{vecino}\n"
            texto = texto.replace(f"\nrouter r{n + 1}\n", f"{fila}\nrouter r{n + 1}\n")
    justo, lejos = mtu - 28, f"192.168.{c}.30"
    envios = [
        (lejos, f"datos={justo - azar.randint(0, 3)} df=si ttl=64"),
        (lejos, f"datos={justo + azar.randint(1, 4)} df=si ttl=64"),
        (lejos, f"datos={justo + azar.randint(5, 9)} df=no ttl=64"),
        (lejos, f"datos=56 df=si ttl={azar.randint(1, 3)}"),
        (f"192.168.{c}.{azar.randint(40, 250)}", "datos=56 df=si ttl=64"),
        (f"192.168.{a}.{azar.randint(40, 250)}", "datos=56 df=si ttl=64"),
        (f"172.{x}.{azar.randint(0, 255)}.{azar.randint(1, 254)}", "datos=56 df=si ttl=64"),
    ]
    azar.shuffle(envios)
    return texto, "".join(f"{letra} {destino} {resto}\n" for letra, (destino, resto) in zip("ABCDEFG", envios))


def orden_preparar():
    if TRABAJO.is_symlink() or TRABAJO.exists():
        raise Error("ya hay una carpeta trabajo/: guardala con otro nombre o borrala")
    red, envios = ronda_nueva(random.Random())
    TRABAJO.mkdir()
    (TRABAJO / "ronda.txt").write_text(red, "utf-8")
    (TRABAJO / "envios.txt").write_text(envios, "utf-8")
    (TRABAJO / "respuestas.txt").write_text(
        "# La palabra llega, o tres datos: qué equipo lo nota, la falla (sin-ruta, ausente, ttl o mtu)\n"
        "# y si «origen» se entera (si o no). Por ejemplo: r2 ttl si\n"
        + "".join(f"{linea[0]} = \n" for linea in envios.splitlines()), "utf-8")
    print("Listo: leé trabajo/ronda.txt y trabajo/envios.txt, y completá trabajo/respuestas.txt a mano.")


PALABRAS = {
    "llega": "llega", "arrives": "llega",
    "sin-ruta": "sin-ruta", "no-route": "sin-ruta", "3/0": "sin-ruta",
    "ausente": "ausente", "absent": "ausente", "3/1": "ausente",
    "ttl": "ttl", "11/0": "ttl", "mtu": "mtu", "3/4": "mtu",
    "si": "si", "yes": "si", "no": "no",
}


def leer_respuesta(texto, equipos):
    """{"llega"} o tres datos, en cualquier orden. None si no se entiende."""
    plano = unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()
    partes = plano.replace(",", " ").split()
    dichos = [parte if parte in equipos else PALABRAS.get(parte) for parte in partes]
    if dichos == ["llega"]:
        return {"resultado": "llega"}
    leido = {}
    for dicho in dichos:
        clave = "equipo" if dicho in equipos else "falla" if dicho in FALLAS else "aviso" if dicho in ("si", "no") else None
        if clave is None or clave in leido:
            return None
        leido[clave] = dicho
    return leido if len(leido) == 3 else None


def resolver(equipos, envio):
    destino, *textos = envio
    creador = equipos["origen"]
    pedido = pedido_de(equipos, creador, ipaddress.ip_address(destino), leer_opciones(textos))
    recibe, falla, _ = viaje(equipos, creador, pedido)
    if recibe:
        return {"resultado": "llega"}
    se_entera, _, _ = avisar(equipos, falla, creador, pedido)
    return {"equipo": falla.equipo.nombre, "falla": falla.clase, "aviso": "si" if se_entera else "no"}


def orden_comprobar():
    equipos = leer(TRABAJO / "ronda.txt")
    envios = {linea.split()[0]: linea.split()[1:] for linea in (TRABAJO / "envios.txt").read_text("utf-8").splitlines()}
    escritas = {}
    for linea in (TRABAJO / "respuestas.txt").read_text("utf-8").splitlines():
        letra, igual, texto = linea.partition("=")
        letra = letra.strip().upper()
        if igual and not linea.startswith("#"):
            if letra not in envios or letra in escritas:
                raise Error(f"respuestas.txt: la línea {linea!r} sobra o está repetida")
            escritas[letra] = texto.strip()
    bien = 0
    for letra, envio in envios.items():
        texto = escritas.get(letra, "")
        esperada, dicha = resolver(equipos, envio), leer_respuesta(texto, equipos)
        if not texto:
            print(f"{letra}: sin contestar")
        elif dicha is None:
            print(f"{letra}: no se entiende {texto!r}; va «llega» o, por ejemplo, «r2 ttl si»")
        elif dicha == esperada:
            bien += 1
            print(f"{letra}: bien")
        elif ("resultado" in dicha) != ("resultado" in esperada):
            print(f"{letra}: revisá si llega")
        else:
            print(f"{letra}: revisá", " y ".join(clave for clave in esperada if dicha[clave] != esperada[clave]))
    print(f"{bien} de {len(envios)}")
    return 0 if envios and bien == len(envios) else 1


ORDENES = {"mandar": (orden_mandar, 3, 6), "trazar": (orden_trazar, 3, 3),
           "preparar": (orden_preparar, 0, 0), "comprobar": (orden_comprobar, 0, 0)}


def principal(argumentos):
    funcion, minimo, maximo = ORDENES.get(argumentos[0] if argumentos else "", (None, 0, 0))
    if funcion is None or not minimo <= len(argumentos) - 1 <= maximo:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        return funcion(*argumentos[1:]) or 0
    except (Error, OSError) as error:
        print(f"avisos.py: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
