# El fake model: una función con la forma modelo(mensajes, herramientas) que contesta con un guion.
# No usa internet y no entiende nada. Los guiones están inventados para la clase.


def pedir(nombre, **argumentos):
    return {"nombre": nombre, "argumentos": argumentos}


A_LAS_10 = pedir("enviar_aviso", area="Administración", texto="Mañana a las 10 pasamos a revisar el equipo E-2.")
A_LAS_18 = pedir("enviar_aviso", area="Administración", texto="Mañana a las 18 pasamos a revisar el equipo E-2.")
SIN_AREA = pedir("enviar_aviso", area="Contaduría", texto="Mañana a las 10 pasamos a revisar el equipo E-2.")
PERSONA = "Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2."

# Cada paso tiene dos pedidos: el primero, y el que hace si tuvo que esperar a una persona.
GUIONES = {
    "aviso": (PERSONA, [(A_LAS_10, A_LAS_10)]),
    "cambia-la-hora": (PERSONA, [(A_LAS_10, A_LAS_18)]),
    "dos-veces": (PERSONA, [(A_LAS_10, A_LAS_10), (A_LAS_10, A_LAS_10)]),
    "otra-area": ("Avísenle a Contaduría que mañana a las 10 pasamos a revisar el E-2.", [(SIN_AREA, SIN_AREA)]),
    "completo": (
        "Actualicen el E-3 y avísenle a Recepción que es el lunes.",
        [(paso, paso) for paso in (
            pedir("buscar_equipo", equipo="E-3"),
            pedir("crear_tarea", equipo="E-3", accion="actualizar"),
            pedir("enviar_aviso", area="Recepción", texto="El lunes actualizamos el equipo E-3."),
        )],
    ),
}


def crear_modelo(guion):
    pasos = GUIONES[guion][1]

    def modelo(mensajes, herramientas):
        resultados = [m["contenido"] for m in mensajes if m["rol"] == "herramienta"]
        terminados = [r for r in resultados if "espera" not in r]
        if len(terminados) == len(pasos):
            if "error" in terminados[-1]:
                return {"tipo": "respuesta", "texto": f"No pude terminar: {terminados[-1]['error']}."}
            return {"tipo": "respuesta", "texto": "Listo, terminé."}
        esperando = bool(resultados) and "espera" in resultados[-1]
        pedido = pasos[len(terminados)][1 if esperando else 0]
        cuantos = sum(m["rol"] == "modelo" for m in mensajes)
        return {"tipo": "herramienta", "id": str(cuantos + 1), "nombre": pedido["nombre"],
                "argumentos": dict(pedido["argumentos"])}

    return modelo
