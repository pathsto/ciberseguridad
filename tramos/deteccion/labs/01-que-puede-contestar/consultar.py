"""Corre una consulta SQL sobre una base y muestra el resultado. La base se abre solo para leer.

Uso: python3 consultar.py BASE ARCHIVO.sql
     python3 consultar.py BASE "SELECT ..."
"""
import sqlite3
import sys
from pathlib import Path


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__.strip())
    base, consulta = Path(sys.argv[1]), sys.argv[2]
    if not base.is_file():
        sys.exit(f"No encuentro {base}. Fijate en qué carpeta estás; la base la crea: bash preparar.sh")
    if consulta.endswith(".sql"):
        try:
            consulta = Path(consulta).read_text(encoding="utf-8")
        except OSError:
            sys.exit(f"No puedo abrir {consulta}.")
    con = sqlite3.connect(base.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        cursor = con.execute(consulta)
        filas = cursor.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as error:
        sys.exit(f"SQLite no pudo con la consulta: {error}")
    if cursor.description is None:
        sys.exit("La consulta está vacía.")
    tabla = [[c[0] for c in cursor.description]]
    tabla += [["NULL" if v is None else str(v) for v in fila] for fila in filas]
    anchos = [max(map(len, columna)) for columna in zip(*tabla)]
    for fila in tabla:
        print("  ".join(v.ljust(a) for v, a in zip(fila, anchos)).rstrip())
    print(f"({len(filas)} {'fila' if len(filas) == 1 else 'filas'})")


main()
