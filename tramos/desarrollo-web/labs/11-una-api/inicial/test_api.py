"""Lo que un código no dice. / What a status code doesn't tell you.

    python -m unittest test_api
"""
import unittest

from prueba import Prueba


class LoQueNoDiceElCodigo(Prueba):
    def test_ejemplo(self):
        """Dado: el arreglo cargado queda como nuevo, diga lo que diga el pedido.
        Given: an added repair starts as new, whatever the request says."""
        cuerpo = '{"titulo": "Persiana trabada", "sector": "Lavadero", "estado": "cerrado"}'
        respuesta = self.pedir("agente", "POST /api/arreglos", "json", cuerpo)
        self.assertEqual(respuesta.get_json()["estado"], "nuevo")

    # Parte 4: escribí acá tus tres pruebas. Cada nombre empieza con test_.
    # Part 4: write your three tests here. Each name starts with test_.


if __name__ == "__main__":
    unittest.main()
