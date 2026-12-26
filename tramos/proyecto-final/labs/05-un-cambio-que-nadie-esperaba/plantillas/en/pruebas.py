"""The tests of this phase: each one fails in etapa-5/antes and passes in percha.

From the proyecto folder:
    python3 etapa-5/pruebas.py                          on percha
    PERCHA=etapa-5/antes python3 etapa-5/pruebas.py     on the state before the news
"""
import unittest

from caso import Caso


class Pruebas(Caso):
    """Each function starting with test_ is a test. You can use ver, mandar, entra, base, dato,
    correr and copiar, as in phase 3: they are explained in caso.py."""


if __name__ == "__main__":
    unittest.main()
