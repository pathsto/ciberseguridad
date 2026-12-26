"""Las pruebas de la aplicación. Se corren con: ENTORNO/bin/python -m unittest discover -s pruebas"""
import unittest

from presupuesto import hoja_interna, presupuesto

REPARACION = {
    "numero": 6,
    "cliente": "Ana Rivas",
    "trabajo": "Cambio de pantalla",
    "nota": "Paso a la tarde",
    "fecha": "2027-03-12",
    "repuesto": 3120000,
    "total": 4850000,
}


class Presupuesto(unittest.TestCase):
    def test_dice_de_quien_es_y_cuanto_sale(self):
        texto = presupuesto(REPARACION)
        self.assertIn("Cliente: Ana Rivas\n", texto)
        self.assertIn("Total: $ 48.500,00\n", texto)

    def test_la_entrega_saltea_el_fin_de_semana(self):
        self.assertIn("Lista el 17/03/2027\n", presupuesto(REPARACION))

    def test_la_nota_sale_como_se_escribio(self):
        self.assertIn("Nota del cliente: Paso a la tarde\n", presupuesto(REPARACION))

    def test_la_hoja_interna_dice_lo_que_paga_el_taller(self):
        self.assertIn("lo que paga el taller: $ 31.200,00\n", hoja_interna(REPARACION))

    # Escribí acá tu prueba del aviso A.


if __name__ == "__main__":
    unittest.main()
