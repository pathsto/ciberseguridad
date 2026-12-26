import unittest

from apoyo import DE_ANA, Taller, numeros


class Buscar(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.ana = self.taller.cliente("ana")

    def test_un_apellido_comun(self):
        respuesta = self.ana.get("/buscar", query_string={"apellido": "Rivas"})
        self.assertEqual(numeros(respuesta), [1, 5])

    def test_un_apellido_con_apostrofo(self):
        respuesta = self.ana.get("/buscar", query_string={"apellido": "D'Ávila"})
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(numeros(respuesta), [3])

    def test_el_apellido_no_cambia_la_consulta(self):
        respuesta = self.ana.get("/buscar", query_string={"apellido": "x' OR '1'='1"})
        self.assertEqual(numeros(respuesta), [])


class Controles(unittest.TestCase):
    """El uso común. Pasa antes y después del arreglo."""

    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.ana = self.taller.cliente("ana")
        self.tomas = self.taller.cliente("tomas")

    def test_filtro_guardado(self):
        respuesta = self.ana.post("/filtros", data={"texto": "carga"}, follow_redirects=True)
        self.assertEqual(numeros(respuesta), [3])

    def test_agente(self):
        respuesta = self.ana.get("/agente", query_string={"pedido": "las baratas"})
        self.assertEqual(numeros(respuesta), [5])

    def test_etiqueta(self):
        respuesta = self.tomas.post("/reparaciones/5/etiqueta")
        self.assertEqual(respuesta.status_code, 303)
        self.assertEqual(self.taller.etiquetas(), ["5 | Zumba un poco"])
        self.assertEqual(self.taller.archivos(), ["etiquetas.txt"])

    def test_la_lista_de_ana(self):
        self.assertEqual(numeros(self.ana.get("/")), DE_ANA)


if __name__ == "__main__":
    unittest.main()
