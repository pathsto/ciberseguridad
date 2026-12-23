#!/usr/bin/env python3
"""Aplica la regla del prefijo más largo a tablas de rutas escritas en texto.

No abre conexiones ni mira la red de la máquina: solo lee archivos.

    rutas.py elegir   RED EQUIPO DIRECCION...   qué fila usa un equipo
    rutas.py recorrer RED ORIGEN DESTINO        la ida y la vuelta, salto a salto
    rutas.py preparar                           arma una ronda en trabajo/
    rutas.py comprobar                          revisa trabajo/respuestas.txt
"""
import ipaddress
import pathlib
import random
import sys

SALTOS_MAXIMOS = 16
TRABAJO = pathlib.Path("trabajo")


class Error(Exception):
    pass


class Equipo:
    def __init__(self, nombre, reenvia):
        self.nombre = nombre
        self.reenvia = reenvia
        self.interfaces = []
        self.rutas = []  # pares (red de destino, siguiente salto o None)

    def direcciones(self):
        return [interfaz.ip for interfaz in self.interfaces]


def leer(ruta):
    """Lee una red. Cada interfaz agrega sola la fila de su red conectada."""
    equipos = {}
    actual = None
    for numero, linea in enumerate(pathlib.Path(ruta).read_text("utf-8").splitlines(), 1):
        partes = linea.split("#")[0].split()
        if not partes:
            continue
        try:
            if partes[0] in ("equipo", "router") and len(partes) == 2:
                if partes[1] in equipos:
                    raise ValueError("nombre repetido")
                actual = equipos[partes[1]] = Equipo(partes[1], partes[0] == "router")
            elif partes[0] == "interfaz" and len(partes) == 2 and actual:
                interfaz = ipaddress.ip_interface(partes[1])
                actual.interfaces.append(interfaz)
                actual.rutas.append((interfaz.network, None))
            elif partes[0] == "ruta" and len(partes) == 4 and partes[2] == "via" and actual:
                actual.rutas.append((ipaddress.ip_network(partes[1]), ipaddress.ip_address(partes[3])))
            else:
                raise ValueError("no se entiende")
        except ValueError as error:
            raise Error(f"{ruta}, línea {numero}: {linea.strip()!r}: {error}") from None
    for equipo in equipos.values():
        if not equipo.interfaces:
            raise Error(f"{ruta}: a {equipo.nombre!r} le falta una línea «interfaz»")
    return equipos


def cubren(equipo, destino):
    """Las filas de la tabla que incluyen al destino."""
    return [fila for fila in equipo.rutas if destino in fila[0]]


def elegir(equipo, destino):
    """De las filas que incluyen al destino, la del prefijo más largo."""
    filas = cubren(equipo, destino)
    return max(filas, key=lambda fila: fila[0].prefixlen) if filas else None


def describir(fila):
    red, salto = fila
    return f"{red} " + (f"via {salto}" if salto else "conectada")


def quien_tiene(equipos, direccion):
    for equipo in equipos.values():
        if direccion in equipo.direcciones():
            return equipo
    return None


def interfaz_hacia(equipo, vecino):
    """La interfaz cuya red incluye al vecino: por ahí se le entrega la trama."""
    return next((i for i in equipo.interfaces if vecino in i.network), None)


def direccion_de_salida(equipo, destino):
    """La dirección con la que sale un paquete creado por ese equipo."""
    fila = elegir(equipo, destino)
    interfaz = interfaz_hacia(equipo, fila[1] or destino) if fila else None
    return interfaz.ip if interfaz else equipo.direcciones()[0]


def viaje(equipos, origen, destino):
    """Sigue un paquete. Devuelve si llegó y una línea por equipo."""
    actual, pasos = origen, []
    for _ in range(SALTOS_MAXIMOS):
        if destino in actual.direcciones():
            return True, pasos + [f"{actual.nombre}: es para él"]
        if actual is not origen and not actual.reenvia:
            return False, pasos + [f"{actual.nombre}: no es para él y no reenvía"]
        fila = elegir(actual, destino)
        if fila is None:
            return False, pasos + [f"{actual.nombre}: ninguna fila incluye a {destino}"]
        pasos.append(f"{actual.nombre}: {describir(fila)}")
        vecino = fila[1] or destino
        if interfaz_hacia(actual, vecino) is None:
            return False, pasos + [f"{vecino} no está en una red conectada a {actual.nombre}: no puede darle la trama"]
        siguiente = quien_tiene(equipos, vecino)
        if siguiente is None:
            return False, pasos + [f"nadie tiene la dirección {vecino}"]
        actual = siguiente
    return False, pasos + [f"sigue dando vueltas después de {SALTOS_MAXIMOS} saltos"]


def direccion(texto):
    try:
        return ipaddress.ip_address(texto)
    except ValueError:
        raise Error(f"{texto!r} no es una dirección IP") from None


def equipo_de(equipos, nombre):
    if nombre not in equipos:
        raise Error(f"no hay un equipo {nombre!r}; están: {', '.join(equipos)}")
    return equipos[nombre]


def orden_elegir(red, nombre, *destinos):
    equipo = equipo_de(leer(red), nombre)
    for texto in destinos:
        destino = direccion(texto)
        print(destino)
        for fila in cubren(equipo, destino):
            print("   la incluye", describir(fila))
        elegida = elegir(equipo, destino)
        print("   usa       ", describir(elegida) if elegida else "ninguna: no hay ruta")


def orden_recorrer(red, origen, destino):
    equipos = leer(red)
    a, b = equipo_de(equipos, origen), equipo_de(equipos, destino)
    llegada = b.direcciones()[0]
    # La respuesta va a la dirección con la que salió el pedido.
    for titulo, desde, hasta in (("IDA", a, llegada), ("VUELTA", b, direccion_de_salida(a, llegada))):
        llego, pasos = viaje(equipos, desde, hasta)
        print(f"{titulo}: de {desde.nombre} a {hasta}")
        for paso in pasos:
            print("  ", paso)
        print("   LLEGA" if llego else "   NO LLEGA")
        if not llego and titulo == "IDA":
            print(f"VUELTA: el pedido no llegó, así que {b.nombre} no contesta.")
            return


def orden_preparar():
    if TRABAJO.is_symlink() or TRABAJO.exists():
        raise Error("ya hay una carpeta trabajo/: guardala con otro nombre o borrala")
    azar = random.Random()
    a, b = azar.randint(16, 31), azar.randrange(8, 240, 8)
    corte = azar.choice((0, 64, 128, 192))
    base = f"172.{a}"
    filas = [
        f"ruta {base}.0.0/16 via 10.9.0.2",
        f"ruta {base}.{b}.0/21 via 10.9.0.6",
        f"ruta {base}.{b + 2}.0/24 via 10.9.0.2",
        f"ruta {base}.{b + 2}.{corte}/26 via 10.9.0.10",
    ]
    con_defecto = azar.random() < 0.5
    if con_defecto:
        filas.append("ruta 0.0.0.0/0 via 10.9.0.10")
    azar.shuffle(filas)
    destinos = [
        f"{base}.{b + 2}.{corte + azar.randint(1, 62)}",
        f"{base}.{b + 2}.{(corte + 64) % 256 + azar.randint(1, 62)}",
        f"{base}.{b + 7}.{azar.randint(1, 254)}",
        f"{base}.{b + 8}.{azar.randint(1, 254)}",
        "10.9.0.6",
        f"203.0.113.{azar.randint(1, 254)}",
    ]
    azar.shuffle(destinos)
    TRABAJO.mkdir()
    tabla = ["router ronda", "interfaz 10.9.0.1/30", "interfaz 10.9.0.5/30", "interfaz 10.9.0.9/30"]
    (TRABAJO / "ronda.txt").write_text("\n  ".join(tabla + filas) + "\n", "utf-8")
    (TRABAJO / "respuestas.txt").write_text(
        "# Al lado de cada destino, el prefijo completo de la fila que usa «ronda», como 172.16.0.0/16, o la palabra ninguna.\n"
        + "".join(f"{destino} = \n" for destino in destinos), "utf-8")
    print("Listo: leé trabajo/ronda.txt y completá trabajo/respuestas.txt a mano.")


def leer_respuesta(texto):
    """Un prefijo, None si dice «ninguna», o un ValueError si no es un prefijo completo."""
    if texto.lower() == "ninguna":
        return None
    if texto.lower() == "default":
        return ipaddress.ip_network("0.0.0.0/0")
    if "/" not in texto:
        raise ValueError("falta el largo")
    return ipaddress.ip_network(texto)


def orden_comprobar():
    ronda = equipo_de(leer(TRABAJO / "ronda.txt"), "ronda")
    bien = total = 0
    for linea in (TRABAJO / "respuestas.txt").read_text("utf-8").splitlines():
        if "=" not in linea or linea.startswith("#"):
            continue
        destino, respuesta = (parte.strip() for parte in linea.split("=", 1))
        total += 1
        if not respuesta:
            print(f"{destino}: sin contestar")
            continue
        try:
            contestada = leer_respuesta(respuesta)
        except ValueError:
            print(f"{destino}: no se entiende {respuesta!r}; escribí el prefijo completo, como 172.16.0.0/16")
            continue
        elegida = elegir(ronda, direccion(destino))
        if contestada == (elegida[0] if elegida else None):
            bien += 1
            print(f"{destino}: bien")
        else:
            print(f"{destino}: revisala; filas que incluyen esta dirección: {len(cubren(ronda, direccion(destino)))}")
    print(f"{bien} de {total}")
    return 0 if total == 6 and bien == total else 1


ORDENES = {"elegir": (orden_elegir, 3, 99), "recorrer": (orden_recorrer, 3, 3),
           "preparar": (orden_preparar, 0, 0), "comprobar": (orden_comprobar, 0, 0)}


def principal(argumentos):
    funcion, minimo, maximo = ORDENES.get(argumentos[0] if argumentos else "", (None, 0, 0))
    if funcion is None or not minimo <= len(argumentos) - 1 <= maximo:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        return funcion(*argumentos[1:]) or 0
    except (Error, OSError) as error:
        print(f"rutas.py: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(principal(sys.argv[1:]))
