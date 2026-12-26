"""La base de datos de la aplicación. No hace falta cambiar este archivo.
The application's database. There's no need to change this file.

    python base.py crear      crea arreglos.db; si ya está, no borra nada
                              creates arreglos.db; if it's there, it deletes nothing
    python base.py contar     cuántas filas hay / how many rows there are
    python base.py ver        muestra las filas / shows the rows
"""
import sqlite3
import sys
from pathlib import Path

from flask import current_app, g

ARCHIVO = "arreglos.db"
QUIEN = 1  # Todavía no hay cuentas: carga siempre la misma persona, inventada. / No accounts yet.

ESQUEMA = """
CREATE TABLE IF NOT EXISTS personas (
    id          INTEGER PRIMARY KEY,
    usuario     TEXT NOT NULL UNIQUE,
    nombre      TEXT NOT NULL,
    contacto    TEXT,
    rol         TEXT NOT NULL,
    hash_clave  TEXT
);
CREATE TABLE IF NOT EXISTS arreglos (
    id          INTEGER PRIMARY KEY,
    titulo      TEXT NOT NULL CHECK (length(titulo) <= 80),
    detalle     TEXT NOT NULL,
    sector      TEXT NOT NULL,
    estado      TEXT NOT NULL DEFAULT 'nuevo' CHECK (estado IN ('nuevo', 'en_curso', 'cerrado')),
    creado_por  INTEGER NOT NULL REFERENCES personas (id),
    creado_en   TEXT NOT NULL DEFAULT (strftime('%Y-%m-%d %H:%M', 'now'))
);
INSERT OR IGNORE INTO personas (id, usuario, nombre, contacto, rol) VALUES
    (1, 'vecina1', 'Vecina de prueba', 'Timbre 4', 'vive'),
    (2, 'mantenimiento1', 'Mantenimiento de prueba', 'Timbre 0', 'mantenimiento');
INSERT OR IGNORE INTO arreglos (id, titulo, detalle, sector, estado, creado_por) VALUES
    (1, 'Luz quemada en el pasillo', 'La segunda desde el ascensor, en el primer piso.', 'Pasillo', 'cerrado', 1),
    (2, 'Canilla del patio que gotea', 'Gotea también cerrada. Es la del lado de la escalera.', 'Patio', 'en_curso', 1),
    (3, 'Baldosa floja en la entrada', 'Se mueve al pisarla, junto al portón.', 'Entrada', 'nuevo', 1);
"""


def abrir(archivo):
    conexion = sqlite3.connect(archivo)
    conexion.row_factory = sqlite3.Row
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion


def conexion():
    """Una conexión por pedido HTTP. / One connection per HTTP request."""
    if "conexion" not in g:
        g.conexion = abrir(current_app.config["DATABASE"])
    return g.conexion


def cerrar(error=None):
    abierta = g.pop("conexion", None)
    if abierta is not None:
        abierta.close()


def listar():
    return conexion().execute("SELECT * FROM arreglos ORDER BY id DESC").fetchall()


def buscar(numero):
    return conexion().execute("SELECT * FROM arreglos WHERE id = ?", (numero,)).fetchone()


def guardar(datos):
    """Agrega un arreglo y devuelve su número. No revisa nada: de eso se ocupa quien la llama.
    Adds a repair and returns its number. It checks nothing: that's up to whoever calls it."""
    with conexion() as c:  # confirma al terminar; si algo falla, vuelve atrás / commits, or rolls back
        cursor = c.execute(
            "INSERT INTO arreglos (titulo, detalle, sector, creado_por) VALUES (?, ?, ?, ?)",
            (datos["titulo"], datos["detalle"], datos["sector"], QUIEN),
        )
    return cursor.lastrowid


def crear(archivo=ARCHIVO):
    c = abrir(archivo)
    c.executescript(ESQUEMA)
    c.close()


def main(argumentos):
    if len(argumentos) != 1 or argumentos[0] not in ("crear", "contar", "ver"):
        print(__doc__)
        return 2
    if argumentos[0] == "crear":
        crear()
    elif not Path(ARCHIVO).is_file():
        print("Falta arreglos.db. / arreglos.db isn't here. -> python base.py crear")
        return 1
    c = abrir(ARCHIVO)
    if argumentos[0] == "ver":
        for fila in c.execute("SELECT * FROM arreglos ORDER BY id"):
            print(fila["id"], repr(fila["titulo"]), fila["sector"] or "''", fila["estado"], fila["creado_por"],
                  sep=" | ")
    print("arreglos:", c.execute("SELECT count(*) FROM arreglos").fetchone()[0])
    c.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
