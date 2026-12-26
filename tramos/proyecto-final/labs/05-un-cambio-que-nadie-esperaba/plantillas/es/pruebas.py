"""Las pruebas de esta etapa: cada una falla en etapa-5/antes y pasa en percha.

Desde la carpeta proyecto:
    python3 etapa-5/pruebas.py                          en percha
    PERCHA=etapa-5/antes python3 etapa-5/pruebas.py     en el estado de antes
"""
import unittest

from caso import Caso


class Pruebas(Caso):
    """Cada función que empieza con test_ es una prueba. Podés usar ver, mandar, entra, base, dato,
    correr y copiar, como en la etapa 3: están explicadas en caso.py."""


if __name__ == "__main__":
    unittest.main()
