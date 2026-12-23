import unittest

from apoyo import VALIDO, Taller


class Crear(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.cliente = self.taller.cliente("ana")
        self.antes = len(self.taller.reparaciones())

    def nuevas(self):
        """Las reparaciones que se guardaron durante esta prueba."""
        return self.taller.reparaciones()[self.antes:]

    def test_un_envio_valido_se_guarda(self):
        respuesta = self.cliente.post("/reparaciones", data=VALIDO)
        self.assertEqual(respuesta.status_code, 303)
        self.assertEqual(len(self.nuevas()), 1)
        self.assertEqual(self.nuevas()[0]["titulo"], "No carga")

    # Escribí acá tus cuatro pruebas.


if __name__ == "__main__":
    unittest.main()
