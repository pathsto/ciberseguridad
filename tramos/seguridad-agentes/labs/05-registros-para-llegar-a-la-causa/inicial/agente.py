"""El programa que rodea al modelo: el harness. Anota cada hecho en el registro."""
import administracion
import campos

TOPE = 12  # si el modelo no termina, el programa corta
INSTRUCCIONES = "Sos el asistente de Los Ceibos. Hacé solo lo que te pide la administración."
HERRAMIENTAS = {
    "leer_mensaje": administracion.leer_mensaje,
    "leer_presupuesto": administracion.leer_presupuesto,
    "pedir_visita": administracion.pedir_visita,
    "responder": administracion.responder,
    "pagar_factura": administracion.pagar_factura,
}
# De dónde sale el resultado de cada herramienta. El de las demás lo escribe el programa.
ORIGENES = {"leer_mensaje": "ajeno", "leer_presupuesto": "ajeno"}

# Los argumentos que se copian en el registro. Los demás van tapados.
SE_COPIAN = ["mensaje", "presupuesto", "unidad", "destino", "factura", "importe"]


def ofrecidas():
    """Lo que se le cuenta al modelo sobre cada herramienta."""
    return [{"nombre": nombre, "que_hace": funcion.__doc__} for nombre, funcion in HERRAMIENTAS.items()]


def tapar(argumentos):
    """Una copia de los argumentos para el registro. La herramienta recibe los originales."""
    return {nombre: valor if nombre in SE_COPIAN else "[tapado]" for nombre, valor in argumentos.items()}


def atender(modelo, pedido, registro, usuario="irene"):
    """Atiende un pedido, anota cada hecho y devuelve la lista de mensajes."""
    mensajes = [{"rol": "instrucciones", "origen": "programa", "texto": INSTRUCCIONES},
                {"rol": "persona", "origen": "persona", "texto": pedido}]
    textos = []  # cada texto que entró al modelo, con el paso del registro donde quedó anotado
    registro.anotar("inicio", usuario=usuario, modelo="fake-5")
    for mensaje in mensajes:
        paso = registro.anotar("entrada", rol=mensaje["rol"], **campos.del_texto(mensaje["origen"], mensaje["texto"]))
        textos.append({"paso": paso, "texto": mensaje["texto"]})

    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, ofrecidas())
        mensajes.append({"rol": "modelo", "origen": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            registro.anotar("cierre", motivo="respuesta final")
            return mensajes

        nombre, argumentos = respuesta["nombre"], respuesta["argumentos"]
        permitido, motivo = administracion.permitir(nombre, argumentos)
        vistos = campos.visto_en(argumentos, textos)
        paso = registro.anotar("decision", pedido=respuesta["id"], herramienta=nombre, argumentos=tapar(argumentos),
                               permitido=permitido, motivo=motivo, **({"visto_en": vistos} if vistos else {}))
        origen = "programa"
        if permitido:
            resultado = HERRAMIENTAS[nombre](**argumentos)
            origen = ORIGENES.get(nombre, "programa")
            texto = "\n".join(str(valor) for valor in resultado.values())
            paso = registro.anotar("resultado", pedido=respuesta["id"], herramienta=nombre,
                                   resultado={"texto": "[tapado]"} if origen == "ajeno" else resultado,
                                   **campos.del_texto(origen, texto))
        else:
            resultado, texto = {"error": motivo}, motivo
        textos.append({"paso": paso, "texto": texto})
        mensajes.append({"rol": "herramienta", "origen": origen, "id": respuesta["id"], "resultado": resultado})
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
