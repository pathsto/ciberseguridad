"""El uso común del taller y, acá abajo, la prueba del aviso."""
import unittest

from apoyo import Taller


class UsoComun(unittest.TestCase):
    """Pasa antes y después del arreglo."""

    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_ana_ve_su_reparacion(self):
        respuesta = self.taller.pedir("reparaciones.ver", "ana", 1)
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("Vidrio partido", respuesta.text)

    def test_bruno_no_ve_la_de_ana(self):
        self.assertEqual(self.taller.pedir("reparaciones.ver", "bruno", 1).status_code, 404)


class Aviso(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    # Escribí acá la prueba del aviso y la de quien sí puede.


if __name__ == "__main__":
    unittest.main()
