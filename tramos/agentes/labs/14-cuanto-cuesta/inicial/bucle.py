"""Un agente con un fake model, para ver qué se manda en cada llamada. No se toca.

El modelo contesta con respuestas ya escritas. Los tamaños también son inventados:
cada mensaje ocupa siempre lo mismo, para que la cuenta se pueda hacer a mano.
"""
COMIENZO = 600   # instrucciones, lista de herramientas y pedido de la persona
RESPUESTA = 50   # lo que escribe el modelo en cada vuelta
RESULTADO = 150  # lo que contesta la herramienta


def buscar_equipo(equipo):
    return {"equipo": equipo, "estado": "al día"}


def fake_model(equipos):
    """Pide un equipo por vuelta y, cuando los vio todos, contesta."""
    def modelo(mensajes, herramientas):
        vistos = sum(1 for m in mensajes if m["rol"] == "herramienta")
        if vistos < len(equipos):
            return {"tipo": "herramienta", "id": str(vistos + 1), "nombre": "buscar_equipo",
                    "argumentos": {"equipo": equipos[vistos]}}
        return {"tipo": "respuesta", "texto": "Todos están al día."}
    return modelo


def correr(vueltas, nombre="grande"):
    """Corre una tarea de esas vueltas y devuelve la lista de llamadas."""
    herramientas = {"buscar_equipo": buscar_equipo}
    equipos = [f"E-{n}" for n in range(1, vueltas)]
    modelo = fake_model(equipos)
    mensajes = [{"rol": "persona", "texto": "¿Cómo están " + ", ".join(equipos) + "?", "tokens": COMIENZO}]
    llamadas = []
    while True:
        # El modelo recibe toda la lista, cada vez.
        entrada = sum(m["tokens"] for m in mensajes)
        pedido = modelo(mensajes, herramientas)
        llamadas.append([nombre, entrada, RESPUESTA])
        if pedido["tipo"] == "respuesta":
            return llamadas
        resultado = herramientas[pedido["nombre"]](**pedido["argumentos"])
        mensajes.append({"rol": "modelo", "pedido": pedido, "tokens": RESPUESTA})
        mensajes.append({"rol": "herramienta", "resultado": resultado, "tokens": RESULTADO})
