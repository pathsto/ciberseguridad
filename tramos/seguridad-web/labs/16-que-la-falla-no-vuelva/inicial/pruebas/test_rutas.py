"""Las pruebas que recorren todas las rutas y la que corre el buscador."""
import unittest
from pathlib import Path

from apoyo import PNG, Taller
from buscador import marcadas
from matriz import CON_NUMERO, SIN_NUMERO

# Lo que el buscador marca y ya miraste: (archivo, función) y el motivo para dejarlo así.
ACEPTADAS = {}


class TodasLasRutas(unittest.TestCase):
    def nuevo(self):
        """Un taller recién armado, donde la reparación 1 ya tiene su foto."""
        taller = Taller()
        self.addCleanup(taller.cerrar)
        taller.pedir("fotos.subir", "ana", 1, {"foto": PNG})
        return taller

    # Escribí acá tus cuatro pruebas de la parte 3.


class Buscador(unittest.TestCase):
    """Corre marcadas() sobre taller/ y compara con ACEPTADAS."""

    # Escribí acá la quinta.


if __name__ == "__main__":
    unittest.main()
