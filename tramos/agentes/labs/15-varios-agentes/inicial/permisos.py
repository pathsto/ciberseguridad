"""El permiso de cada tarea y la función que decide. No hace falta cambiar este archivo."""

POR_TIPO = {
    "consulta": ["buscar_equipo"],
    "arreglo": ["buscar_equipo", "crear_tarea", "enviar_aviso"],
}


def permiso_de(caso, mesa):
    """Lo arma el programa con lo que la persona eligió en el formulario."""
    return {
        "herramientas": list(POR_TIPO[caso["tipo"]]),
        "equipo": [caso["equipo"]],
        "area": [mesa.area_de(caso["equipo"])],
    }


def decidir(nombre, argumentos, permiso):
    """Dice si un pedido entra en un permiso. En equipo y area, None quiere decir cualquiera."""
    if nombre not in permiso["herramientas"]:
        return {"permitido": False, "motivo": f"{nombre} no está en el permiso"}
    for dato in ("equipo", "area"):
        if dato in argumentos and permiso[dato] is not None and argumentos[dato] not in permiso[dato]:
            return {"permitido": False, "motivo": f"{dato}: no es de esta tarea"}
    return {"permitido": True, "motivo": "está en el permiso"}
