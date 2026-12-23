# a_medias.py: tiene un error a propósito.
import sqlite3

from prestamos import abrir

con = abrir("agrupacion.db")
with con:
    try:
        con.execute("INSERT INTO prestamos (socio_id, equipo_id, nota) VALUES (?, ?, ?)", (1, 3, "de noche"))
        con.execute("UPDATE equipos SET disponibles = disponibles - 1 WHERE id = ?", (3,))
    except sqlite3.IntegrityError as error:
        print("rechazado:", error)
con.close()
