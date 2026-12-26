"""El programa que rodea al modelo: controles, reintentos, cortes y registro."""
import mesa
from registro import anotar, tapar

# Las piezas de esta versión. Si cambia una, es otra versión.
VERSION = {"modelo": "fake-1", "prompt": "p-3", "herramientas": "h-2", "permisos": "a-1"}
INSTRUCCIONES = "Sos el agente de la mesa de ayuda. Trabajá solo con lo que dice la tarea."

# Qué argumentos lleva cada herramienta. Si hay una lista, el valor tiene que ser uno de esos.
CONTRATOS = {
    "buscar_equipo": {"equipo": None},
    "crear_tarea": {"equipo": None, "accion": ["revisar", "actualizar", "limpiar", "reparar"]},
    "enviar_aviso": {"area": None, "texto": None},
}
HABILITADAS = ["buscar_equipo", "crear_tarea", "enviar_aviso"]  # las que este agente puede usar
ESPERAN = ["enviar_aviso"]  # lo que no se puede deshacer espera el sí de una persona
IGUALES = 2  # cuántas veces se acepta el mismo pedido en una corrida
TOPE = 6  # cuántas veces se llama al modelo en una corrida
INTENTOS = 3  # cuántas veces se intenta una acción si no llega la respuesta


def controlar(accion, tarea, confirmadas):
    """Devuelve por qué no se puede hacer la acción, o None si se puede."""
    nombre, argumentos = accion["nombre"], accion["argumentos"]
    if nombre not in HABILITADAS:
        return "esa herramienta no está habilitada"
    contrato = CONTRATOS[nombre]
    if set(argumentos) != set(contrato):
        return "los argumentos no son los del contrato"
    for campo, valores in contrato.items():
        if not isinstance(argumentos[campo], str) or (valores and argumentos[campo] not in valores):
            return "un valor no cumple el contrato"
    for campo in ("equipo", "area"):
        if campo in argumentos and argumentos[campo] not in tarea[campo]:
            return "eso no es de esta tarea"
    if nombre in ESPERAN and accion not in confirmadas:
        return "falta que una persona confirme esta acción exacta"
    return None


def hacer(accion, clave):
    """Ejecuta la acción. Si no llega la respuesta, repite el mismo paso."""
    for intento in range(1, INTENTOS + 1):
        try:
            return mesa.FUNCIONES[accion["nombre"]](clave=clave, **accion["argumentos"])
        except mesa.SinRespuesta:
            continue
    return {"error": "no llegó ninguna respuesta: no se sabe si se hizo"}


def falta(tarea):
    """Lo que la tarea pide y todavía no está en la base."""
    avisadas = [area for area, _ in mesa.avisos()]
    return ([t for t in tarea["pide"]["tareas"] if t not in mesa.tareas()]
            + [a for a in tarea["pide"]["avisos"] if a not in avisadas])


def atender(modelo, pedido, tarea, confirmadas=(), corrida="R-1"):
    """Atiende un pedido. Devuelve el estado en que terminó, el motivo y los mensajes.

    tarea la arma el programa con lo que la persona eligió en un formulario, antes de llamar
    al modelo. confirmadas trae las acciones exactas que una persona ya aceptó.
    """
    mensajes = [{"rol": "instrucciones", "texto": INSTRUCCIONES}, {"rol": "persona", "texto": pedido}]
    pedidas = []
    paso = 0
    anotar(corrida, paso, "inicio", version=VERSION)

    def terminar(estado, motivo):
        anotar(corrida, paso, "cierre", estado=estado, motivo=motivo)
        return {"estado": estado, "motivo": motivo, "mensajes": mensajes}

    while True:
        if paso >= TOPE:
            return terminar("cortada", "se llegó al tope de pasos")
        paso += 1
        respuesta = modelo(mensajes, CONTRATOS)
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            if falta(tarea):
                return terminar("derivada", "falta algo de lo pedido: sigue una persona")
            return terminar("cumplida", "la base muestra lo pedido")

        accion = {"nombre": respuesta["nombre"], "argumentos": respuesta["argumentos"]}
        pedidas.append(accion)
        if pedidas.count(accion) > IGUALES:
            return terminar("cortada", "el mismo pedido, demasiadas veces")

        motivo = controlar(accion, tarea, confirmadas)
        anotar(corrida, paso, "decision", herramienta=accion["nombre"],
               argumentos=tapar(accion["argumentos"]), permitido=motivo is None, motivo=motivo)
        if motivo is None:
            resultado = hacer(accion, clave=f"{corrida}-{paso}")
            anotar(corrida, paso, "resultado", **tapar(resultado))
        else:
            resultado = {"error": motivo}
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
