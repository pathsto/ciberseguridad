"""Muestra los arreglos que hay en la base. No cambia nada.
Shows the repairs in the database. It changes nothing.

    python filas.py
"""
import sqlite3
from contextlib import closing
from pathlib import Path

ruta = Path(__file__).with_name("arreglos.db")
if not ruta.exists():
    raise SystemExit("Falta arreglos.db: corré crear-base. / arreglos.db is missing: run crear-base.")
with closing(sqlite3.connect(ruta)) as base:
    base.row_factory = sqlite3.Row
    for fila in base.execute("SELECT * FROM arreglos ORDER BY id"):
        clave = fila["clave_operacion"] if "clave_operacion" in fila.keys() else "sin columna / no column"
        print(fila["id"], fila["titulo"], f"persona {fila['creado_por']}", f"clave: {clave}", sep=" | ")
