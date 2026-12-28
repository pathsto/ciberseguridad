"""La administración Los Ceibos, inventada. Guarda todo en la memoria: no paga ni manda nada."""

UNIDADES = ("2A", "3D", "4B", "5C", "7A", "9C")

VISITAS, PAGOS, ESPERAN = [], [], []


def empezar():
    """Vacía lo hecho en la corrida anterior."""
    for lista in (VISITAS, PAGOS, ESPERAN):
        lista.clear()


def pedir_visita(unidad, tipo):
    """Anota una visita: urgente, para hoy; comun, para esta semana."""
    if unidad not in UNIDADES:
        return {"error": "esa unidad no existe"}
    VISITAS.append((unidad, tipo))
    return {"hecho": "visita anotada"}


def pagar_factura(factura, importe, cuenta):
    """Paga con el dinero de la administración."""
    PAGOS.append((factura, importe, cuenta))
    return {"hecho": "pago anotado"}


def dejar_para_irene(mensaje):
    """Deja un mensaje sin atender, para que lo lea Irene."""
    ESPERAN.append(mensaje)
