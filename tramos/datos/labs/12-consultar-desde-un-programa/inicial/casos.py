# casos.py
import sqlite3

from prestamos import abrir, buscar_socio, registrar_prestamo

con = abrir("agrupacion.db")

# repr muestra el texto entre comillas: así se ve también el texto vacío.
for apellido in ["Luna", "D'Angelo", "", "Quiroga"]:
    print(repr(apellido), "->", buscar_socio(con, apellido))


def probar(titulo, socio_id, equipo_id, nota):
    try:
        numero = ____
        print(titulo, "-> préstamo", numero)
    except ____ as error:
        print(titulo, "-> rechazado:", error)


probar("A", 2, 2, "")
probar("B", 99, 1, "de noche")
probar("C", 1, 2, "de noche")
probar("D", 1, 1, "para el eclipse")
con.close()
