import unittest

from apoyo import Taller


class Controles(unittest.TestCase):
    """El uso común. Pasa antes y después del arreglo."""

    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_la_lista_y_una_reparacion(self):
        ana = self.taller.cliente("ana")
        self.assertIn("Vidrio partido", ana.get("/").text)
        self.assertEqual(ana.get("/reparaciones/1").status_code, 200)

    def test_el_precio_de_un_repuesto(self):
        respuesta = self.taller.cliente("tomas").get("/repuestos/pantalla")
        self.assertIn("Precio: 21000", respuesta.text)

    def test_con_una_clave_revocada_no_hay_precio(self):
        self.taller.servicio.revocar("repuestos")
        respuesta = self.taller.cliente("tomas").get("/repuestos/pantalla")
        self.assertEqual(respuesta.status_code, 502)


if __name__ == "__main__":
    unittest.main()
