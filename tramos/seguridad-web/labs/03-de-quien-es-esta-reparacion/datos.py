"""Arma la base de prueba. Todo es inventado. No hace falta cambiar este archivo."""
import sqlite3
import struct
import zlib

TABLAS = """
CREATE TABLE cuentas (
    numero INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL
);
CREATE TABLE reparaciones (
    numero INTEGER PRIMARY KEY,
    cuenta_id INTEGER NOT NULL REFERENCES cuentas (numero),
    titulo TEXT NOT NULL,
    detalle TEXT NOT NULL,
    estado TEXT NOT NULL,
    foto TEXT UNIQUE,
    foto_datos BLOB
);
"""

ALMA, BRUNO = 1, 2


def imagen(rojo, verde, azul):
    """Un PNG de un solo color, de 8 por 8, para no usar fotos de nadie."""
    def parte(tipo, datos):
        return struct.pack(">I", len(datos)) + tipo + datos + struct.pack(">I", zlib.crc32(tipo + datos))

    renglon = b"\x00" + bytes([rojo, verde, azul]) * 8
    return (b"\x89PNG\r\n\x1a\n" + parte(b"IHDR", struct.pack(">IIBBBBB", 8, 8, 8, 2, 0, 0, 0))
            + parte(b"IDAT", zlib.compress(renglon * 8)) + parte(b"IEND", b""))


CUENTAS = [(ALMA, "Alma"), (BRUNO, "Bruno")]

# número, cuenta, título, detalle, estado, nombre de la foto, foto
REPARACIONES = [
    (1, ALMA, "Radio que no enciende", "Se apagó durante una tormenta", "recibida", "radio.png", imagen(200, 60, 40)),
    (2, BRUNO, "Velador que titila", "Falla al mover el cable", "recibida", "velador.png", imagen(230, 200, 60)),
    (3, ALMA, "Ventilador ruidoso", "Hace ruido en la velocidad dos", "terminada", "ventilador.png", imagen(40, 90, 200)),
    (4, BRUNO, "Tostadora que no corta", "La retira mi hermana el martes a las seis", "terminada",
     "tostadora.png", imagen(60, 160, 80)),
    (5, ALMA, "Reloj que atrasa", "Pierde diez minutos por día", "terminada", "reloj.png", imagen(120, 60, 160)),
]


def crear(ruta, cuentas=CUENTAS, reparaciones=REPARACIONES):
    """Crea una base nueva en ese archivo."""
    base = sqlite3.connect(ruta)
    base.executescript(TABLAS)
    base.executemany("INSERT INTO cuentas VALUES (?, ?)", cuentas)
    base.executemany("INSERT INTO reparaciones VALUES (?, ?, ?, ?, ?, ?, ?)", reparaciones)
    base.commit()
    base.close()
