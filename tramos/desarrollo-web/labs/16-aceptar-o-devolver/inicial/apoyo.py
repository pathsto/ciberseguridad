"""Lo que usan todas las pruebas. No hace falta cambiarlo. / What every test uses. No need to change it."""
import os
import sqlite3
import tempfile
import unittest
from contextlib import closing

import base
import sesiones
from app import create_app

PERSONAS = {"vera": (1, "vive"), "omar": (2, "vive"), "taller": (3, "mantenimiento")}


class Caso(unittest.TestCase):
    """Cada prueba tiene su propia base, en una carpeta temporal: no toca arreglos.db.
    Each test has its own database, in a temporary folder: it doesn't touch arreglos.db."""

    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.ruta = os.path.join(carpeta.name, "prueba.db")
        base.crear(self.ruta)
        for usuario, (numero, rol) in PERSONAS.items():
            self.sql("INSERT INTO personas (id, usuario, nombre, contacto, rol) VALUES (?, ?, ?, ?, ?)",
                     numero, usuario, usuario.title(), f"{usuario}@example.org", rol)
        self.app = create_app({"DATABASE": self.ruta, "TESTING": True})

    def sql(self, orden, *valores):
        """Corre una orden con otra conexión, confirma y devuelve el id de la última fila agregada.
        Runs a statement on another connection, commits and returns the id of the last row added."""
        with closing(sqlite3.connect(self.ruta)) as con:
            cursor = con.execute(orden, valores)
            con.commit()
            return cursor.lastrowid

    def poner(self, titulo, de="vera", estado="nuevo", creado_en="2026-12-02 18:25:00"):
        """Agrega un arreglo directamente en la base y devuelve su número.
        Adds a repair directly to the database and returns its number."""
        return self.sql("INSERT INTO arreglos (titulo, detalle, sector, estado, creado_por, creado_en)"
                        " VALUES (?, 'La del fondo.', 'Patio', ?, ?, ?)", titulo, estado, PERSONAS[de][0], creado_en)

    def guardados(self):
        """Todos los arreglos que hay en la base: una lista de diccionarios.
        Every repair in the database: a list of dictionaries."""
        with closing(sqlite3.connect(self.ruta)) as con:
            con.row_factory = sqlite3.Row
            return [dict(fila) for fila in con.execute("SELECT * FROM arreglos ORDER BY id")]

    def leer(self, numero):
        """La fila de ese arreglo. / That repair's row."""
        return next(fila for fila in self.guardados() if fila["id"] == numero)

    def como(self, usuario):
        """Un cliente de prueba con la sesión abierta. / A test client with an open session."""
        with self.app.app_context():
            token = sesiones.abrir(PERSONAS[usuario][0])
        return self.con_token(token)

    def con_token(self, token):
        """Un cliente de prueba que manda ese token en la cookie. / A test client that sends that token in the cookie."""
        cliente = self.app.test_client()
        cliente.set_cookie(sesiones.COOKIE, token)
        return cliente
