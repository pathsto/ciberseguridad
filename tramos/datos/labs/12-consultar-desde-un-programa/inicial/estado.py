# estado.py: muestra lo que quedó guardado. Abre su propia conexión y no cambia nada.
import sqlite3

con = sqlite3.connect("agrupacion.db")
print("equipos:")
for fila in con.execute("SELECT id, nombre, disponibles FROM equipos ORDER BY id"):
    print("  ", fila)
print("préstamos:")
for fila in con.execute("SELECT id, socio_id, equipo_id, nota FROM prestamos ORDER BY id"):
    print("  ", fila)
con.close()
