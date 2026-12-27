"""Escribe una imagen ext4 chica desde Python, sin montarla, sin ser root y sin e2fsprogs. Sirve en Linux, macOS y Windows.

Es la versión mínima que alcanza para leer: un solo grupo, bloques de 1 KB, sin journal y sin sumas de control.
La clase 5 lo hace con mke2fs y debugfs, que es lo que conviene copiar para tu proyecto si tenés Linux.
"""
import struct
from datetime import datetime, timezone

BLOQUE, INODO, INODOS, BLOQUES = 1024, 256, 256, 2048
MAPA_BLOQUES, MAPA_INODOS, TABLA = 3, 4, 5
PRIMERO = TABLA + INODOS * INODO // BLOQUE
TIPOS = {"carpeta": (0o040000, 2), "archivo": (0o100000, 1), "enlace": (0o120000, 7)}


def segundos(texto):
    """«2027-11-08 02:41:10», en UTC."""
    return int(datetime.strptime(texto, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc).timestamp())


def construir(disco, salida, borrado=(), nombre="socios"):
    """disco: {ruta: datos}. borrado: [(bloque, bytes)], lo que quedó en bloques que ningún archivo usa."""
    imagen, usados = bytearray(BLOQUES * BLOQUE), set(range(1, PRIMERO))
    apartados = {b for b, _ in borrado} | {d["bloque"] for d in disco.values() if d.get("bloque")}
    rutas = ["/", "/lost+found"] + sorted(r for r in disco if r != "/lost+found")
    inodo = {"/": 2, "/lost+found": 11, **{r: 12 + i for i, r in enumerate(rutas[2:])}}
    if len(rutas) + 10 > INODOS:
        raise ValueError("no entran tantos archivos")
    mejor = segundos("2027-03-01 12:00:00")

    def pedir(cuantos):
        """Bloques seguidos. Los apartados no se tocan."""
        desde = PRIMERO
        while any(b in usados or b in apartados for b in range(desde, desde + cuantos)):
            desde += 1
        return desde

    def ocupar(datos, desde=None):
        cuantos = -(-len(datos) // BLOQUE)
        desde = desde or pedir(cuantos)
        if desde + cuantos > BLOQUES:
            raise ValueError("la imagen se llenó")
        usados.update(range(desde, desde + cuantos))
        imagen[desde * BLOQUE:desde * BLOQUE + len(datos)] = datos
        return desde, cuantos

    def carpeta(ruta):
        madre = ruta.rsplit("/", 1)[0] or "/"
        hijas = [r for r in rutas if r != "/" and (r.rsplit("/", 1)[0] or "/") == ruta]
        entradas = [(".", inodo[ruta], 2), ("..", inodo[madre], 2)]
        entradas += [(r.rsplit("/", 1)[1], inodo[r], TIPOS[tipo(r)][1]) for r in hijas]
        bloques, actual = [], []
        for e in entradas:
            if sum(8 + -(-len(x[0].encode()) // 4) * 4 for x in [*actual, e]) > BLOQUE:
                bloques.append(actual)
                actual = []
            actual.append(e)
        datos = b""
        for bloque in [*bloques, actual]:
            pedazo = b""
            for i, (n, numero, t) in enumerate(bloque):
                n = n.encode()
                largo = 8 + -(-len(n) // 4) * 4 if i < len(bloque) - 1 else BLOQUE - len(pedazo)
                pedazo += (struct.pack("<IHBB", numero, largo, len(n), t) + n).ljust(largo, b"\0")
            datos += pedazo
        return datos, 2 + sum(tipo(r) == "carpeta" for r in hijas)

    def tipo(ruta):
        d = disco.get(ruta, {})
        return "enlace" if d.get("enlace") else "archivo" if d.get("contenido") is not None else "carpeta"

    for ruta in rutas:
        d = disco.get(ruta, {})
        clase, enlaces, mapa, marcas, bloques = tipo(ruta), 1, b"", 0x80000, 0
        fechas = {k: segundos(v) for k, v in d["fechas"].items()} if d.get("fechas") else dict.fromkeys("amcb", mejor)
        if clase == "enlace":
            datos = d["enlace"].encode()
            mapa, marcas = datos, 0
        else:
            datos, enlaces = carpeta(ruta) if clase == "carpeta" else (d["contenido"].encode("utf-8"), 1)
            mapa = struct.pack("<HHHHI", 0xF30A, 0, 4, 0, 0)
            if datos:
                desde, bloques = ocupar(datos, d.get("bloque"))
                mapa = struct.pack("<HHHHI", 0xF30A, 1, 4, 0, 0) + struct.pack("<IHHI", 0, bloques, 0, desde)
        modo = TIPOS[clase][0] | (0o777 if clase == "enlace" else d.get("modo") or (0o755 if clase == "carpeta" else 0o644))
        usuario, grupo = d.get("dueno", (0, 0))
        i = struct.pack("<HHIIIIIHHII", modo, usuario, len(datos), fechas["a"], fechas["c"], fechas["m"], 0, grupo, enlaces, bloques * 2, marcas)
        i = (i + bytes(4) + mapa.ljust(60, b"\0")).ljust(0x80, b"\0") + struct.pack("<HHIIII", 32, 0, 0, 0, 0, fechas["b"])
        lugar = TABLA * BLOQUE + (inodo[ruta] - 1) * INODO
        imagen[lugar:lugar + len(i)] = i

    for bloque, datos in borrado:
        if bloque in usados:
            raise ValueError(f"el bloque {bloque} está en uso")
        imagen[bloque * BLOQUE:bloque * BLOQUE + len(datos)] = datos

    def bits(donde, puestos):
        for b in puestos:
            imagen[donde * BLOQUE + b // 8] |= 1 << b % 8

    en_uso = 11 + len(rutas) - 2
    bits(MAPA_BLOQUES, [b - 1 for b in usados] + list(range(BLOQUES - 1, BLOQUE * 8)))
    bits(MAPA_INODOS, list(range(en_uso)) + list(range(INODOS, BLOQUE * 8)))
    carpetas, quedan = sum(tipo(r) == "carpeta" for r in rutas), BLOQUES - 1 - len(usados)
    grupo = struct.pack("<IIIHHH", MAPA_BLOQUES, MAPA_INODOS, TABLA, quedan, INODOS - en_uso, carpetas)
    imagen[2 * BLOQUE:2 * BLOQUE + len(grupo)] = grupo
    ultima = max(segundos(d["fechas"]["c"]) for d in disco.values())
    s = bytearray(BLOQUE)
    struct.pack_into("<IIIIIIIIIIIIIHHHHHHIIIIHHIHHIII", s, 0, INODOS, BLOQUES, 0, quedan, INODOS - en_uso, 1, 0, 0, 8192, 8192, INODOS,
                     ultima, ultima, 1, 0xFFFF, 0xEF53, 1, 1, 0, mejor, 0, 0, 1, 0, 0, 11, INODO, 0, 0, 0x42, 0x41)
    s[0x68:0x78] = b"TOTORAL-SOCIOS-1"
    s[0x78:0x78 + len(nombre)] = nombre.encode()
    struct.pack_into("<I", s, 0x108, mejor)
    struct.pack_into("<HH", s, 0x15C, 32, 32)
    imagen[BLOQUE:2 * BLOQUE] = s
    with open(salida, "wb") as archivo:
        archivo.write(imagen)
