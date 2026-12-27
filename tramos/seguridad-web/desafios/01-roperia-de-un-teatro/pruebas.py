"""Tus pruebas. Corren contra roperia.py, el de esta misma carpeta."""
import unittest

import roperia

TELON, PATA, COSTURA, ENCARGO = 1, 2, 3, 4  # las cuatro cuentas


class Pruebas(unittest.TestCase):
    def setUp(self):
        self.con = roperia.nueva()  # cada prueba empieza con la base recién hecha

    def pedir(self, cuenta, metodo, camino, **datos):
        return roperia.pedir(self.con, cuenta, metodo, camino, **datos)

    def prestamo(self, numero):
        """Lo que quedó guardado, sin pasar por la aplicación."""
        return dict(self.con.execute("SELECT * FROM prestamos WHERE id = ?", (numero,)).fetchone())

    def test_una_compania_ve_su_lista(self):
        codigo, lista = self.pedir(TELON, "GET", "/prestamos")
        self.assertEqual(codigo, 200)
        self.assertEqual([p["id"] for p in lista], [1, 2])
        self.assertEqual(len(self.pedir(COSTURA, "GET", "/prestamos")[1]), 4)

    # Escribí las tuyas acá. El nombre de cada una tiene que empezar con test_.


if __name__ == "__main__":
    unittest.main()
