import sqlite3
import unittest

from prestamos import ESQUEMA, devolver, prestados, prestar


class PruebasDePrestamos(unittest.TestCase):
    def setUp(self):
        self.base = sqlite3.connect(":memory:")
        self.addCleanup(self.base.close)
        self.base.executescript(ESQUEMA)

    def test_prestar(self):
        prestar(self.base, "El mapa", "Ada", 14)
        self.assertEqual(prestados(self.base, "Ada"), ["El mapa"])

    def test_no_presta_de_mas(self):
        with self.assertRaises(ValueError):
            prestar(self.base, "El mapa", "Ada", 60)
        self.assertEqual(prestados(self.base, "Ada"), [])

    def test_devolver(self):
        prestar(self.base, "El mapa", "Ada", 14)
        devolver(self.base, "El mapa")
        self.assertEqual(prestados(self.base, "Ada"), [])
