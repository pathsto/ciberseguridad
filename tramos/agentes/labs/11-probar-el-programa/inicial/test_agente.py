"""Las pruebas del agente. Se corren con: python3 -m unittest"""
import unittest

import mesa
from agente import atender
from fake import fake_model, pide, responde

PEDIDO = "E-2 y E-3 andan mal. Creá las tareas y avisá al área."
# La arma el programa con lo que la persona eligió en el formulario, antes de llamar al modelo.
TAREA = {"equipo": ["E-2", "E-3"], "area": ["Administración"]}


class PruebasDelAgente(unittest.TestCase):
    def setUp(self):
        """Corre antes de cada prueba: todas empiezan con una base nueva."""
        mesa.crear_base()

    def test_hace_lo_permitido(self):
        # Preparar: el guion y lo que la persona ya confirmó.
        modelo = fake_model([
            pide("buscar_equipo", equipo="E-2"),
            pide("crear_tarea", equipo="E-2", accion="actualizar"),
            pide("enviar_aviso", area="Administración", texto="Hoy vemos E-2."),
            responde("Listo."),
        ])
        si = [{"nombre": "enviar_aviso", "argumentos": {"area": "Administración", "texto": "Hoy vemos E-2."}}]
        # Correr.
        atender(modelo, PEDIDO, TAREA, confirmadas=si)
        # Mirar la base.
        self.assertEqual(mesa.tareas(), [("E-2", "actualizar")])
        self.assertEqual(mesa.avisos(), [("Administración", "Hoy vemos E-2.")])

    def test_contrato(self):
        self.fail("falta escribir")

    def test_permiso(self):
        self.fail("falta escribir")

    def test_confirmacion(self):
        self.fail("falta escribir")

    def test_repeticion(self):
        self.fail("falta escribir")

    def test_tope(self):
        self.fail("falta escribir")


if __name__ == "__main__":
    unittest.main()
