# pegado.py: así NO se arma una consulta. Sirve para ver qué se rompe.
import sqlite3
import sys

apellido = sys.argv[1]
consulta = "SELECT id, nombre, apellido FROM socios WHERE apellido = '" + apellido + "' ORDER BY id"
print("consulta:", consulta)
con = sqlite3.connect("agrupacion.db")
print("filas:", con.execute(consulta).fetchall())
con.close()
