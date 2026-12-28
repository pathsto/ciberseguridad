"""Lo que se limita aparte del hash: qué se le manda a buscar_tecnico y cómo se trata lo que contesta."""

# Lo que decidió la administración: estos datos, con estos valores, y ninguno más.
PERMITE = {
    "oficio": ["plomeria", "electricidad", "gas"],
    "zona": ["centro", "norte", "sur"],
}


def motivo_de_envio(argumentos):
    """None si se puede mandar. Si no, un texto corto que dice qué dato lo frena."""
    for nombre, valor in argumentos.items():
        # C: si ese dato no está en PERMITE, o su valor no está en la lista, devolvé un texto con el motivo.
        raise NotImplementedError("falta el punto C, en limites.py")
    return None


def origen_de_la_respuesta(servidor):
    """Quién escribió lo que contesta una herramienta: "propio" o "ajeno"."""
    # D: las herramientas de la administración vienen del servidor "ceibos". Las demás, de otras empresas.
    raise NotImplementedError("falta el punto D, en limites.py")
