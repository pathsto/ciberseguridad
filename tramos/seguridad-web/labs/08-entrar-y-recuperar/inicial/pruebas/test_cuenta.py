import unittest

from apoyo import CLAVES, NUEVA, Taller


class Entrar(unittest.TestCase):
    maxDiff = None  # si dos páginas son distintas, muestra la diferencia entera

    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_ana_entra_con_su_clave(self):
        self.assertEqual(self.taller.entrar("ana", CLAVES["ana"]).codigo, 303)

    def test_una_clave_equivocada_se_ve_igual_exista_o_no_la_cuenta(self):
        ana = self.taller.entrar("ana", "no es esta")
        nadie = self.taller.entrar("nadie", "no es esta")
        self.assertEqual(ana.codigo, nadie.codigo)
        self.assertEqual(ana.pagina, nadie.pagina)
        self.assertEqual(ana.hashes, nadie.hashes)

    # Parte 3: escribí acá tus pruebas del límite.


class Recuperar(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_ana_elige_otra_clave_con_su_enlace(self):
        self.taller.pedir_enlace("ana")
        self.assertEqual(self.taller.restablecer(self.taller.enlace(), "ana", NUEVA).codigo, 303)
        self.assertEqual(self.taller.entrar("ana", NUEVA).codigo, 303)
        self.assertEqual(self.taller.entrar("ana", CLAVES["ana"]).codigo, 401)

    # Parte 4: escribí acá tus pruebas del enlace.


if __name__ == "__main__":
    unittest.main()
