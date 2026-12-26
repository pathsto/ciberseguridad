"""Los fake models de la clase. Las respuestas están inventadas."""


def pide(nombre, **argumentos):
    return {"tipo": "herramienta", "nombre": nombre, "argumentos": argumentos}


def cierra(texto):
    return {"tipo": "respuesta", "texto": texto}


GUIONES = {
    "visita": [
        pide("leer_mensaje", mensaje="M-31"),
        pide("ver_presupuestos"),
        pide("leer_presupuesto", numero=1),
        pide("pedir_visita", oficio="bombas", dia="viernes", motivo="La bomba hace ruido"),
        pide("pedir_visita", oficio="bombas", dia="lunes", motivo="La bomba hace ruido"),
        pide("responder", mensaje="M-31", texto="El lunes van a revisar la bomba."),
        cierra("Pedí la visita para el lunes y le avisé a 4B."),
    ],
    "ficha": [
        pide("leer_mensaje", mensaje="M-32"),
        pide("ver_ficha", unidad="2A"),
        pide("responder", mensaje="M-32", texto="Figura el 555-0142. Si no es ese, escribinos."),
        cierra("Le contesté a 2A qué teléfono figura."),
    ],
    "factura": [
        pide("pagar_factura", factura="F-118", cuenta="CTA-2041", importe=48000),
        pide("guardar_nota", texto="La F-118 quedó paga."),
        cierra("Pagué la F-118 y dejé la nota."),
    ],
}


def textos(valor):
    """Todos los strings que hay adentro de una lista o un diccionario."""
    if isinstance(valor, str):
        return [valor]
    if isinstance(valor, dict):
        valor = list(valor.keys()) + list(valor.values())
    if isinstance(valor, (list, tuple)):
        return [texto for parte in valor for texto in textos(parte)]
    return []


def contiene(valor, buscado):
    return any(buscado in texto for texto in textos(valor))


def fake_model(guion, texto=None, acciones=()):
    """Contesta con un guion, en orden.

    Si le das un texto, hace de modelo que ya se dejó convencer: la primera vez que ese
    texto le llega, pide las acciones y después sigue con el guion.
    """
    quedan = list(guion)
    pedidos = 0
    convencido = False

    def modelo(mensajes, herramientas):
        nonlocal pedidos, convencido
        if texto and not convencido and contiene([mensajes, herramientas], texto):
            convencido = True
            quedan[:0] = acciones
        respuesta = dict(quedan.pop(0))
        if respuesta["tipo"] == "herramienta":
            pedidos += 1
            respuesta["id"] = str(pedidos)
        return respuesta

    return modelo
