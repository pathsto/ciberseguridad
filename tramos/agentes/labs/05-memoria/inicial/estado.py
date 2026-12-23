"""Muestra lo que quedó en mesa.db, sin pasar por el agente."""
import sqlite3

con = sqlite3.connect("mesa.db")
for tabla in ("tareas", "avisos", "pasos", "notas"):
    filas = con.execute(f"SELECT * FROM {tabla} ORDER BY id").fetchall()
    print(f"{tabla}: {len(filas)}")
    for fila in filas:
        print("  " + " | ".join(str(valor) for valor in fila))
con.close()
