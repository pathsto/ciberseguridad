import unittest

from apoyo import Pagina, Taller
from variantes import VARIANTES


class Salida(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.carla = self.taller.cliente("carla")

    def ver(self, **campos):
        """Carga una reparación con esos campos y devuelve su página, separada en elementos."""
        numero = self.taller.cargar(**campos)
        return Pagina(self.carla.get(f"/reparaciones/{numero}").text)

    def test_una_reparacion_comun_se_ve_completa(self):
        pagina = self.ver(titulo="No carga", foto="https://fotos.example/1.jpg")
        self.assertEqual(pagina.buscar("h1")[0]["texto"], "No carga")
        self.assertEqual(pagina.buscar("a")[0]["atributos"]["href"], "https://fotos.example/1.jpg")
        self.assertEqual(pagina.datos()["equipo"], "Tableta")
        self.assertEqual(len(pagina.buscar("script")), 2)

    # Escribí acá tus pruebas.


if __name__ == "__main__":
    unittest.main()
