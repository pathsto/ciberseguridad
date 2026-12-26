import unittest

from apoyo import Taller


class Enlaces(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    # Escribí acá tus pruebas.


if __name__ == "__main__":
    unittest.main()
