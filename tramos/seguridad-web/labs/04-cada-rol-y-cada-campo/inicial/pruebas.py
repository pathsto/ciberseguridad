"""Tus pruebas. Se corren con: python3 pruebas.py"""
import unittest

from apoyo import ALMA, BRUNO, CORA, QUIENES, Taller, cambia, codigo
from matriz import CAMPOS, RUTAS

ROLES = ("cliente", "tecnico", "coordinacion")


class Matriz(unittest.TestCase):
    def test_salud(self):
        """El modelo: una sola fila de la matriz, recorrida celda por celda."""
        for quien, pasa in zip(QUIENES, RUTAS["salud"]):
            with self.subTest(ruta="salud", quien=quien):
                if pasa:
                    self.assertLess(codigo(quien, "salud"), 400)
                else:
                    self.assertIn(codigo(quien, "salud"), (401, 403))

    # Parte 3: test_rutas y test_campos.


class Permisos(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_el_permiso_sobre_el_dato_sigue(self):
        """Bruno puede editar reparaciones, y la 1 no es suya."""
        respuesta = self.taller.entrar(BRUNO).post("/reparaciones/1/editar", data={"titulo": "Otro"})
        self.assertEqual(respuesta.status_code, 404)
        self.assertEqual(self.taller.leer("reparaciones", 1)["titulo"], "Radio que no enciende")

    # Parte 5: test_una_ruta_sin_regla_queda_cerrada y test_un_rol_retirado_ya_no_pasa.


if __name__ == "__main__":
    unittest.main()
