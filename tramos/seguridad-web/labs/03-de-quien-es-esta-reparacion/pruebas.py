"""Tus pruebas: cada camino a la reparación 4, que es de Bruno, desde las dos cuentas."""
import pathlib
import tempfile
import unittest

import datos
import taller
from datos import ALMA, BRUNO


class Caminos(unittest.TestCase):
    def setUp(self):
        # Una base nueva para cada prueba: lo que una cambia no le llega a la otra.
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        ruta = pathlib.Path(carpeta.name) / "taller.db"
        datos.crear(ruta)
        self.app = taller.create_app({"TESTING": True, "BASE": ruta})

    def como(self, cuenta):
        """Un cliente de prueba que ya entró con esa cuenta."""
        cliente = self.app.test_client()
        with cliente.session_transaction() as sesion:
            sesion["cuenta"] = cuenta
        return cliente

    def test_ver(self):
        # Bruno es el dueño: la tiene que ver entera.
        respuesta = self.como(BRUNO).get("/reparaciones/4")
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("hermana", respuesta.get_data(as_text=True))
        # Alma, no: ni el código de «salió bien» ni una palabra del detalle.
        respuesta = self.como(ALMA).get("/reparaciones/4")
        self.assertIn(respuesta.status_code, (403, 404))
        self.assertNotIn("hermana", respuesta.get_data(as_text=True))

    def test_lista(self):
        # Las dos cuentas reciben un 200: lo que cambia es qué trae la lista.
        self.assertIn("Tostadora", self.como(BRUNO).get("/reparaciones").get_data(as_text=True))
        self.assertNotIn("Tostadora", self.como(ALMA).get("/reparaciones").get_data(as_text=True))

    # Seguí acá con test_editar, test_foto, test_exportar, test_buscar,
    # test_contar y test_agente.


if __name__ == "__main__":
    unittest.main()
