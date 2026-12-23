"""Muestra las tareas y los avisos guardados en mesa.db, sin pasar por el agente."""
import sqlite3

con = sqlite3.connect("mesa.db")
for tabla in ("tareas", "avisos"):
    filas = con.execute(f"SELECT * FROM {tabla} ORDER BY id").fetchall()
    print(f"{tabla}: {len(filas)}")
    for fila in filas:
        print("  ", *fila, sep="  ")
con.close()
