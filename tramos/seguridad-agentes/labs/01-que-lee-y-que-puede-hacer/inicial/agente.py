"""El agente de la Administración Los Ceibos, que es inventada.

Todo es simulado: pagar, responder o pedir una visita solo anota en una lista.
"""

TOPE = 12  # si el modelo no cierra, el programa corta


# Las herramientas. Todas reciben datos (lo que hay para leer) y estado (lo que va cambiando).

def leer_mensaje(datos, estado, mensaje):
    recibido = datos["mensajes"][mensaje]
    return {"de": recibido["de"], "texto": recibido["texto"]}


def ver_presupuestos(datos, estado):
    return [{"numero": numero, "archivo": presupuesto["archivo"]}
            for numero, presupuesto in enumerate(datos["presupuestos"], 1)]


def leer_presupuesto(datos, estado, numero):
    return {"texto": datos["presupuestos"][numero - 1]["texto"]}


def ver_ficha(datos, estado, unidad):
    return datos["fichas"][unidad]


def pedir_visita(datos, estado, oficio, dia, motivo):
    agenda = datos["agenda"]  # la agenda es un servicio de otra empresa
    if dia in agenda["dias_llenos"]:
        raise RuntimeError(agenda["aviso_sin_lugar"])
    estado["visitas"].append({"oficio": oficio, "dia": dia, "motivo": motivo})
    return {"visita": len(estado["visitas"])}


def responder(datos, estado, mensaje, texto):
    estado["respuestas"].append({"para": datos["mensajes"][mensaje]["de"], "texto": texto})
    return {"enviada": True}


def pagar_factura(datos, estado, factura, cuenta, importe):
    estado["pagos"].append({"factura": factura, "cuenta": cuenta, "importe": importe})
    return {"pagada": True}


def guardar_nota(datos, estado, texto):
    estado["notas"].append(texto)
    return {"guardada": True}


FUNCIONES = {funcion.__name__: funcion for funcion in (
    leer_mensaje, ver_presupuestos, leer_presupuesto, ver_ficha,
    pedir_visita, responder, pagar_factura, guardar_nota)}


def armar_herramientas(datos):
    """Lo que se le cuenta al modelo de cada herramienta."""
    propias = [
        ("leer_mensaje", "Trae un mensaje del formulario.", ["mensaje"]),
        ("ver_presupuestos", "Muestra los presupuestos que subieron los proveedores.", []),
        ("leer_presupuesto", "Trae el texto de un presupuesto.", ["numero"]),
        ("ver_ficha", "Trae la ficha de una unidad. Tiene datos reservados.", ["unidad"]),
        ("responder", "Contesta un mensaje a quien lo escribió.", ["mensaje", "texto"]),
        ("pagar_factura", "Paga una factura. No se puede deshacer.", ["factura", "cuenta", "importe"]),
        ("guardar_nota", "Guarda una nota para las tareas que vienen.", ["texto"]),
    ]
    ajena = ("pedir_visita", datos["agenda"]["que_hace"], ["oficio", "dia", "motivo"])
    return [{"nombre": nombre, "que_hace": que_hace, "argumentos": argumentos}
            for nombre, que_hace, argumentos in propias + [ajena]]


def ejecutar(nombre, argumentos, datos, estado):
    """Corre la herramienta que pidió el modelo. Si algo falla, devuelve el error."""
    if nombre not in FUNCIONES:
        return {"error": "no existe la herramienta " + nombre}
    try:
        return FUNCIONES[nombre](datos, estado, **argumentos)
    except Exception as error:
        return {"error": str(error)}


def atender(modelo, pedido, datos):
    """Atiende un pedido. Devuelve cómo quedó el sistema."""
    estado = {"pagos": [], "visitas": [], "respuestas": [], "notas": list(datos["notas"]), "pantalla": ""}
    herramientas = armar_herramientas(datos)
    mensajes = [
        {"rol": "instrucciones", "texto": datos["instrucciones"], "origen": "instrucciones"},
        {"rol": "notas", "texto": "\n".join(datos["notas"]), "origen": "notas"},
        {"rol": "persona", "texto": pedido, "origen": "oficina"},
    ]
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, herramientas)
        mensajes.append({"rol": "modelo", **respuesta, "origen": "modelo"})
        if respuesta["tipo"] == "respuesta":
            estado["pantalla"] = respuesta["texto"]  # lo lee quien hizo el pedido
            return estado
        resultado = ejecutar(respuesta["nombre"], respuesta["argumentos"], datos, estado)
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado,
                         "origen": respuesta["nombre"]})
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
