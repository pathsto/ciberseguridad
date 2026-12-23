"""Las tres cuentas sobre datos/ y eventos.db.

Uso: python3 cuentas.py [número]
     El número elige qué diez eventos salen. Sin número, son otros cada vez.
"""
import json
import random
import sqlite3
import sys
from pathlib import Path

import normalizar


def todo(con):
    return [con.execute(f"SELECT * FROM {tabla} ORDER BY id").fetchall() for tabla in ("eventos", "rechazados")]


con = sqlite3.connect("eventos.db")
print("1. Líneas = eventos + rechazados")
for nombre in json.loads(Path("datos/fuentes.json").read_text("utf-8")):
    with open(Path("datos") / nombre, encoding="utf-8") as archivo:
        lineas = sum(1 for _ in archivo)
    eventos, rechazados = (con.execute(
        f"SELECT count(*) FROM {tabla} WHERE substr(id, 1, ?) = ?", (len(nombre) + 1, nombre + ":")).fetchone()[0]
        for tabla in ("eventos", "rechazados"))
    print(f"   {nombre}: líneas {lineas}, eventos {eventos}, rechazados {rechazados}:",
          "da" if lineas == eventos + rechazados else "NO DA")

print("2. Correrlo otra vez no cambia nada")
antes = todo(con)
normalizar.main()
print("   igual que antes" if todo(con) == antes else "   CAMBIÓ")

print("3. Del evento a su línea")
ids = [fila[0] for fila in con.execute("SELECT id FROM eventos ORDER BY id")]
azar = random.Random(int(sys.argv[1])) if len(sys.argv) > 1 else random.Random()
for id_ in azar.sample(ids, min(10, len(ids))):
    nombre, numero = id_.rsplit(":", 1)
    lineas = (Path("datos") / nombre).read_text("utf-8").split("\n")
    original = con.execute("SELECT original FROM eventos WHERE id = ?", (id_,)).fetchone()[0]
    print(f"   {id_}:", "es la misma línea" if lineas[int(numero) - 1] == original else "NO COINCIDE")
con.close()
