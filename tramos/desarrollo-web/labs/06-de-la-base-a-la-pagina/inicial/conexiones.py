"""Mira cómo usa las conexiones tu aplicación. No guarda nada.
Looks at how your application uses its connections. It stores nothing.

    python conexiones.py
"""
import sqlite3

from app import create_app
from base import conexion

app = create_app()
suelta = sqlite3.connect(app.config["DATABASE"])
print("foreign_keys, conexión suelta / plain connection:", suelta.execute("PRAGMA foreign_keys").fetchone()[0])
suelta.close()

with app.app_context():  # lo que Flask arma para cada pedido / what Flask sets up for each request
    una = conexion()
    print("foreign_keys, tu aplicación / your application:", una.execute("PRAGMA foreign_keys").fetchone()[0])
    print("mismo pedido, misma conexión / same request, same connection:", conexion() is una)
    try:
        una.execute("INSERT INTO arreglos (titulo, detalle, sector, creado_por, creado_en)"
                    " VALUES ('x', 'x', 'x', 999, '2027-01-01 00:00')")
        print("arreglo de la persona 999 / repair by person 999: entró / it went in")
    except sqlite3.Error as error:
        print("arreglo de la persona 999 / repair by person 999:", error)
    una.rollback()

try:
    una.execute("SELECT 1")
    print("al terminar / at the end: abierta / open")
except sqlite3.ProgrammingError:
    print("al terminar / at the end: cerrada / closed")

with app.app_context():
    print("otro pedido, misma conexión / another request, same connection:", conexion() is una)
