"""Crea la base que dice la configuración, con las cuentas y los arreglos de datos.py.
Creates the database the configuration names, with the accounts and repairs from datos.py.

    python crear_base.py

Si ya tiene cuentas, no cambia nada. / If it already has accounts, it changes nothing."""
import os
import sqlite3
import sys
from pathlib import Path

from werkzeug.security import generate_password_hash

from configuracion import leer
from datos import ARREGLOS, CLAVE, PERSONAS


def crear(ruta):
    """Devuelve True si cargó los datos y False si ya estaban.
    Returns True if it loaded the data and False if they were already there."""
    con = sqlite3.connect(ruta)
    try:
        con.executescript(Path(__file__).resolve().with_name("esquema.sql").read_text(encoding="utf-8"))
        if con.execute("SELECT count(*) FROM personas").fetchone()[0]:
            return False
        con.execute("PRAGMA foreign_keys = ON")
        with con:
            con.executemany("INSERT INTO personas (id, usuario, nombre, contacto, rol, hash_clave)"
                            " VALUES (?, ?, ?, ?, ?, ?)",
                            [(*persona, generate_password_hash(CLAVE)) for persona in PERSONAS])
            con.executemany("INSERT INTO arreglos (id, titulo, detalle, sector, estado, creado_por, creado_en)"
                            " VALUES (?, ?, ?, ?, ?, ?, ?)", ARREGLOS)
        return True
    finally:
        con.close()


if __name__ == "__main__":
    ruta = leer(os.environ)["DATABASE"]
    try:
        cargo = crear(ruta)
    except sqlite3.Error as error:
        sys.exit(f"No se pudo crear la base / The database couldn't be created: {error}")
    print(f"Listo / Done: {len(PERSONAS)} personas, {len(ARREGLOS)} arreglos." if cargo
          else "Ya estaba: no se cambió nada. / It was already there: nothing changed.")
