import unittest

from apoyo import CLAVE, EJEMPLO, Taller


class Secretos(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.ana = self.taller.cliente("ana")
        self.tomas = self.taller.cliente("tomas")

    def respuestas(self):
        """El nombre y la respuesta de cada pedido del recorrido."""
        yield "la lista", self.ana.get("/")
        yield "una reparación", self.ana.get("/reparaciones/1")
        # Agregá acá los pedidos que faltan.

    # Escribí acá tus seis pruebas.


if __name__ == "__main__":
    unittest.main()
