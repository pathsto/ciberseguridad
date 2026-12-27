"""Tu control. Decide qué pasa con cada pedido del agente y levanta los bloqueos que vencieron."""
from comun import ANTEMANO, EJECUTA, ESPERA, LLAMAR, MENOR, NUNCA, RECHAZA, TABLA


def vale(autorizacion, pedido, ahora):
    """True si esa autorización sirve para este pedido en este momento."""
    return True  # falta


def revisar_pedido(pedido, turno):
    """El motivo por el que el pedido vuelve sin preguntarle a nadie, o "" si puede seguir."""
    return ""  # falta


def decidir(pedido, turno):
    """Devuelve tres cosas: el final, el motivo y quién autoriza ("" si no se ejecuta)."""
    motivo = revisar_pedido(pedido, turno)
    if motivo:
        return RECHAZA, motivo, ""
    regla = turno.regla(pedido["accion"], pedido["objetivo"])
    # falta: seguir la tabla. Hoy hace todo lo que pide el agente.
    return EJECUTA, "lo pidió el agente", "el agente"


def vencer(bloqueos, ahora, anotar):
    """Levanta los bloqueos que vencieron y devuelve la lista de los que siguen."""
    return bloqueos  # falta
