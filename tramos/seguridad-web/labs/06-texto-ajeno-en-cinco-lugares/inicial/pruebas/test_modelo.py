import unittest

from apoyo import Pagina, Taller
from variantes import VARIANTES


class Modelo(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.carla = self.taller.cliente("carla")

    def test_en_la_lista_el_titulo_es_texto(self):
        self.taller.cargar(titulo=VARIANTES["titulo"])
        pagina = Pagina(self.carla.get("/").text)
        textos = [enlace["texto"] for enlace in pagina.buscar("a")]
        self.assertIn(VARIANTES["titulo"], textos)
        self.assertEqual(pagina.buscar("script"), [])

    def test_los_comentarios_llegan_como_datos(self):
        numero = self.taller.cargar(comentario=VARIANTES["comentario"])
        respuesta = self.carla.get(f"/reparaciones/{numero}/comentarios")
        self.assertEqual(respuesta.mimetype, "application/json")
        self.assertEqual(respuesta.get_json()[0]["texto"], VARIANTES["comentario"])


if __name__ == "__main__":
    unittest.main()
