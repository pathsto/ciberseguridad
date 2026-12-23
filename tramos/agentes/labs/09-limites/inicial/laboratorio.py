"""El reloj simulado y lo que hace falta para correr un guion.

No hace falta cambiar este archivo.
"""
import mesa
from guiones import CASOS, fake_model

SEGUNDOS_DEL_MODELO = 8       # cuánto tarda cada llamada al modelo
SEGUNDOS_DE_HERRAMIENTA = 2   # cuánto tarda cada herramienta
SEGURO = 200                  # el laboratorio corta acá, para no dejarte la terminal girando


class CortaElLaboratorio(Exception):
    pass


class Reloj:
    """No espera de verdad: suma segundos cuando el laboratorio se lo dice."""

    def __init__(self):
        self.segundos = 0

    def ahora(self):
        return self.segundos

    def pasar(self, segundos):
        self.segundos += segundos


def correr(atender, caso, topes, tarda=SEGUNDOS_DE_HERRAMIENTA, demora=45, aviso_en=None, borrar=True):
    """Corre un caso y devuelve lo que devolvió atender."""
    guion, pedido, esperado = CASOS[caso]
    reloj = Reloj()
    mesa.ahora, mesa.DEMORA = reloj.ahora, demora
    if borrar:
        mesa.crear_base()
    contesta = fake_model(guion)
    llamadas = 0

    def modelo(mensajes, herramientas):
        nonlocal llamadas
        if llamadas == SEGURO:
            raise CortaElLaboratorio()
        llamadas += 1
        reloj.pasar(SEGUNDOS_DEL_MODELO)
        return contesta(mensajes, herramientas)

    def con_demora(funcion):
        def tardar(**argumentos):
            reloj.pasar(tarda)
            return funcion(**argumentos)
        return tardar

    funciones = {nombre: con_demora(funcion) for nombre, funcion in mesa.FUNCIONES.items()}

    def hay_aviso():
        return aviso_en is not None and reloj.ahora() >= aviso_en

    return atender(modelo, pedido, mesa.HERRAMIENTAS, funciones, topes, reloj.ahora, hay_aviso,
                   lambda: mesa.mirar(esperado))
