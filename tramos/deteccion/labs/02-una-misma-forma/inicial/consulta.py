"""Corre una consulta en eventos.db sin poder cambiarla.

Uso: python3 consulta.py "SELECT ..."
"""
import sqlite3
import sys
from pathlib import Path

con = sqlite3.connect(Path("eventos.db").resolve().as_uri() + "?mode=ro", uri=True)
cursor = con.execute(sys.argv[1])
print(" | ".join(columna[0] for columna in cursor.description))
for fila in cursor:
    print(" | ".join("NULL" if valor is None else str(valor) for valor in fila))
con.close()
