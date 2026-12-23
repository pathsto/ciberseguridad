"""Muestra lo que quedó guardado en mesa.db, sin pasar por el agente."""
import mesa

for tabla in ("equipos", "tareas", "avisos"):
    filas = mesa.leer(f"SELECT * FROM {tabla} ORDER BY id")
    print(f"{tabla}: {len(filas)}")
    for fila in filas:
        print("  ", *fila, sep="  ")
