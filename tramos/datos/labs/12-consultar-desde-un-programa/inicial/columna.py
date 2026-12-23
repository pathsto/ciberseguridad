# columna.py
from prestamos import abrir

con = abrir("agrupacion.db")
print("fija:    ", con.execute("SELECT apellido FROM socios ORDER BY apellido").fetchall())
print("con ?:   ", con.execute("SELECT apellido FROM socios ORDER BY ?", ("apellido",)).fetchall())
print("SELECT ?:", con.execute("SELECT ? FROM socios", ("apellido",)).fetchall())
con.close()
