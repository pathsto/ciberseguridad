"""Corre SQL sobre una copia en memoria: nada de lo que pidas acá cambia el archivo.
Runs SQL on an in-memory copy: nothing you ask for here changes the file.

    python3 consultar.py arreglos.db "SELECT count(*) FROM arreglos"
    python3 consultar.py arreglos.db --copia OTRA.db "SELECT count(*) FROM copia.arreglos"

Se pueden dar varias instrucciones, cada una entre comillas dobles.
You can give several statements, each one in double quotes.
"""
import sqlite3
import sys
from pathlib import Path


def direccion(ruta, modo):
    return f"{Path(ruta).resolve().as_uri()}?mode={modo}"


def abrir(ruta, copia=None):
    con = sqlite3.connect(":memory:", isolation_level=None, uri=True)
    # "rw" no crea el archivo si falta, y deja que SQLite termine de deshacer un corte.
    # "rw" doesn't create a missing file, and lets SQLite finish undoing a cut.
    archivo = sqlite3.connect(direccion(ruta, "rw"), uri=True)
    archivo.backup(con)
    archivo.close()
    if copia:
        con.execute("ATTACH ? AS copia", (direccion(copia, "ro"),))
    return con


def main(argumentos):
    if not argumentos:
        sys.exit(__doc__)
    ruta, *resto = argumentos
    copia = None
    if resto[:1] == ["--copia"]:
        copia, resto = resto[1], resto[2:]
    try:
        con = abrir(ruta, copia)
        for orden in resto:
            print("sql>", orden)
            cursor = con.execute(orden)
            if orden.lstrip().upper().startswith(("SELECT", "PRAGMA", "WITH")) and cursor.description:
                print(" | ".join(columna[0] for columna in cursor.description))
                for fila in cursor:
                    print(" | ".join("NULL" if valor is None else str(valor) for valor in fila))
    except sqlite3.Error as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main(sys.argv[1:])
