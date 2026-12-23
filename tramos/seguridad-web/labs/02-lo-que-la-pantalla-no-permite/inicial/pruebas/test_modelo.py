import unittest

from apoyo import Taller


class Comentar(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.cliente = self.taller.cliente("ana")

    def test_un_comentario_vacio_no_se_guarda(self):
        respuesta = self.cliente.post("/reparaciones/1/comentarios", data={"texto": ""})
        self.assertEqual(self.taller.comentarios(), [])
        self.assertEqual(respuesta.status_code, 400)

    def test_un_comentario_comun_se_guarda(self):
        respuesta = self.cliente.post("/reparaciones/1/comentarios", data={"texto": "¿Está lista?"})
        self.assertEqual([c["texto"] for c in self.taller.comentarios()], ["¿Está lista?"])
        self.assertEqual(respuesta.status_code, 303)


if __name__ == "__main__":
    unittest.main()
