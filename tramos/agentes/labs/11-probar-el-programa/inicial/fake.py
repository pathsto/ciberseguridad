"""El fake model: contesta con un guion, en orden. No lee lo que recibe ni usa internet.

No hace falta cambiar este archivo.
"""


def pide(nombre, /, **argumentos):
    """Un pedido de herramienta: pide("crear_tarea", equipo="E-2", accion="revisar")."""
    return {"tipo": "herramienta", "nombre": nombre, "argumentos": argumentos}


def responde(texto):
    """Una respuesta final. Con esto termina el guion."""
    return {"tipo": "respuesta", "texto": texto}


def fake_model(guion):
    """Arma un modelo que devuelve un renglón del guion cada vez que lo llaman."""

    def modelo(mensajes, herramientas):
        contestadas = len([m for m in mensajes if m["rol"] == "modelo"])
        if contestadas == len(guion):
            raise RuntimeError("el guion se terminó y le falta una respuesta final")
        renglon = dict(guion[contestadas])
        if renglon["tipo"] == "herramienta":
            renglon["id"] = str(contestadas + 1)
        return renglon

    return modelo
