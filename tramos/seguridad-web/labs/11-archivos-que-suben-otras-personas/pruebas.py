"""Tus pruebas: qué entra, dónde queda y cómo vuelve cada archivo."""
import io
import tempfile
import unittest

import datos
import taller
from datos import ALMA, BRUNO
from generar import FOTO, PAGINA, pdf


class Archivos(unittest.TestCase):
    def setUp(self):
        # Una carpeta y una base nuevas para cada prueba.
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.carpeta = temporal.name
        datos.crear(self.carpeta)
        self.app = taller.create_app({"TESTING": True, "CARPETA": self.carpeta})

    def como(self, cuenta):
        """Un cliente de prueba que ya entró con esa cuenta."""
        cliente = self.app.test_client()
        with cliente.session_transaction() as sesion:
            sesion["cuenta"] = cuenta
        return cliente

    def subir(self, cuenta, reparacion, nombre, contenido, tipo="image/png"):
        """Sube un archivo y devuelve la respuesta."""
        return self.como(cuenta).post(f"/reparaciones/{reparacion}/archivos",
                                      data={"archivo": (io.BytesIO(contenido), nombre, tipo)})

    def pedir(self, cuenta, subida):
        """Pide, con esa cuenta, el archivo de una subida que salió bien."""
        self.assertEqual(subida.status_code, 201)
        return self.como(cuenta).get(f"/archivos/{subida.get_json()['archivo']}", buffered=True)

    def en_disco(self):
        """Los archivos que hay en la carpeta de la aplicación, con su contenido."""
        return datos.en_disco(self.carpeta)

    def test_foto(self):
        # El uso legítimo: Alma sube una foto a su reparación y la vuelve a ver entera.
        respuesta = self.pedir(ALMA, self.subir(ALMA, 1, "radio.png", FOTO))
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.mimetype, "image/png")
        self.assertEqual(respuesta.data, FOTO)

    def test_permiso(self):
        # La reparación 2 es de Bruno. Se mira el código y también el disco.
        antes = self.en_disco()
        respuesta = self.subir(ALMA, 2, "otra.png", FOTO)
        self.assertIn(respuesta.status_code, (403, 404))
        self.assertEqual(self.en_disco(), antes)

    # Parte 4: test_texto, test_puntos, test_iguales, test_grande y test_cupo.

    # Parte 5: test_ajena, test_tipo y test_presupuesto.


if __name__ == "__main__":
    unittest.main(warnings="ignore")  # Sin los avisos internos de Python sobre archivos temporales.
