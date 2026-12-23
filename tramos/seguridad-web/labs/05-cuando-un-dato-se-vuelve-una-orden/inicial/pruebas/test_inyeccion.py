import unittest

from apoyo import DE_ANA, Taller, numeros


class Inyeccion(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.ana = self.taller.cliente("ana")
        self.tomas = self.taller.cliente("tomas")

    # Escribí acá tus siete pruebas.


if __name__ == "__main__":
    unittest.main()
