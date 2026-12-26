"""My four tests for phase 6. They run with ronda.py, from the proyecto folder."""
from apoyo import Prueba


class Pruebas(Prueba):

    def test_ALGO(self):
        """E0: who manages to do what, and shouldn't."""
        # 1. Prepare whatever is needed.
        # 2. The control: what is allowed works. If not, this test says nothing.
        self.hace_falta(False, "I haven't written it yet")
        # 3. What is being looked for.
        self.hallazgo_si(False, "what happened, in one sentence")
