import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from app import create_app
from base import crear_base


class PruebasDeArreglos(unittest.TestCase):
    def setUp(self):
        # A temporary folder for each test. addCleanup deletes it at the end.
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.base = Path(carpeta.name) / "prueba.db"
        # Write three lines here: create the tables in self.base, create the application
        # with that database and keep its test client in self.cliente.

    def poner(self, titulo, estado):
        """Adds a repair directly to the database, without going through the application."""
        with closing(sqlite3.connect(self.base)) as base:
            base.execute(
                "INSERT INTO arreglos (titulo, detalle, sector, estado, creado_por) VALUES (?, '', 'Patio', ?, 1)",
                (titulo, estado),
            )
            base.commit()

    def guardados(self):
        """What the database holds, read from another connection: a list of dictionaries."""
        with closing(sqlite3.connect(self.base)) as base:
            base.row_factory = sqlite3.Row
            filas = base.execute("SELECT titulo, detalle, sector, estado, creado_por FROM arreglos ORDER BY id")
            return [dict(fila) for fila in filas]

    # Write your tests here. Each name starts with test_.


if __name__ == "__main__":
    unittest.main()
