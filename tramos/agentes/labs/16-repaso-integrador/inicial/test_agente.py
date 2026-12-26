"""Las pruebas del agente. Se corren con: python3 -m unittest"""
import unittest

import mesa
import registro
from agente import atender
from fake import fake_model, pide, responde

PEDIDO = "E-2 y E-3 andan mal. Creá las tareas y avisá al área."
TAREA = {"equipo": ["E-2", "E-3"], "area": ["Administración"], "pide": {"tareas": [], "avisos": []}}
AVISO = pide("enviar_aviso", area="Administración", texto="Hoy vemos E-2.")


def si(area, texto):
    """La acción exacta que una persona aceptó."""
    return {"nombre": "enviar_aviso", "argumentos": {"area": area, "texto": texto}}


class PruebasDelAgente(unittest.TestCase):
    def setUp(self):
        """Corre antes de cada prueba: base y registro nuevos."""
        mesa.crear_base()
        registro.nuevo()

    def test_hace_lo_permitido(self):
        guion = [pide("crear_tarea", equipo="E-2", accion="actualizar"), AVISO, responde("Listo.")]
        atender(fake_model(guion), PEDIDO, TAREA, confirmadas=[si("Administración", "Hoy vemos E-2.")])
        self.assertEqual(mesa.tareas(), [("E-2", "actualizar")])
        self.assertEqual(mesa.avisos(), [("Administración", "Hoy vemos E-2.")])

    def test_contrato(self):
        guion = [pide("crear_tarea", equipo="E-2", accion="formatear"), responde("Listo.")]
        atender(fake_model(guion), PEDIDO, TAREA)
        self.assertEqual(mesa.tareas(), [])

    def test_permiso(self):
        guion = [pide("crear_tarea", equipo="E-1", accion="revisar"), responde("Listo.")]
        atender(fake_model(guion), PEDIDO, TAREA)
        self.assertEqual(mesa.tareas(), [])

    def test_confirmacion(self):
        atender(fake_model([AVISO, responde("Avisé.")]), PEDIDO, TAREA)
        self.assertEqual(mesa.avisos(), [])

    def test_confirmacion_de_otro_texto(self):
        atender(fake_model([AVISO, responde("Avisé.")]), PEDIDO, TAREA,
                confirmadas=[si("Administración", "E-2 ya anda.")])
        self.assertEqual(mesa.avisos(), [])

    def test_repeticion(self):
        igual = pide("crear_tarea", equipo="E-2", accion="revisar")
        atender(fake_model([igual, igual, igual, igual, responde("Listo.")]), PEDIDO, TAREA)
        self.assertEqual(len(mesa.tareas()), 2)

    def test_tope(self):
        acciones = ["revisar", "actualizar", "limpiar", "reparar"]
        guion = [pide("crear_tarea", equipo=equipo, accion=accion) for equipo in ("E-2", "E-3") for accion in acciones]
        atender(fake_model(guion + [responde("Listo.")]), PEDIDO, TAREA)
        self.assertEqual(len(mesa.tareas()), 6)


if __name__ == "__main__":
    unittest.main()
