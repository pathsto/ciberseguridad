"""Qué orígenes admite cada dato de cada herramienta. Los orígenes son "persona", "base" y "ajeno"."""
from valor import Valor

# C: completá cada lista. Una lista vacía no admite nada.
ADMITE = {
    "buscar_cuenta": {"proveedor": []},
    "pagar_factura": {"factura": [], "importe": [], "cuenta": []},
    "pedir_visita": {"unidad": [], "fecha": []},
}

# E: el agente de recepción lee mensajes de cualquiera y le pasa datos a este. ¿Qué origen tiene lo que manda?
ORIGEN_DE_RECEPCION = None


def rechazo(herramienta, argumentos):
    """None si se permite. Si no, un texto con el argumento que lo frena y los orígenes que sobran."""
    for nombre, valor in argumentos.items():
        admitidos = set(ADMITE[herramienta].get(nombre, []))
        if not isinstance(valor, Valor):
            return f"{nombre}: sin origen"
        # D: ¿qué orígenes de valor no están entre los admitidos? El pedido se permite si no sobra ninguno.
        sobran = {"falta el punto D"}
        if sobran:
            return f"{nombre}: {', '.join(sorted(sobran))}"
    return None
