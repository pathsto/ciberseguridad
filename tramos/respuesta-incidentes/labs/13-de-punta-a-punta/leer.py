#!/usr/bin/env python3
"""Lee una imagen ext4 sin montarla y sin escribir en ella. Para quien no tiene Sleuth Kit.

    python3 leer.py fls IMAGEN              lo mismo que   fls -r -m / IMAGEN
    python3 leer.py mactime ARCHIVO         lo mismo que   mactime -d -y -z UTC -b ARCHIVO
    python3 leer.py icat IMAGEN INODO       lo mismo que   icat IMAGEN INODO
    python3 leer.py buscar IMAGEN PALABRA   en qué archivos aparece ese texto, con su inodo
    python3 leer.py libres IMAGEN           el texto que hay en los bloques que ningún archivo usa

Hace solo eso, y solo con imágenes chicas como la de la práctica. No escribe en la imagen ni ejecuta nada.
"""
import stat
import sys
from datetime import datetime, timezone
from pathlib import Path

# fls muestra primero, en la carpeta raíz, las que suelen tener archivos de personas, y después las demás.
PRIMERO, DESPUES, AL_FINAL = ("users", "documents and settings", "home", "programdata"), ("windows",), ("pagefile", "hiberfil")
TIPOS = {1: "r", 2: "d", 3: "c", 4: "b", 5: "p", 6: "s", 7: "l"}


class Imagen:
    def __init__(self, ruta):
        self.datos = Path(ruta).read_bytes()
        s = self.datos[1024:2048]
        if s[0x38:0x3A] != b"\x53\xef":
            raise ValueError("no es ext4 / not ext4")
        self.bloque = 1024 << self.numero(s, 0x18)
        self.inodos, self.por_grupo = self.numero(s, 0), self.numero(s, 0x28)
        self.largo_inodo = self.numero(s, 0x58, 2)
        self.largo_grupo = self.numero(s, 0xFE, 2) if self.numero(s, 0x60) & 0x80 else 32
        self.grupos = (self.numero(s, 0x14) + 1) * self.bloque

    @staticmethod
    def numero(datos, lugar, largo=4):
        return int.from_bytes(datos[lugar:lugar + largo], "little")

    def inodo(self, n):
        """Los metadatos de un archivo: tipo, permisos, dueños, tamaño y cuatro fechas."""
        if not 1 <= n <= self.inodos:
            raise ValueError(f"inodo {n}")
        grupo = self.grupos + (n - 1) // self.por_grupo * self.largo_grupo
        tabla = self.numero(self.datos, grupo + 8) + (self.numero(self.datos, grupo + 0x28) << 32 if self.largo_grupo > 32 else 0)
        lugar = tabla * self.bloque + (n - 1) % self.por_grupo * self.largo_inodo
        i = self.datos[lugar:lugar + self.largo_inodo]
        v = lambda en, largo=4: self.numero(i, en, largo)
        return {"modo": v(0, 2), "uid": v(2, 2) | v(0x78, 2) << 16, "gid": v(0x18, 2) | v(0x7A, 2) << 16, "tamano": v(4) | v(0x6C) << 32,
                "a": v(8), "c": v(0xC), "m": v(0x10), "b": v(0x90) if self.largo_inodo > 128 else 0, "marcas": v(0x20), "mapa": i[0x28:0x64]}

    def tramos(self, nodo):
        """(bloque del archivo, bloque de la imagen, cantidad) de cada extent."""
        cantidad, nivel = self.numero(nodo, 2, 2), self.numero(nodo, 6, 2)
        for k in range(cantidad):
            e = nodo[12 + 12 * k:24 + 12 * k]
            if nivel:
                hijo = self.numero(e, 4) | self.numero(e, 8, 2) << 32
                yield from self.tramos(self.datos[hijo * self.bloque:(hijo + 1) * self.bloque])
            else:
                yield self.numero(e, 0), self.numero(e, 8) | self.numero(e, 6, 2) << 32, self.numero(e, 4, 2)

    def contenido(self, n):
        i = self.inodo(n)
        if stat.S_ISLNK(i["modo"]) and i["tamano"] < 60:
            return i["mapa"][:i["tamano"]]
        if not i["marcas"] & 0x80000:
            return b""
        salida = bytearray(i["tamano"])
        for desde, donde, cuantos in self.tramos(i["mapa"]):
            pedazo = self.datos[donde * self.bloque:(donde + cuantos) * self.bloque]
            inicio = desde * self.bloque
            salida[inicio:inicio + len(pedazo)] = pedazo
        return bytes(salida[:i["tamano"]])

    def nombres(self, n):
        """(nombre, inodo, tipo) de lo que hay en una carpeta, en el orden en que está en el disco."""
        datos, lugar = self.contenido(n), 0
        while lugar + 8 <= len(datos):
            hijo, largo, del_nombre, tipo = self.numero(datos, lugar), self.numero(datos, lugar + 4, 2), datos[lugar + 6], datos[lugar + 7]
            nombre = datos[lugar + 8:lugar + 8 + del_nombre].decode("utf-8", "replace")
            if hijo and nombre not in (".", "..") and tipo in TIPOS:
                yield nombre, hijo, tipo
            lugar += max(largo, 8)

    def recorrer(self, n=2, carpeta="/"):
        """(ruta, inodo, letra del tipo) de cada nombre, en el orden en que los muestra fls."""
        lista = list(self.nombres(n))
        if n == 2:
            lista.sort(key=lambda e: 0 if e[0].lower().startswith(PRIMERO) else 2 if e[0].lower().startswith(DESPUES) else 3 if e[0].lower().startswith(AL_FINAL) else 1)
        for nombre, hijo, tipo in lista:
            yield carpeta + nombre, hijo, TIPOS[tipo]
            if tipo == 2:
                yield from self.recorrer(hijo, carpeta + nombre + "/")


def buscar(ruta, palabra):
    imagen = Imagen(ruta)
    for nombre, n, tipo in imagen.recorrer():
        if tipo == "r":
            for renglon in imagen.contenido(n).decode("utf-8", "replace").splitlines():
                if palabra in renglon:
                    yield f"{n}  {nombre}: {renglon}"


def libres(ruta):
    """El mapa de bloques dice cuáles están en uso. Acá hay un solo grupo, y el bloque 1 es el primer bit."""
    imagen = Imagen(ruta)
    mapa = imagen.datos[imagen.numero(imagen.datos, imagen.grupos) * imagen.bloque:][:imagen.bloque]
    for i in range(len(imagen.datos) // imagen.bloque - 1):
        if not mapa[i // 8] >> i % 8 & 1:
            pedazo = imagen.datos[(i + 1) * imagen.bloque:(i + 2) * imagen.bloque]
            if any(pedazo):
                yield f"--- bloque {i + 1}"
                yield pedazo.rstrip(b"\0").decode("utf-8", "replace")


def fls(ruta):
    imagen = Imagen(ruta)
    for nombre, n, tipo in imagen.recorrer():
        i = imagen.inodo(n)
        if tipo == "l":
            nombre += " -> " + imagen.contenido(n).decode("utf-8", "replace")
        modo = stat.filemode(i["modo"])
        modo = "r" + modo[1:] if tipo == "r" else modo
        yield f"0|{nombre}|{n}|{tipo}/{modo}|{i['uid']}|{i['gid']}|{i['tamano']}|{i['a']}|{i['m']}|{i['c']}|{i['b']}"
    # Sleuth Kit agrega al final una carpeta que no existe en el disco, para los archivos sin nombre.
    yield f"0|/$OrphanFiles|{imagen.inodos + 1}|V/V---------|0|0|0|0|0|0|0"


def mactime(renglones):
    fechas, otros = {}, {}
    for renglon in renglones:
        campos = renglon.rstrip("\r\n").split("|")
        if len(campos) < 11 or not any(int(c) for c in campos[7:11]):
            continue
        _, nombre, n, modo, uid, gid, tamano, *cuatro = campos
        otros[nombre] = (tamano, modo, uid, gid)
        for letra, segundos in zip("amcb", cuatro):
            fechas.setdefault((f"{int(segundos):010},{n},{nombre}", int(segundos), n, nombre), set()).add(letra)
    yield "Date,Size,Type,Mode,UID,GID,Meta,File Name"
    for (_, segundos, n, nombre), letras in sorted(fechas.items()):
        hora = datetime.fromtimestamp(segundos, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if segundos else "0000-00-00T00:00:00Z"
        tamano, modo, uid, gid = otros[nombre]
        macb = "".join(letra if letra in letras else "." for letra in "macb")
        entre_comillas = '"' + nombre.replace('"', '""') + '"'
        yield f"{hora},{tamano},{macb},{modo},{uid},{gid},{n},{entre_comillas}"


if __name__ == "__main__":
    orden, *resto = sys.argv[1:] or [""]
    try:
        if orden == "fls" and len(resto) == 1:
            salida = "".join(r + "\n" for r in fls(resto[0])).encode()
        elif orden == "mactime" and len(resto) == 1:
            salida = "".join(r + "\n" for r in mactime(Path(resto[0]).read_text(encoding="utf-8").splitlines())).encode()
        elif orden == "buscar" and len(resto) == 2:
            salida = "".join(r + "\n" for r in buscar(*resto)).encode()
        elif orden == "libres" and len(resto) == 1:
            salida = "".join(r + "\n" for r in libres(resto[0])).encode()
        elif orden == "icat" and len(resto) == 2 and resto[1].isdigit():
            salida = Imagen(resto[0]).contenido(int(resto[1]))
        else:
            sys.exit(__doc__)
    except (OSError, ValueError) as error:
        sys.exit(f"No pude leer / I couldn't read: {error}")
    try:
        sys.stdout.buffer.write(salida)
        sys.stdout.flush()
    except BrokenPipeError:
        sys.stderr.close()  # Por ejemplo, con «| head».
