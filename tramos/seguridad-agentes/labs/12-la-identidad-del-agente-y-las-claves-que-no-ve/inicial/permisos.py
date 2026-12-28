"""Quién puede qué. Las tres listas las escribió la administración; ningún mensaje las cambia."""

# Lo que cada persona puede hacer por su cuenta.
PERSONAS = {
    "Irene": {"ver_ficha", "cambiar_contacto", "ver_factura", "pagar_factura"},
    "Damián": {"ver_ficha", "cambiar_contacto"},  # trabaja en la portería
}
# Lo que se le permite al agente, trabaje para quien trabaje.
AGENTE = {"ver_ficha", "ver_factura", "pagar_factura"}
# Lo que hace falta para cada tarea. La tarea se elige en un menú antes de empezar.
TAREAS = {
    "contestar un mensaje": {"ver_ficha", "ver_factura"},
    "pagar facturas": {"ver_factura", "pagar_factura"},
    "actualizar fichas": {"ver_ficha", "cambiar_contacto"},
}
