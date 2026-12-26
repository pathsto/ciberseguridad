"""Tus pruebas. / Your tests.

    python pruebas.py
"""
import unittest

from apoyo import aplicacion, el_arreglo, hacer, la_persona, lista, pedir
from permisos import puede
from tabla import TABLA


class Permisos(unittest.TestCase):
    def test_la_entrada_es_publica(self):
        with aplicacion() as app:
            self.assertEqual(pedir(app, "nadie", "GET", "/entrar").status_code, 200)

    # Parte 3: test_funcion. / Part 3: test_funcion.

    # Parte 4: test_pedidos y test_lista. / Part 4: test_pedidos and test_lista.

    # Parte 5: test_ruta_que_no_figura. / Part 5: test_ruta_que_no_figura.


if __name__ == "__main__":
    unittest.main()
