"""Arma la carpeta de prueba: la base, los archivos públicos y la carpeta privada. Todo es inventado."""
import pathlib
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
    titulo TEXT NOT NULL
);
CREATE TABLE archivos (
    numero INTEGER PRIMARY KEY,
    reparacion INTEGER NOT NULL REFERENCES reparaciones (numero),
    cuenta_id INTEGER NOT NULL REFERENCES cuentas (numero),
    nombre TEXT NOT NULL,
    tipo TEXT NOT NULL,
    tamano INTEGER NOT NULL,
    guardado TEXT NOT NULL
);
"""

ALMA, BRUNO = 1, 2
CUENTAS = [(ALMA, "Alma"), (BRUNO, "Bruno")]
# número, cuenta, título
REPARACIONES = [
    (1, ALMA, "Radio que no enciende"),
    (2, BRUNO, "Tostadora que no corta"),
    (3, ALMA, "Ventilador ruidoso"),
]


def imagen(rojo, verde, azul, lado=64, nivel=9):
    """Un PNG de un solo color, para no usar fotos de nadie. Con nivel 0 no se comprime y ocupa mucho."""
    def parte(tipo, datos):
        return struct.pack(">I", len(datos)) + tipo + datos + struct.pack(">I", zlib.crc32(tipo + datos))

    renglon = b"\x00" + bytes([rojo, verde, azul]) * lado
    return (b"\x89PNG\r\n\x1a\n" + parte(b"IHDR", struct.pack(">IIBBBBB", lado, lado, 8, 2, 0, 0, 0))
            + parte(b"IDAT", zlib.compress(renglon * lado, nivel)) + parte(b"IEND", b""))


LOGO = imagen(30, 30, 30)


def crear(carpeta, cuentas=CUENTAS, reparaciones=REPARACIONES):
    """Arma todo dentro de esa carpeta, que tiene que estar vacía."""
    carpeta = pathlib.Path(carpeta)
    (carpeta / "publica" / "fotos").mkdir(parents=True)
    (carpeta / "archivos").mkdir()
    (carpeta / "publica" / "logo.png").write_bytes(LOGO)
    base = sqlite3.connect(carpeta / "taller.db")
    base.executescript(TABLAS)
    base.executemany("INSERT INTO cuentas VALUES (?, ?)", cuentas)
    base.executemany("INSERT INTO reparaciones VALUES (?, ?, ?)", reparaciones)
    base.commit()
    base.close()


def en_disco(carpeta):
    """Qué archivos hay en la carpeta, sin contar la base: {ruta: contenido}."""
    carpeta = pathlib.Path(carpeta)
    return {ruta.relative_to(carpeta).as_posix(): ruta.read_bytes()
            for ruta in sorted(carpeta.rglob("*")) if ruta.is_file() and not ruta.name.startswith("taller.db")}
