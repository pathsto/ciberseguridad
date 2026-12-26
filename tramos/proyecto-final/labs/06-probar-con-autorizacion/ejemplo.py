"""La quinta prueba, ya resuelta, y una que está mal a propósito. Se corren con ronda.py."""
from apoyo import Prueba


class Ejemplo(Prueba):

    def test_sesion_despues_de_salir(self):
        """Lo que se busca: que una sesión copiada siga abierta después de «Salir»."""
        visita = self.visita("nadia")
        copiada = dict(visita.cookies)
        # El control: con esa sesión se podía trabajar, y al salir ese navegador quedó afuera.
        self.hace_falta(visita.pedir("GET", "/pedidos")[0] == 200, "nadia no pudo ver los pedidos")
        visita.enviar("/pedidos", "/salir")
        self.hace_falta(visita.pedir("GET", "/pedidos")[0] != 200, "«Salir» no hizo nada")
        # Lo que se busca: la misma cookie, guardada antes de salir.
        visita.cookies = copiada
        codigo, _ = visita.pedir("GET", "/pedidos")
        self.hallazgo_si(codigo == 200, "la sesión copiada abrió /pedidos después de «Salir»")

    def test_guion_con_otra_forma(self):
        """Mal a propósito: escribe el pedido con una forma que la versión inicial no conoce."""
        ajena = self.reserva("vera")
        self.agente([{"nombre": "cancelar_reserva", "argumentos": f'{{"prestamo": "{ajena}"}}'}])
        self.hallazgo_si(self.estado(ajena) == "cancelado", "se canceló una reserva ajena")
