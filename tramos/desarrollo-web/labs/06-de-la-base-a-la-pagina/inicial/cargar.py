"""Guarda en la base las personas y los arreglos de datos.py. No es parte de la aplicación.
Stores the people and repairs from datos.py in the database. It isn't part of the application.

    python cargar.py
"""
import sqlite3
import sys
from pathlib import Path

from datos import ARREGLOS, PERSONAS

BASE = Path(__file__).resolve().parent / "arreglos.db"


def cargar(ruta):
    # mode=rw: si el archivo no existe, falla en vez de crear uno vacío.
    con = sqlite3.connect(Path(ruta).as_uri() + "?mode=rw", uri=True)
    try:
        con.execute("PRAGMA foreign_keys = ON")
        with con:  # todo o nada / all or nothing
            con.executemany("INSERT INTO personas (id, usuario, nombre, contacto, rol)"
                            " VALUES (:id, :usuario, :nombre, :contacto, :rol)", PERSONAS)
            con.executemany("INSERT INTO arreglos (id, titulo, detalle, sector, estado, creado_por, creado_en)"
                            " VALUES (:id, :titulo, :detalle, :sector, :estado, :creado_por, :creado_en)", ARREGLOS)
    finally:
        con.close()


if __name__ == "__main__":
    try:
        cargar(BASE)
    except sqlite3.IntegrityError:
        sys.exit("Ya estaban: no se cargó nada. / They were already there: nothing was loaded.")
    except sqlite3.OperationalError as error:
        sys.exit(f"{error}. ¿Corriste crear-base? / Did you run crear-base?")
    print(f"personas: {len(PERSONAS)}, arreglos: {len(ARREGLOS)}")
