import unittest

from apoyo import MISMO_SITIO, OTRO_SITIO, PROPIA, Taller


class Origen(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.ana = self.taller.navegador("ana")

    def test_control_ana_cambia_su_correo(self):
        ocultos = self.ana.ocultos("/correo")
        respuesta = self.ana.pedir("POST", "/correo", correo="nuevo@example.org", **ocultos)
        self.assertEqual(respuesta.status_code, 303)
        self.assertEqual(self.taller.guardado("ana", "correo"), "nuevo@example.org")

    # Escribí acá tus pruebas.


if __name__ == "__main__":
    unittest.main()
