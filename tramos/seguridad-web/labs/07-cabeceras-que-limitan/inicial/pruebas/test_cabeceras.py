import unittest

from apoyo import Taller
from recorrer import respuestas


class Cabeceras(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_el_recorrido_trae_respuestas_de_las_tres_clases(self):
        codigos = {respuesta.status_code for _, respuesta in respuestas(self.taller)}
        self.assertLessEqual({200, 404, 500}, codigos)

    # Escribí acá tus pruebas.


if __name__ == "__main__":
    unittest.main()
