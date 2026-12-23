"""Muestra las tareas guardadas en mesa.db, sin pasar por el agente."""
import sqlite3

con = sqlite3.connect("mesa.db")
filas = con.execute("SELECT id, equipo, accion FROM tareas ORDER BY id").fetchall()
con.close()
print(f"tareas: {len(filas)}")
for fila in filas:
    print("  ", *fila, sep="  ")
