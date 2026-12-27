#!/usr/bin/env python3
"""Lee la imagen de un disquete FAT12 sin montarla y sin escribir en ella. Para quien no tiene Sleuth Kit ni xxd.

    python3 leer.py fls IMAGEN                   lo mismo que   fls IMAGEN
    python3 leer.py istat IMAGEN NUMERO          lo mismo que   istat -z UTC IMAGEN NUMERO
    python3 leer.py icat IMAGEN NUMERO           lo mismo que   icat IMAGEN NUMERO
    python3 leer.py xxd IMAGEN DESDE CUANTOS     lo mismo que   xxd -s DESDE -l CUANTOS IMAGEN

Hace solo eso, y solo con el directorio raíz de un FAT12: no entra en carpetas ni lee nombres largos.
"""
import sys
from pathlib import Path

PRIMERO = 3  # Sleuth Kit numera las entradas del directorio raíz desde el 3.
ATRIBUTOS = ((1, "Read Only"), (2, "Hidden"), (4, "System"), (0x20, "Archive"))


def numero(datos, lugar, largo=2):
    return int.from_bytes(datos[lugar:lugar + largo], "little")


class Imagen:
    def __init__(self, ruta):
        self.datos = d = Path(ruta).read_bytes()
        if len(d) < 512 or d[510:512] != b"\x55\xaa" or numero(d, 11) != 512 or not d[13] or d[16] not in (1, 2):
            raise ValueError("no es un FAT12 / not a FAT12")
        self.por_cluster, self.copias = d[13], d[16]
        self.sectores, self.fat = numero(d, 19), numero(d, 14)
        self.raiz = self.fat + self.copias * numero(d, 22)
        self.entradas = numero(d, 17)
        self.inicio = self.raiz + self.entradas * 32 // 512  # El sector del cluster 2.
        self.ultimo = 1 + (self.sectores - self.inicio) // self.por_cluster
        if not 1 < self.ultimo < 4086 or len(d) < self.sectores * 512:
            raise ValueError("no es un FAT12 / not a FAT12")

    def siguiente(self, cluster):
        """Lo que dice la tabla de un cluster: 0 si está libre, 0xFF8 o más si es el último, y si no, el que sigue."""
        par = numero(self.datos, self.fat * 512 + cluster * 3 // 2)
        return par >> 4 if cluster % 2 else par & 0xFFF

    def sector(self, cluster):
        return self.inicio + (cluster - 2) * self.por_cluster

    def archivo(self, n):
        """Lo que dicen los 32 bytes de una entrada."""
        lugar = n - PRIMERO
        e = self.datos[self.raiz * 512 + lugar * 32:][:32] if 0 <= lugar < self.entradas else b""
        if not e or not e[0] or e[11] & 0x18:  # Vacía, carpeta, etiqueta o nombre largo.
            raise ValueError(f"no hay un archivo en la entrada {n} / there is no file in entry {n}")
        base, extension = (parte.decode("latin-1").rstrip() for parte in (e[:8], e[8:11]))
        borrado = e[0] == 0xE5
        return {"borrado": borrado, "nombre": ("_" + base[1:] if borrado else base) + ("." + extension if extension else ""), "atributos": e[11],
                "creado": (numero(e, 16), numero(e, 14)), "leido": (numero(e, 18), 0), "escrito": (numero(e, 24), numero(e, 22)),
                "primero": numero(e, 26), "tamano": numero(e, 28, 4)}

    def numeros(self):
        for n in range(PRIMERO, PRIMERO + self.entradas):
            try:
                self.archivo(n)
                yield n
            except ValueError:
                pass

    def clusters(self, n):
        """Los clusters que devuelve icat. De un archivo a la vista, los que dice la tabla. De uno borrado, la tabla ya no dice nada:
        se toman desde el primero y se saltean los ocupados. Si el primero ya está ocupado, devuelve ese solo. Es la regla de Sleuth Kit 4.12.1."""
        a = self.archivo(n)
        hacen_falta, este, lista = -(-a["tamano"] // (512 * self.por_cluster)), a["primero"], []
        if not a["borrado"]:
            while 2 <= este <= self.ultimo and len(lista) < hacen_falta and este not in lista:
                lista.append(este)
                este = self.siguiente(este)
            return lista
        if hacen_falta and self.siguiente(este):
            return [este]
        while len(lista) < hacen_falta and este <= self.ultimo:
            if not self.siguiente(este):
                lista.append(este)
            este += 1
        if len(lista) < hacen_falta:
            raise ValueError("no alcanzan los clusters libres / there aren't enough free clusters")
        return lista

    def los_sectores(self, n):
        return [self.sector(c) + i for c in self.clusters(n) for i in range(self.por_cluster)]

    def contenido(self, n):
        return b"".join(self.datos[s * 512:(s + 1) * 512] for s in self.los_sectores(n))[:self.archivo(n)["tamano"]]


def fls(imagen):
    for n in imagen.numeros():
        a = imagen.archivo(n)
        yield f"r/r {'* ' if a['borrado'] else ''}{n}:\t{a['nombre']}"
    # Sleuth Kit agrega cuatro nombres que no están en el disco: el sector de arranque, las dos copias de la tabla y los archivos sin nombre.
    extra = PRIMERO + (imagen.sectores - imagen.raiz) * 16
    for i, nombre in enumerate(["$MBR", "$FAT1", "$FAT2"][:1 + imagen.copias]):
        yield f"v/v {extra + i}:\t{nombre}"
    yield f"V/V {extra + 1 + imagen.copias}:\t$OrphanFiles"


def istat(imagen, n):
    a = imagen.archivo(n)
    cuando = lambda f: f"{1980 + (f[0] >> 9)}-{f[0] >> 5 & 15:02}-{f[0] & 31:02} {f[1] >> 11:02}:{f[1] >> 5 & 63:02}:{(f[1] & 31) * 2:02} (UTC)" if f[0] else "0000-00-00 00:00:00 (UTC)"
    yield f"Directory Entry: {n}"
    yield "Not Allocated" if a["borrado"] else "Allocated"
    yield "File Attributes: " + ", ".join(["File"] + [texto for bit, texto in ATRIBUTOS if a["atributos"] & bit])
    yield f"Size: {a['tamano']}"
    yield f"Name: {a['nombre']}"
    yield from ("", "Directory Entry Times:", f"Written:\t{cuando(a['escrito'])}", f"Accessed:\t{cuando(a['leido'])}", f"Created:\t{cuando(a['creado'])}", "", "Sectors:")
    sectores = imagen.los_sectores(n)
    for i in range(0, len(sectores), 8):
        yield "".join(f"{s} " for s in sectores[i:i + 8])


def xxd(datos, desde, cuantos):
    for lugar in range(desde, min(desde + cuantos, len(datos)), 16):
        pedazo = datos[lugar:min(lugar + 16, desde + cuantos)]
        pares = " ".join(pedazo[i:i + 2].hex() for i in range(0, len(pedazo), 2))
        yield f"{lugar:08x}: {pares:<39}  {''.join(chr(b) if 32 <= b < 127 else '.' for b in pedazo)}"


if __name__ == "__main__":
    orden, *resto = sys.argv[1:] or [""]
    largos = {"fls": 1, "istat": 2, "icat": 2, "xxd": 3}
    if len(resto) != largos.get(orden) or not all(r.isdigit() for r in resto[1:]):
        sys.exit(__doc__)
    try:
        numeros = [int(r) for r in resto[1:]]
        if orden == "xxd":
            salida = "".join(r + "\n" for r in xxd(Path(resto[0]).read_bytes(), *numeros)).encode()
        elif orden == "icat":
            salida = Imagen(resto[0]).contenido(*numeros)
        else:
            salida = "".join(r + "\n" for r in {"fls": fls, "istat": istat}[orden](Imagen(resto[0]), *numeros)).encode()
    except (OSError, ValueError) as error:
        sys.exit(f"No pude leer / I couldn't read: {error}")
    try:
        sys.stdout.buffer.write(salida)
        sys.stdout.flush()
    except BrokenPipeError:
        sys.stderr.close()  # Por ejemplo, con «| head».
