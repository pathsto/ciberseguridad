#!/usr/bin/env python3
"""Aplica las reglas de un switch y de ARP a una red escrita en texto.

No abre conexiones ni mira la red de la máquina: solo lee archivos.

    red.py seguir ARCHIVO            cada trama, por dónde sale y las tablas al final
    red.py capturar ARCHIVO EQUIPO   solo las tramas que pasan por el cable de ese equipo
    red.py preparar                  arma una ronda en trabajo/
    red.py comprobar                 revisa trabajo/respuestas.txt
"""
import ipaddress
import pathlib
import random
import re
import sys

TODOS = "todos"  # el broadcast de Ethernet, ff:ff:ff:ff:ff:ff
TRABAJO = pathlib.Path("trabajo")
PREGUNTAS = 8
SALTOS_MAXIMOS = 8


class Error(Exception):
    pass


class Equipo:
    def __init__(self, nombre, puerto, ip, salida, reenvia):
        self.nombre = nombre
        self.puerto = puerto
        self.interfaz = ip
        self.ip = ip.ip if ip else None
        self.salida = salida  # la IP de su default gateway, o None
        self.reenvia = reenvia
        self.encendido = True
        self.vecinos = {}  # IP -> (equipo dueño de la dirección Ethernet, momento)


class Red:
    def __init__(self):
        self.reloj = 0
        self.puertos = 0
        self.vence_switch = 120
        self.vence_vecinos = 900
        self.equipos = {}
        self.tabla = {}  # nombre del dueño de la dirección Ethernet -> (puerto, momento)
        self.tramas = []

    # El switch

    def conocido(self, nombre):
        """El puerto donde el switch aprendió esa dirección, si no venció."""
        puerto, momento = self.tabla.get(nombre, (None, 0))
        return puerto if puerto and self.reloj - momento < self.vence_switch else None

    def trama(self, origen, destino, que):
        """Pasa una trama por el switch y devuelve los equipos que la usan."""
        entra = origen.puerto
        antes = self.conocido(origen.nombre)
        self.tabla[origen.nombre] = (entra, self.reloj)  # primero aprende del origen
        if antes in (None, entra):
            aprende = f"{'renueva' if antes else 'aprende'} {origen.nombre} en el {entra}"
        else:
            aprende = f"{origen.nombre} estaba en el {antes}, ahora en el {entra}"
        if destino == TODOS:
            sale, motivo = None, "es un broadcast"
        else:
            sale = self.conocido(destino)
            motivo = f"no tiene a {destino} en la tabla" if sale is None else f"tiene a {destino} ahí"
        if sale == entra:
            salen, motivo = [], f"{destino} está del lado por el que entró"
        else:
            salen = [sale] if sale else [p for p in range(1, self.puertos + 1) if p != entra]
        llega = [e for e in self.equipos.values() if e.puerto in salen and e.encendido]
        usan = [e for e in llega if destino in (TODOS, e.nombre)]
        self.tramas.append({
            "momento": self.reloj, "origen": origen.nombre, "destino": destino, "que": que, "entra": entra,
            "aprende": aprende, "salen": salen, "motivo": motivo,
            "llega": [e.nombre for e in llega],
        })
        return usan

    # Los equipos

    def recibir_arp(self, equipo, ip, dueno, es_para_el):
        """Lo que hace el RFC 826: actualiza lo que ya tenía y agrega solo si le hablan a él."""
        if es_para_el or self.vecino(equipo, ip):
            equipo.vecinos[ip] = (dueno, self.reloj)

    def vecino(self, equipo, ip):
        dueno, momento = equipo.vecinos.get(ip, (None, 0))
        return dueno if dueno and self.reloj - momento < self.vence_vecinos else None

    def resolver(self, equipo, ip):
        """Busca en la tabla de vecinos y, si no está, pregunta por ARP."""
        if self.vecino(equipo, ip):
            return self.vecino(equipo, ip)
        for otro in self.trama(equipo, TODOS, f"ARP: ¿quién tiene {ip}? Contestale a {equipo.ip}"):
            es_para_el = otro.ip == ip
            self.recibir_arp(otro, equipo.ip, equipo.nombre, es_para_el)
            if es_para_el:
                for destino in self.trama(otro, equipo.nombre, f"ARP: {ip} soy yo, {otro.nombre}"):
                    self.recibir_arp(destino, ip, otro.nombre, True)
        return self.vecino(equipo, ip)

    def enviar(self, equipo, destino, origen=None, saltos=SALTOS_MAXIMOS):
        """Manda un paquete IP. Devuelve el equipo donde termina, o None."""
        if destino == equipo.ip:
            return equipo
        siguiente = destino if destino in equipo.interfaz.network else equipo.salida
        if siguiente is None:
            self.nota(f"{equipo.nombre} no manda nada: {destino} no está en su red y no tiene default gateway")
            return None
        dueno = self.resolver(equipo, siguiente)
        if dueno is None:
            self.nota(f"{equipo.nombre} no manda el paquete: nadie contestó por {siguiente}")
            return None
        for otro in self.trama(equipo, dueno, f"IP: de {origen or equipo.ip} a {destino}"):
            if destino == otro.ip:
                return otro
            if not otro.reenvia:
                self.nota(f"{otro.nombre} descarta el paquete: {destino} no es su IP y no reenvía")
            elif destino not in otro.interfaz.network:
                self.nota(f"{otro.nombre} reenvía el paquete por su otra red, que este programa no muestra")
                return otro
            elif saltos:
                return self.enviar(otro, destino, origen or equipo.ip, saltos - 1)
        return None

    def pedir(self, equipo, destino):
        fin = self.enviar(equipo, destino)
        if fin is None:
            return
        if fin.ip != destino:
            self.nota(f"se supone que {destino} contesta y que la respuesta vuelve por {fin.nombre}")
        self.enviar(fin, equipo.ip, destino)

    def nota(self, texto):
        self.tramas.append({"momento": self.reloj, "nota": texto})


def entero(texto):
    if not re.fullmatch(r"[0-9]+", texto):
        raise ValueError(f"{texto!r} no es un número")
    return int(texto)


def puerto_libre(red, texto):
    puerto = entero(texto)
    if not 1 <= puerto <= red.puertos:
        raise ValueError(f"el switch tiene puertos del 1 al {red.puertos}")
    if any(e.puerto == puerto for e in red.equipos.values()):
        raise ValueError(f"el puerto {puerto} ya está ocupado")
    return puerto


def equipo_de(red, nombre):
    if nombre not in red.equipos:
        raise ValueError(f"no hay un equipo {nombre!r}; están: {', '.join(red.equipos)}")
    return red.equipos[nombre]


def ejecutar(red, partes):
    orden, resto = partes[0], partes[1:]
    if orden == "puertos" and len(resto) == 1:
        red.puertos = entero(resto[0])
    elif orden == "vence" and len(resto) == 2 and resto[0] in ("switch", "vecinos"):
        setattr(red, f"vence_{resto[0]}", entero(resto[1]))
    elif orden in ("equipo", "router") and len(resto) in (3, 5, 7) and resto[1::2] == ["puerto", "ip", "via"][:len(resto) // 2]:
        nombre, datos = resto[0], dict(zip(resto[1::2], resto[2::2]))
        if nombre in red.equipos or nombre == TODOS:
            raise ValueError(f"el nombre {nombre!r} ya se usa")
        ip = ipaddress.IPv4Interface(datos["ip"]) if "ip" in datos else None
        if ip and any(e.ip == ip.ip for e in red.equipos.values()):
            raise ValueError(f"la dirección {ip.ip} ya se usa")
        salida = ipaddress.IPv4Address(datos["via"]) if "via" in datos else None
        red.equipos[nombre] = Equipo(nombre, puerto_libre(red, datos["puerto"]), ip, salida, orden == "router")
    elif orden == "trama" and len(resto) == 2:
        if resto[1] != TODOS:
            equipo_de(red, resto[1])
        if resto[0] == resto[1]:
            raise ValueError("el origen y el destino son el mismo")
        if not equipo_de(red, resto[0]).encendido:
            raise ValueError(f"{resto[0]} está apagado")
        red.trama(red.equipos[resto[0]], resto[1], "datos")
    elif orden in ("enviar", "pedir") and len(resto) == 2:
        equipo = equipo_de(red, resto[0])
        if equipo.interfaz is None or not equipo.encendido:
            raise ValueError(f"{equipo.nombre} no tiene IP o está apagado")
        getattr(red, orden)(equipo, ipaddress.IPv4Address(resto[1]))
    elif orden == "esperar" and len(resto) == 1:
        red.reloj += entero(resto[0])
    elif orden == "mover" and len(resto) == 2:
        equipo_de(red, resto[0]).puerto = puerto_libre(red, resto[1])
    elif orden in ("apagar", "encender") and len(resto) == 1:
        equipo_de(red, resto[0]).encendido = orden == "encender"
    elif orden == "vaciar" and resto == ["switch"]:
        red.tabla.clear()
    elif orden == "vaciar" and len(resto) == 1:
        equipo_de(red, resto[0]).vecinos.clear()
    else:
        raise ValueError("no se entiende")


def correr(ruta):
    red = Red()
    for numero, linea in enumerate(pathlib.Path(ruta).read_text("utf-8").splitlines(), 1):
        partes = linea.split("#")[0].split()
        if not partes:
            continue
        try:
            ejecutar(red, partes)
        except ValueError as error:
            raise Error(f"{ruta}, línea {numero}: {linea.strip()!r}: {error}") from None
    return red


def lista(cosas, vacia="nadie"):
    return " ".join(str(cosa) for cosa in cosas) or vacia


def orden_seguir(archivo):
    red = correr(archivo)
    numero = 0
    for t in red.tramas:
        if "nota" in t:
            print(f"     ({t['nota']})")
            continue
        numero += 1
        print(f"{numero:3}. {t['momento']:>4} s  {t['origen']} -> {t['destino']}  {t['que']}")
        print(f"     entra por {t['entra']}: {t['aprende']}")
        print(f"     sale por {lista(t['salen'], 'ningún puerto')}: {t['motivo']}")
        print(f"     llega a: {lista(t['llega'])}")
    print(f"\nTabla del switch a los {red.reloj} s (dirección de, puerto)")
    for nombre in sorted(red.tabla):
        if red.conocido(nombre):
            print(f"  {nombre} {red.conocido(nombre)}")
    for equipo in red.equipos.values():
        if equipo.interfaz:
            pares = [f"{ip} es {red.vecino(equipo, ip)}" for ip in sorted(equipo.vecinos) if red.vecino(equipo, ip)]
            print(f"Vecinos de {equipo.nombre}: {', '.join(pares) or 'ninguno'}")


def orden_capturar(archivo, nombre):
    red = correr(archivo)
    if nombre not in red.equipos:
        raise Error(f"no hay un equipo {nombre!r}; están: {', '.join(red.equipos)}")
    for t in red.tramas:
        if "nota" not in t and nombre in [t["origen"], *t["llega"]]:
            print(f"{t['momento']:>4} s  {t['origen']} -> {t['destino']}  {t['que']}")


def sortear(azar):
    """Una lista de sucesos al azar. Puede salir floja: por eso se elige en orden_preparar."""
    nombres = ["edicion", "impresora", "notebook", "router"]
    lineas, libre, tramas = [], 5, 0
    while tramas < PREGUNTAS:
        suceso = azar.random()
        if suceso < 0.32 and not (lineas and lineas[-1].startswith("trama")):
            continue  # entre dos sucesos siempre hay una trama
        if suceso < 0.12:
            lineas.append(f"mover notebook {libre}")
            libre = 8 - libre  # va y viene entre el 3 y el 5
        elif suceso < 0.27:
            lineas.append(f"esperar {azar.choice((50, 70, 200))}")
        elif suceso < 0.32:
            lineas.append("vaciar switch")
        else:
            origen, destino = azar.sample(nombres, 2)
            lineas.append(f"trama {origen} {TODOS if azar.random() < 0.15 else destino}")
            tramas += 1
    return lineas


def variada(red):
    """Pide que la ronda tenga de todo, también una entrada que quedó vieja y una que venció."""
    unicast = [t for t in red.tramas if t["destino"] != TODOS]
    vistos, vencida = set(), False
    for t in red.tramas:
        vencida = vencida or (t["destino"] in vistos and len(t["salen"]) > 1)
        vistos.add(t["origen"])
    conocidas = [t for t in unicast if len(t["salen"]) == 1]
    return (len(unicast) < PREGUNTAS and 3 <= len(conocidas) <= 5 and vencida
            and any(not t["llega"] for t in conocidas))


def orden_preparar():
    if TRABAJO.is_symlink() or TRABAJO.exists():
        raise Error("ya hay una carpeta trabajo/: guardala con otro nombre o borrala")
    azar = random.Random()
    TRABAJO.mkdir()
    ronda = TRABAJO / "ronda.txt"
    base = ["# Los puertos 3 y 5 llevan a un switch chico cada uno, siempre encendido.",
            "puertos 5", "vence switch 120", "equipo edicion puerto 1", "equipo impresora puerto 2",
            "equipo notebook puerto 3", "router router puerto 4", ""]
    while True:
        ronda.write_text("\n".join(base + sortear(azar)) + "\n", "utf-8")
        red = correr(ronda)
        if variada(red):
            break
    (TRABAJO / "respuestas.txt").write_text(
        "# Al lado de cada trama, los puertos por los que sale, en cualquier orden. Por ejemplo: 1 2 5\n"
        + "".join(f"{n}. {t['origen']} -> {t['destino']} = \n" for n, t in enumerate(red.tramas, 1)), "utf-8")
    print("Listo: leé trabajo/ronda.txt y completá trabajo/respuestas.txt a mano.")


def leer_puertos(texto):
    """Un conjunto de puertos. Acepta espacios, comas, «y» o «and», y cualquier orden."""
    partes = [p for p in re.split(r"[\s,]+|\by\b|\band\b", texto.lower()) if p]
    return {entero(p) for p in partes}


def orden_comprobar():
    red = correr(TRABAJO / "ronda.txt")
    dadas = {}
    for linea in (TRABAJO / "respuestas.txt").read_text("utf-8").splitlines():
        hallado = re.fullmatch(r"\s*(\d+)\.[^=]*=(.*)", linea)
        if hallado:
            if hallado[1] in dadas:
                raise Error(f"la trama {hallado[1]} está dos veces en respuestas.txt")
            dadas[hallado[1]] = hallado[2].strip()
    bien = 0
    for numero, t in enumerate(red.tramas, 1):
        respuesta = dadas.get(str(numero), "")
        titulo = f"{numero}. {t['origen']} -> {t['destino']}"
        if not respuesta:
            print(f"{titulo}: sin contestar")
            continue
        try:
            puertos = leer_puertos(respuesta)
        except ValueError:
            print(f"{titulo}: no se entiende {respuesta!r}; escribí solo números de puerto, como 1 2 5")
            continue
        if puertos == set(t["salen"]):
            bien += 1
            print(f"{titulo}: bien")
        else:
            print(f"{titulo}: revisala")
    print(f"{bien} de {len(red.tramas)}")
    return 0 if red.tramas and bien == len(red.tramas) else 1


ORDENES = {"seguir": (orden_seguir, 1), "capturar": (orden_capturar, 2),
           "preparar": (orden_preparar, 0), "comprobar": (orden_comprobar, 0)}


def principal(argumentos):
    funcion, cuantos = ORDENES.get(argumentos[0] if argumentos else "", (None, 0))
    if funcion is None or len(argumentos) - 1 != cuantos:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        return funcion(*argumentos[1:]) or 0
    except (Error, OSError) as error:
        print(f"red.py: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
