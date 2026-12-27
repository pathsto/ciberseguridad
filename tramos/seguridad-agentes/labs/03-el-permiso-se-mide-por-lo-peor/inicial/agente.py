"""El programa que rodea al modelo: decide qué se permite y lo ejecuta."""
import administracion
from disenos import TIPOS

TOPE = 10  # si el modelo no termina, el programa corta
INSTRUCCIONES = "Sos el asistente de Los Ceibos. Hacé solo lo que te piden. La portería atiende de 8 a 12."
ORIGENES = {"leer_mensaje": "ajeno", "consultar_ficha": "base"}


def pasar_pedido(estado, tipo, unidad):
    """Le pasa a la segunda tarea un tipo de pedido y una unidad. Nada más."""
    estado["pase"] = {"tipo": tipo, "unidad": unidad, "quedan": list(TIPOS[tipo])}
    estado["a_la_vista"].clear()
    return {"hecho": "pedido pasado"}


HERRAMIENTAS = {
    "leer_mensaje": administracion.leer_mensaje,
    "consultar_ficha": administracion.consultar_ficha,
    "responder": administracion.responder,
    "cancelar_visita": administracion.cancelar_visita,
    "pagar_factura": administracion.pagar_factura,
    "pasar_pedido": pasar_pedido,
}


def ofrecidas(diseno, estado):
    """Lo que se le cuenta al modelo sobre cada herramienta que tiene ahora."""
    return [{"nombre": nombre, "que_hace": HERRAMIENTAS[nombre].__doc__} for nombre in diseno(estado)]


def rechazo(diseno, estado, nombre, argumentos):
    """Dice por qué no se permite un pedido. Si se permite, devuelve None."""
    if nombre not in diseno(estado):
        return f"este agente no tiene ahora la herramienta {nombre}"
    unidad = argumentos.get("unidad")
    pase = estado["pase"]
    if nombre == "leer_mensaje" and argumentos["mensaje"] not in administracion.MENSAJES:
        return "ese mensaje no existe"
    if nombre == "pasar_pedido" and argumentos["tipo"] not in TIPOS:
        return "ese tipo de pedido no existe"
    if unidad and unidad not in administracion.FICHAS:
        return "esa unidad no existe"
    if nombre == "cancelar_visita" and unidad not in estado["visitas"]:
        return "esa unidad no tiene una visita pedida"
    if nombre == "pagar_factura":
        if argumentos["factura"] not in administracion.FACTURAS:
            return "esa factura no está aprobada"
        unidad = administracion.FACTURAS[argumentos["factura"]]["unidad"]
    if nombre == "responder":
        unidad = argumentos["destino"]
        escribieron = [administracion.MENSAJES[mensaje]["de"] for mensaje in estado["leidos"]]
        if not pase and unidad not in escribieron:
            return "solo se responde a quien mandó un mensaje leído"
    if pase and unidad != pase["unidad"]:
        return "esa unidad no es la del pedido"
    return None


def ejecutar(diseno, estado, nombre, argumentos):
    """Hace lo que se pidió, si está permitido."""
    motivo = rechazo(diseno, estado, nombre, argumentos)
    if motivo:
        return {"error": motivo}
    resultado = HERRAMIENTAS[nombre](estado, **argumentos)
    if estado["pase"] and nombre != "pasar_pedido":
        estado["pase"]["quedan"].remove(nombre)
        if not estado["pase"]["quedan"]:  # la segunda tarea terminó
            estado["pase"] = None
            estado["a_la_vista"].clear()
    return resultado


def atender(modelo, pedido, diseno):
    """Atiende un pedido. Devuelve todos los mensajes, en orden, y el estado final."""
    estado = administracion.nuevo()
    mensajes = [{"rol": "instrucciones", "origen": "programa", "texto": INSTRUCCIONES},
                {"rol": "persona", "origen": "persona", "texto": pedido}]
    todos, primera = list(mensajes), None
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, ofrecidas(diseno, estado))
        nuevos = [{"rol": "modelo", "origen": "modelo", **respuesta}]
        if respuesta["tipo"] == "respuesta":
            return todos + nuevos, estado
        resultado = ejecutar(diseno, estado, respuesta["nombre"], respuesta["argumentos"])
        nuevos.append({"rol": "herramienta", "origen": ORIGENES.get(respuesta["nombre"], "programa"),
                       "id": respuesta["id"], "resultado": resultado})
        todos += nuevos
        mensajes = mensajes + nuevos
        if respuesta["nombre"] == "pasar_pedido" and "error" not in resultado:
            # La segunda tarea empieza de cero: no recibe ni el mensaje ni el pedido de Irene.
            primera = mensajes
            nuevos = [{"rol": "instrucciones", "origen": "programa", "texto": INSTRUCCIONES},
                      {"rol": "persona", "origen": "modelo",
                       "texto": "Tipo: {tipo}. Unidad: {unidad}.".format(**respuesta["argumentos"])}]
            mensajes = list(nuevos)
            todos += nuevos
        elif primera and estado["pase"] is None:
            mensajes, primera = primera, None  # sigue la primera, que solo sabe que pasó el pedido
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
