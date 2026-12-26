"""Migración 1: agrega la prioridad a los arreglos.

    python3 migrar.py arreglos.db
"""
import sqlite3
import sys
from pathlib import Path

NUEVA = 1


def leer_version(con):
    return con.execute("PRAGMA user_version").fetchone()[0]


def copiar(con, ruta):
    """Copia la base en un archivo nuevo, al lado de ella, y devuelve su nombre."""
    destino = Path(ruta).with_name("antes-de-1.db")
    con.execute("VACUUM INTO ?", (str(destino),))
    return destino.name


def migrar(ruta):
    # Con isolation_level=None, Python no abre ninguna transacción por su cuenta.
    con = sqlite3.connect(ruta, isolation_level=None)
    try:
        # 1. Si la base ya está en la versión nueva: avisar y terminar.
        # 2. Copiar, y mostrar el nombre de la copia.
        # 3. En una transacción: la columna y el número. Si algo falla, volver atrás
        #    y terminar con el error, no como si hubiera salido bien.
        raise NotImplementedError("falta escribir migrar")
    finally:
        con.close()


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit("Decime qué base, por ejemplo: python3 migrar.py arreglos.db")
    migrar(sys.argv[1])
