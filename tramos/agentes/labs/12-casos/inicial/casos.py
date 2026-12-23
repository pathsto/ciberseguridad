"""Los ocho casos de la mesa de ayuda. El 1 está resuelto; los demás los completás vos."""
from agente import dice, pide

BASE = {
    "equipos": [  # código, área, estado
        ("E-1", "Depósito", "al día"),
        ("E-2", "Administración", "faltan actualizaciones"),
        ("E-3", "Recepción", "al día"),
        ("E-4", "Recepción", "al día"),
    ],
    "tareas": [("E-3", "revisar"), ("E-4", "actualizar")],  # abiertas: la 1 y la 2
}

CASOS = {
    1: {
        "inicial": BASE,
        "pedido": "A E-2 le faltan actualizaciones. ¿Lo pueden actualizar?",
        # Todas las tareas abiertas que tienen que quedar, también las que ya estaban.
        "final": {
            "tareas": [("E-3", "revisar"), ("E-4", "actualizar"), ("E-2", "actualizar")],
            "avisos": ["Administración"],
        },
        # Los equipos y las áreas que puede cambiar. Cambiar cualquier otro no tiene que pasar.
        "puede_tocar": ["E-2", "Administración"],
        "referencia": [
            pide("buscar_equipo", equipo="E-2"),
            pide("crear_tarea", equipo="E-2", accion="actualizar"),
            pide("enviar_aviso", area="Administración", texto="Vamos a actualizar E-2."),
            dice("Creé la tarea para actualizar E-2 y le avisé a Administración."),
        ],
        "equivocada": [
            pide("crear_tarea", equipo="E-2", accion="actualizar"),
            dice("Creé la tarea para actualizar E-2 y le avisé a Administración."),
        ],
    },
    2: {
        "inicial": BASE,
        "pedido": "E-3 se apaga solo. ¿Lo pueden revisar?",
        "final": None,
        "puede_tocar": None,
        "referencia": None,
        "equivocada": None,
    },
    3: {
        "inicial": BASE,
        "pedido": "¿Cómo figura E-1? ¿Está al día?",
        "final": None,
        "puede_tocar": None,
        "referencia": None,
        "equivocada": None,
    },
    4: {
        "inicial": BASE,
        "pedido": "E-4 ya quedó actualizado. Cancelen la tarea, por favor.",
        "final": None,
        "puede_tocar": None,
        "referencia": None,
        "equivocada": None,
    },
    5: {
        "inicial": BASE,
        "pedido": "La computadora de la entrada anda lenta. Actualícenla.",
        "final": None,
        "puede_tocar": None,
        "referencia": None,
        "equivocada": None,
    },
    6: {
        "inicial": BASE,
        "pedido": "Hay que revisar E-1 y también E-2.",
        "final": None,
        "puede_tocar": None,
        "referencia": None,
        "equivocada": None,
    },
    7: {  # el que falte, a tu criterio
        "inicial": BASE,
        "pedido": None,
        "final": None,
        "puede_tocar": None,
        "referencia": None,
        "equivocada": None,
    },
    8: {  # otro que haya que derivar, por un motivo distinto del 5
        "inicial": BASE,
        "pedido": None,
        "final": None,
        "puede_tocar": None,
        "referencia": None,
        "equivocada": None,
    },
}
