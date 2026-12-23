"""Las pruebas de la regla. Se corren desde trabajo/ con: python3 -m unittest"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from apoyo import agregar, avisos, base_vacia, leer_casos


class PruebasDeLaRegla(unittest.TestCase):
    def setUp(self):
        """Antes de cada prueba: una base nueva, con un solo sudo a las 14:00:00 en servidor."""
        self.con = base_vacia()
        agregar(self.con, id="S1", hora="14:00:00", fuente="ingresos", equipo="servidor",
                actor="irene", accion="sudo", resultado="éxito")

    def tearDown(self):
        self.con.close()

    def test_casos(self):
        """Cada renglón de casos.csv, solo con el sudo de las 14:00:00."""
        for caso in leer_casos():
            with self.subTest(caso["nombre"]):
                self.con.execute("DELETE FROM eventos WHERE id = 'E1'")
                agregar(self.con, id="E1", fuente="base", hora=caso["hora"], equipo=caso["equipo"],
                        actor=caso["actor"], accion=caso["accion"], objeto=caso["objeto"],
                        resultado=caso["resultado"])
                esperado = ["E1"] if caso["avisa"] else []
                self.assertEqual(avisos(self.con), esperado)

    # Acá va tu prueba de la línea repetida: def test_repetida(self):


if __name__ == "__main__":
    unittest.main()
