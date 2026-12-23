import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from app import create_app
from base import crear_base


class PruebasDeArreglos(unittest.TestCase):
    def setUp(self):
        # Una carpeta temporal para cada prueba. addCleanup la borra al terminar.
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.base = Path(carpeta.name) / "prueba.db"
        # Escribí acá tres líneas: crear las tablas en self.base, crear la aplicación
        # con esa base y guardar su cliente de prueba en self.cliente.

    def poner(self, titulo, estado):
        """Agrega un arreglo directamente en la base, sin pasar por la aplicación."""
        with closing(sqlite3.connect(self.base)) as base:
            base.execute(
                "INSERT INTO arreglos (titulo, detalle, sector, estado, creado_por) VALUES (?, '', 'Patio', ?, 1)",
                (titulo, estado),
            )
            base.commit()

    def guardados(self):
        """Lo que hay en la base, leído desde otra conexión: una lista de diccionarios."""
        with closing(sqlite3.connect(self.base)) as base:
            base.row_factory = sqlite3.Row
            filas = base.execute("SELECT titulo, detalle, sector, estado, creado_por FROM arreglos ORDER BY id")
            return [dict(fila) for fila in filas]

    # Escribí acá tus pruebas. Cada nombre empieza con test_.


if __name__ == "__main__":
    unittest.main()
