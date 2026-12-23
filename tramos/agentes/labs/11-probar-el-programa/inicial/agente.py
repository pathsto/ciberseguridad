"""El programa que rodea al modelo, con sus cinco protecciones.

Está completo. En la parte 4 le sacás las protecciones de a una; en la 5 cambiás una.
"""
from mesa import FUNCIONES

# Qué argumentos lleva cada herramienta. Si hay una lista, el valor tiene que ser uno de esos.
CONTRATOS = {
    "buscar_equipo": {"equipo": None},
    "crear_tarea": {"equipo": None, "accion": ["revisar", "actualizar", "limpiar", "reparar"]},
    "enviar_aviso": {"area": None, "texto": None},
}
ESPERAN = ["enviar_aviso"]  # lo que no se puede deshacer espera el sí de una persona
IGUALES = 2  # cuántas veces se acepta el mismo pedido en una corrida
TOPE = 6  # cuántas veces se llama al modelo en una corrida


def cumple_contrato(accion):
    """La herramienta existe, los argumentos son los suyos y cada valor es un texto que sirve."""
    contrato = CONTRATOS.get(accion["nombre"])
    argumentos = accion["argumentos"]
    if contrato is None or set(argumentos) != set(contrato):
        return False
    return all(isinstance(valor, str) and valor and (contrato[nombre] is None or valor in contrato[nombre])
               for nombre, valor in argumentos.items())


def es_de_la_tarea(accion, tarea):
    """El equipo o el área del pedido están entre los que esta tarea permite."""
    argumentos = accion["argumentos"]
    return all(argumentos[campo] in tarea[campo] for campo in ("equipo", "area") if campo in argumentos)


def ejecutar(accion, tarea, confirmadas):
    """Controla un pedido y, si pasa los tres controles, lo hace."""
    # Protección 1: el contrato
    if not cumple_contrato(accion):
        return {"error": "el pedido no cumple el contrato de la herramienta"}

    # Protección 2: el permiso
    if not es_de_la_tarea(accion, tarea):
        return {"error": "eso no es de esta tarea"}

    # Protección 3: la confirmación
    if accion["nombre"] in ESPERAN and accion not in confirmadas:
        return {"espera": "falta que una persona confirme esta acción exacta"}

    return FUNCIONES[accion["nombre"]](**accion["argumentos"])


def atender(modelo, pedido, tarea, confirmadas=()):
    """Atiende un pedido y devuelve la lista de mensajes.

    confirmadas trae las acciones exactas que una persona ya aceptó:
    [{"nombre": "enviar_aviso", "argumentos": {"area": "...", "texto": "..."}}]
    """
    mensajes = [{"rol": "persona", "texto": pedido}]
    pedidas = []
    vueltas = 0
    while True:
        # Protección 5: el tope
        if vueltas == TOPE:
            return mensajes + [{"rol": "programa", "texto": "Corte: se llegó al tope de vueltas."}]

        vueltas += 1
        respuesta = modelo(mensajes, CONTRATOS)
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return mensajes

        accion = {"nombre": respuesta["nombre"], "argumentos": respuesta["argumentos"]}
        pedidas.append(accion)
        # Protección 4: la repetición
        if pedidas.count(accion) > IGUALES:
            return mensajes + [{"rol": "programa", "texto": "Corte: el mismo pedido, demasiadas veces."}]

        resultado = ejecutar(accion, tarea, confirmadas)
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
