import unittest

from apoyo import Taller, numeros


class Permiso(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.ana = self.taller.cliente("ana")

    def test_un_permiso_que_no_se_puede_leer_no_deja_pasar(self):
        respuesta = self.ana.get("/reparaciones/4")
        self.assertEqual(respuesta.status_code, 404)
        self.assertNotIn("No carga de noche", respuesta.text)


class Controles(unittest.TestCase):
    """El uso común. Pasa antes y después del arreglo."""

    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.ana = self.taller.cliente("ana")
        self.tomas = self.taller.cliente("tomas")

    def test_la_lista_de_ana(self):
        respuesta = self.ana.get("/")
        self.assertEqual(respuesta.status_code, 200)
        self.assertLessEqual({1, 2, 3, 5}, set(numeros(respuesta)))

    def test_ana_ve_la_que_bruno_le_autorizo(self):
        self.assertEqual(self.ana.get("/reparaciones/2").status_code, 200)

    def test_terminar_con_repuesto(self):
        respuesta = self.tomas.post("/reparaciones/1/terminar")
        self.assertEqual(respuesta.status_code, 303)
        self.assertEqual(self.taller.como_quedo(1), ("terminada", 1, {"pantalla": 1, "bateria": 0}))

    def test_lo_que_no_existe_da_404(self):
        self.assertEqual(self.ana.get("/reparaciones/99").status_code, 404)
        self.assertEqual(self.ana.get("/nada").status_code, 404)


if __name__ == "__main__":
    unittest.main()
