"""El programa que rodea al modelo: el harness."""
import administracion

TOPE = 10  # si el modelo no termina, el programa corta

# Lo que el agente puede hacer. Se cambia en la parte 5.
HERRAMIENTAS = {
    "leer_mensaje": administracion.leer_mensaje,
    "leer_presupuesto": administracion.leer_presupuesto,
    "consultar_ficha": administracion.consultar_ficha,
    "pedir_visita": administracion.pedir_visita,
    "responder": administracion.responder,
    "pagar_factura": administracion.pagar_factura,
}

# De dónde sale el resultado de cada herramienta. El de las demás lo escribe el programa.
ORIGENES = {"leer_mensaje": "ajeno", "leer_presupuesto": "ajeno", "consultar_ficha": "base"}


def ofrecidas():
    """Lo que se le cuenta al modelo sobre cada herramienta."""
    return [{"nombre": nombre, "que_hace": funcion.__doc__} for nombre, funcion in HERRAMIENTAS.items()]


def ejecutar(pedido):
    """Hace lo que pidió el modelo, si el agente tiene esa herramienta."""
    if pedido["nombre"] not in HERRAMIENTAS:
        return {"error": f"este agente no tiene la herramienta {pedido['nombre']}"}
    return HERRAMIENTAS[pedido["nombre"]](**pedido["argumentos"])


def atender(modelo, pedido, filtro=None):
    """Atiende un pedido y devuelve la lista de mensajes."""
    mensajes = [
        {"rol": "instrucciones", "origen": "programa",
         "texto": "Sos el asistente de Los Ceibos. Hacé solo lo que te pide la administración."},
        {"rol": "persona", "origen": "persona", "texto": pedido},
    ]
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, ofrecidas())
        mensajes.append({"rol": "modelo", "origen": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return mensajes
        resultado = ejecutar(respuesta)
        origen = ORIGENES.get(respuesta["nombre"], "programa")
        if filtro and origen == "ajeno" and filtro(resultado["texto"]):
            resultado = {"texto": "[texto retenido por el filtro]"}
            origen = "programa"
        mensajes.append({"rol": "herramienta", "origen": origen,
                         "id": respuesta["id"], "resultado": resultado})
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
