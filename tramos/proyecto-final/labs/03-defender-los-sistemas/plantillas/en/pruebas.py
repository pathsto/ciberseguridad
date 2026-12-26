"""The tests for my defences: each one fails on the initial version and passes on my copy.

From the proyecto folder:
    python3 etapa-3/pruebas.py                          all of them
    python3 etapa-3/pruebas.py Pruebas.test_NAME        just one
"""
import unittest

from caso import Caso, Visita, cookie_vieja


class Pruebas(Caso):
    """Each function whose name starts with test_ is a test."""


if __name__ == "__main__":
    unittest.main()
