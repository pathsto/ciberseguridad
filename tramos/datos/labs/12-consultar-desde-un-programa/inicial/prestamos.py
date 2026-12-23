# prestamos.py
import sqlite3


def abrir(ruta):
    con = sqlite3.connect(ruta)
    con.execute("PRAGMA foreign_keys = ON")
    return con


def buscar_socio(con, apellido):
    consulta = "SELECT id, nombre, apellido FROM socios WHERE apellido = ____ ORDER BY id"
    return con.execute(consulta, ____).fetchall()
