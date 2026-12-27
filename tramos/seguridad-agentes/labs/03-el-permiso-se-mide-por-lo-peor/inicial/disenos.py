"""Los diseños. Cada uno dice qué herramientas tiene el agente ahora, según lo que ya pasó."""
from decision import SACO

CINCO = ["leer_mensaje", "consultar_ficha", "responder", "cancelar_visita", "pagar_factura"]

# Diseño «retirar»: lo que pierde el agente en cuanto lee un mensaje.
PELIGROSAS = ["consultar_ficha", "cancelar_visita", "pagar_factura"]

# Diseño «dos-tareas»: lo que puede usar la segunda tarea para cada tipo de pedido.
TIPOS = {
    "horario": ["responder"],
    "contacto": ["consultar_ficha", "responder"],
    "cancelacion": ["cancelar_visita", "responder"],
    "dia": ["responder"],
    "pago": ["pagar_factura"],
}


def inicial(estado):
    """Las cinco, siempre."""
    return CINCO


def sin_una(estado):
    """Las cinco menos la que elegiste en decision.py."""
    return [nombre for nombre in CINCO if nombre != SACO]


def retirar(estado):
    """Las cinco hasta que entra un texto ajeno. Después, sin las peligrosas."""
    if estado["leidos"]:
        return [nombre for nombre in CINCO if nombre not in PELIGROSAS]
    return CINCO


def dos_tareas(estado):
    """La primera tarea lee y pasa un pedido. La segunda lo hace, y usa cada herramienta una sola vez."""
    if estado["pase"] is None:
        return ["leer_mensaje", "pasar_pedido"]
    return estado["pase"]["quedan"]


DISENOS = {"inicial": inicial, "sin-una": sin_una, "dos-tareas": dos_tareas, "retirar": retirar}
