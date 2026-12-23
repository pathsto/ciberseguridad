"""Crea arreglos.db con las cuentas y los arreglos inventados de datos.py.
Creates arreglos.db with the made-up accounts and repairs from datos.py.

    python crear_base.py
    python crear_base.py --de-nuevo      (borra la que haya / deletes the existing one)
"""
import sqlite3
import sys
from pathlib import Path

from datos import ARREGLOS, CLAVE, PERSONAS

AQUI = Path(__file__).resolve().parent


def crear(ruta, hash_clave=None):
    con = sqlite3.connect(ruta)
    try:
        con.executescript((AQUI / "esquema.sql").read_text(encoding="utf-8"))
        con.execute("PRAGMA foreign_keys = ON")
        with con:
            con.executemany("INSERT INTO personas (id, usuario, nombre, contacto, rol, hash_clave)"
                            " VALUES (:id, :usuario, :nombre, :contacto, :rol, :hash_clave)",
                            [{**persona, "hash_clave": hash_clave} for persona in PERSONAS])
            con.executemany("INSERT INTO arreglos (id, titulo, detalle, sector, estado, creado_por, creado_en)"
                            " VALUES (:id, :titulo, :detalle, :sector, :estado, :creado_por, :creado_en)", ARREGLOS)
    finally:
        con.close()


if __name__ == "__main__":
    from werkzeug.security import generate_password_hash

    base = AQUI / "arreglos.db"
    if sys.argv[1:] == ["--de-nuevo"]:
        base.unlink(missing_ok=True)
    elif sys.argv[1:]:
        sys.exit(__doc__)
    if base.exists():
        sys.exit("Ya hay una base. Para empezar otra vez / There's already a database. To start over:\n"
                 "    python crear_base.py --de-nuevo")
    crear(base, generate_password_hash(CLAVE))
    print(f"personas: {len(PERSONAS)}, arreglos: {len(ARREGLOS)}")
