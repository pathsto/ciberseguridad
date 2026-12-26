"""Tus pruebas del reintento. / Your tests of the retry.

    python -m unittest test_reintento
"""
import unittest

from prueba import Prueba


class Reintento(Prueba):
    def test_sin_clave(self):
        """Dada: sin clave, dos pedidos son dos arreglos. / Given: with no key, two requests are two repairs."""
        self.assertEqual(self.cargar().status_code, 201)
        self.assertEqual(self.cargar().status_code, 201)
        self.assertEqual(self.cuantos(), 2)

    # Parte 5: escribí acá tus tres pruebas. Cada nombre empieza con test_.
    # Part 5: write your three tests here. Each name starts with test_.


if __name__ == "__main__":
    unittest.main()
