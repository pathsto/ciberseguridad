"""Lo que hay entre el programa y la mesa, simulado. No se toca.

Cada caso falla de una manera distinta. No espera de verdad ni usa internet.
"""
import json

import mesa


class Corte(BaseException):
    """Hace de corte de luz: el programa se detiene en ese punto."""


class Conexion:
    def __init__(self, caso):
        self.caso, self.intentos, self.atrasados = caso, 0, []

    def crear_tarea(self, equipo, accion, clave=None):
        self.intentos += 1
        try:
            resultado = self.llevar(equipo, accion, clave)
        except Exception as error:
            print(f"Intento {self.intentos}: {type(error).__name__}: {error}")
            raise
        print(f"Intento {self.intentos}: {json.dumps(resultado)}")
        return resultado

    def llevar(self, equipo, accion, clave):
        if self.caso == "ocupada" and self.intentos <= 2 or self.caso == "siempre-ocupada":
            raise mesa.Ocupada("probá más tarde, no se hizo nada")
        if self.caso == "perdida" and self.intentos == 1:
            raise TimeoutError("pasaron 5 segundos sin respuesta")
        if self.caso == "tarde":
            self.atrasados.append((equipo, accion, clave))
            raise TimeoutError("pasaron 5 segundos sin respuesta")
        resultado = mesa.crear_tarea(equipo, accion, clave)
        if self.caso == "muda" and self.intentos == 1 or self.caso == "siempre-muda":
            raise TimeoutError("pasaron 5 segundos sin respuesta")
        if self.caso == "corte":
            raise Corte()
        return resultado

    def buscar_por_clave(self, clave):
        resultado = mesa.buscar_por_clave(clave)
        print(f"Pregunta por el estado: {json.dumps(resultado)}")
        return resultado

    def entregar_atrasados(self):
        """En el caso tarde, los pedidos llegan a la mesa cuando el programa ya terminó."""
        for pedido in self.atrasados:
            mesa.crear_tarea(*pedido)
