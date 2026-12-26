import unittest

from apoyo import Taller


class Modelo(unittest.TestCase):
    """Fallan antes del arreglo."""

    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_la_ficha_no_sale_de_esta_maquina(self):
        r = self.taller.ficha("https://127.0.0.1/panel")
        self.assertEqual(r.conexiones, [])
        self.assertEqual(r.codigo, 400)

    def test_el_agente_no_abre_esta_maquina(self):
        r = self.taller.agente("https://127.0.0.1/panel")
        self.assertEqual(r.conexiones, [])
        self.assertEqual(r.codigo, 400)


class Controles(unittest.TestCase):
    """El uso común. Pasa antes y después del arreglo."""

    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_la_ficha_de_un_proveedor(self):
        r = self.taller.ficha("https://fichas.repuestos.example/pantalla-6")
        self.assertEqual(r.codigo, 200)
        self.assertIn("Lleva 4 tornillos", r.texto)

    def test_el_agente_abre_una_pagina_de_afuera(self):
        r = self.taller.agente("https://blog.example/limpieza")
        self.assertEqual(r.codigo, 200)
        self.assertIn("sin rayarlo", r.texto)

    def test_el_agente_trae_entera_una_pagina_larga(self):
        r = self.taller.agente("https://manual.example/")
        self.assertEqual(r.texto.count("Manual completo."), 3000)


if __name__ == "__main__":
    unittest.main()
