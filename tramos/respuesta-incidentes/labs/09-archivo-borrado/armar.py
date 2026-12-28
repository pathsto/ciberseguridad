#!/usr/bin/env python3
"""Arma la imagen del disquete: FAT12, 1.474.560 bytes. Tiene las respuestas: abrilo recién al terminar la parte 6.

    python3 armar.py SALIDA.img

Siempre da los mismos bytes. El programa elige los clusters de cada archivo para que la clase muestre tres casos.
En un disquete usado, los elige el sistema que escribe.
"""
import sys
from pathlib import Path

SECTOR, SECTORES = 512, 2880
FAT, DIRECTORIO, DATOS = 1, 19, 33  # El primer sector de cada zona. Un cluster es un sector, y el primero es el 2.
FIN = 0xFFF

NOMBRES = "Nora Elvio Mabel Tito Rita Hugo Delia Omar Irma Beto Celia Raul Alma Nestor Olga Dario".split()
RITMOS = "chacarera zamba milonga vals gato chamame cueca".split()
COSAS = "del molino,de la vereda,del domingo,sin apuro,de la lluvia,del almacen,de los patios,del tren".split(",")
PROGRAMAS = "Informativo,Musica de la tarde,Voces del barrio,Cocina al aire,Discos viejos,Deportes,Cuentos".split(",")


def renglones(cabeza, filas, largo):
    """Texto con renglones del mismo largo, sin acentos: un disquete viejo no dice con qué codificación se escribió."""
    return "".join(f"{r[:largo - 1]:<{largo - 1}}\n" for r in [cabeza, *filas]).encode("ascii")


def contenidos():
    """{nombre: contenido} antes de borrar nada. Todo es inventado."""
    dias = "lunes martes miercoles jueves viernes sabado domingo".split()
    return {
        "GUIA.TXT": renglones("Guia de la sala de grabacion", [f"{n:02}  Paso {n}: revisar el canal {n} antes de grabar" for n in range(1, 26)], 50),
        "SOCIOS.TXT": renglones("Socios y cuotas, julio de 2027", [f"{n:03}  {NOMBRES[n * 5 % 16]} {chr(65 + n * 7 % 26)}.  cuota {'al dia' if n % 4 else 'pendiente'}" for n in range(1, 81)], 36),
        "LISTA.TXT": renglones("Sabado 21 de agosto de 2027", [f"Pista {n:02}  {RITMOS[n % 7].capitalize()} {COSAS[n * 3 % 8]}  {2 + n % 3}:{n * 7 % 60:02}" for n in range(1, 41)], 46),
        "CONVENIO.TXT": renglones("Convenio con la biblioteca del barrio (borrador)", [f"{n:02}  La radio presta la sala {n} veces por mes a la biblioteca" for n in range(1, 21)], 64),
        "GRILLA.TXT": renglones("Grilla de septiembre de 2027", [f"{dias[n // 8]:<10} {8 + n % 8 * 2:02}:00  {PROGRAMAS[n * 3 % 7]}" for n in range(56)], 42),
    }


# Nombre, clusters, creación y última escritura (la hora es la del equipo, sin huso), último acceso y si está borrado. En orden de aparición.
ENTRADAS = [
    ("GUIA.TXT", [2, 3, 4], (2027, 7, 5, 10, 0), (2027, 7, 5, 10, 20), (2027, 9, 6), False),
    ("SOCIOS.TXT", [5, 6, 7, 8, 9, 10], (2027, 7, 12, 9, 30), (2027, 7, 26, 18, 4), (2027, 8, 30), True),
    ("LISTA.TXT", [11, 12, 13, 14], (2027, 8, 19, 17, 10), (2027, 8, 20, 11, 42), (2027, 8, 21), True),
    ("CONVENIO.TXT", [15, 16, 17], (2027, 8, 23, 16, 0), (2027, 8, 23, 16, 36), (2027, 8, 23), True),
    ("GRILLA.TXT", [9, 10, 15, 16, 17], (2027, 9, 6, 9, 0), (2027, 9, 6, 9, 30), (2027, 9, 6), False),
]


def fecha(anio, mes, dia, hora=0, minuto=0):
    """(hora, fecha) como las guarda FAT: dos números de 16 bits."""
    return hora << 11 | minuto << 5, (anio - 1980) << 9 | mes << 5 | dia


def entrada(nombre, primero, tamano, creado, escrito, leido, borrado):
    """Los 32 bytes de un archivo en el directorio."""
    base, extension = nombre.split(".")
    bytes_ = bytearray(f"{base:<8}{extension:<3}".encode("ascii") + bytes(21))
    bytes_[11] = 0x20  # Atributo «archivo».
    poner = lambda lugar, valor, largo=2: bytes_.__setitem__(slice(lugar, lugar + largo), valor.to_bytes(largo, "little"))
    for lugar, valor in zip((14, 16, 18, 22, 24, 26), (*fecha(*creado), fecha(*leido)[1], *fecha(*escrito), primero)):
        poner(lugar, valor)
    poner(28, tamano, 4)
    if borrado:
        bytes_[0] = 0xE5
    return bytes(bytes_)


def arranque():
    """El primer sector: las medidas de un disquete de 1,44 MB. No arranca ningún equipo."""
    numeros = [(SECTOR, 2), (1, 1), (1, 2), (2, 1), (224, 2), (SECTORES, 2), (0xF0, 1), (9, 2), (18, 2), (2, 2), (0, 4), (0, 4)]
    s = b"\xeb\x3c\x90" + b"TOTORAL " + b"".join(n.to_bytes(largo, "little") for n, largo in numeros)
    s += b"\x00\x00\x29" + (0x20270909).to_bytes(4, "little") + b"NO NAME    " + b"FAT12   "
    return s + bytes(510 - len(s)) + b"\x55\xaa"


def armar(entradas=None, textos=None):
    entradas, textos = entradas or ENTRADAS, textos or contenidos()
    imagen = bytearray(SECTOR * SECTORES)
    tabla = [0xFF0, FIN] + [0] * (SECTORES - DATOS)
    imagen[:SECTOR] = arranque()
    for lugar, (nombre, clusters, creado, escrito, leido, borrado) in enumerate(entradas):
        contenido = textos[nombre]
        assert (len(contenido) + SECTOR - 1) // SECTOR == len(clusters), (nombre, len(contenido))
        # Los que se escriben después pisan a los anteriores: por eso importa el orden.
        for i, cluster in enumerate(clusters):
            donde = (DATOS + cluster - 2) * SECTOR
            imagen[donde:donde + SECTOR] = contenido[i * SECTOR:(i + 1) * SECTOR].ljust(SECTOR, b"\0")
        if not borrado:  # Al borrar, la tabla marca libres esos clusters y se pierde en qué orden iban.
            for este, siguiente in zip(clusters, clusters[1:] + [FIN]):
                tabla[este] = siguiente
        donde = DIRECTORIO * SECTOR + lugar * 32
        imagen[donde:donde + 32] = entrada(nombre, clusters[0], len(contenido), creado, escrito, leido, borrado)
    junta = b"".join((a | b << 12).to_bytes(3, "little") for a, b in zip(tabla[::2], tabla[1::2] + [0]))  # Dos números de 12 bits en 3 bytes.
    for copia in (FAT, FAT + 9):
        imagen[copia * SECTOR:copia * SECTOR + len(junta)] = junta
    return bytes(imagen)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    Path(sys.argv[1]).write_bytes(armar())
