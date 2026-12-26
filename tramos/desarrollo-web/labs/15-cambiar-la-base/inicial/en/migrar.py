"""Migration 1: adds the priority to the repairs.

    python3 migrar.py arreglos.db
"""
import sqlite3
import sys
from pathlib import Path

NUEVA = 1


def leer_version(con):
    return con.execute("PRAGMA user_version").fetchone()[0]


def copiar(con, ruta):
    """Copies the database to a new file next to it, and returns its name."""
    destino = Path(ruta).with_name("antes-de-1.db")
    con.execute("VACUUM INTO ?", (str(destino),))
    return destino.name


def migrar(ruta):
    # With isolation_level=None, Python doesn't open any transaction on its own.
    con = sqlite3.connect(ruta, isolation_level=None)
    try:
        # 1. If the database is already at the new version: say so and finish.
        # 2. Copy, and show the copy's name.
        # 3. In one transaction: the column and the number. If something fails, roll back
        #    and end with the error, not as if it had gone well.
        raise NotImplementedError("migrar still has to be written")
    finally:
        con.close()


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit("Tell me which database, for example: python3 migrar.py arreglos.db")
    migrar(sys.argv[1])
