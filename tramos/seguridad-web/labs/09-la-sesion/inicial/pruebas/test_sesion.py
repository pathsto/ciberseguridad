import unittest

from apoyo import HORA, MINUTO, Taller


class Sesion(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_control_quien_entra_ve_la_pagina_que_queria(self):
        ana = self.taller.navegador()
        self.assertEqual(ana.pedir("GET", "/reparaciones/1").location, "/ingresar")
        self.assertEqual(ana.ingresar("ana").location, "/reparaciones/1")
        self.assertTrue(ana.adentro())

    def test_control_en_la_base_no_queda_el_identificador(self):
        ana = self.taller.navegador("ana")
        guardado = str(self.taller.sesiones())
        for valor in ana.cookies.values():
            self.assertNotIn(valor, guardado)

    # Escribí acá tus pruebas.


if __name__ == "__main__":
    unittest.main()
