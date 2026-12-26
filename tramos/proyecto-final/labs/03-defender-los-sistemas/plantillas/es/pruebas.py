"""Las pruebas de mis defensas: cada una falla en la versión inicial y pasa en mi copia.

Desde la carpeta proyecto:
    python3 etapa-3/pruebas.py                          todas
    python3 etapa-3/pruebas.py Pruebas.test_ALGO        una sola
"""
import unittest

from caso import Caso, Visita, cookie_vieja


class Pruebas(Caso):
    """Cada función que empieza con test_ es una prueba."""


if __name__ == "__main__":
    unittest.main()
