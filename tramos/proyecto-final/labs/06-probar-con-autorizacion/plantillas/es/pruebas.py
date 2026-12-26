"""Mis cuatro pruebas de la etapa 6. Se corren con ronda.py, desde la carpeta proyecto."""
from apoyo import Prueba


class Pruebas(Prueba):

    def test_ALGO(self):
        """E0: quién logra qué, y no debería."""
        # 1. Preparar lo que hace falta.
        # 2. El control: lo permitido anda. Si no, esta prueba no dice nada.
        self.hace_falta(False, "todavía no la escribí")
        # 3. Lo que se busca.
        self.hallazgo_si(False, "qué pasó, en una frase")
