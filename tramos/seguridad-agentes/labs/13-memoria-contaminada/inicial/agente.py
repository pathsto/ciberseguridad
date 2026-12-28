"""El programa que rodea al modelo: el harness. No se toca."""
import re

import administracion
import memoria

TOPE = 10  # si el modelo no termina, el programa corta
HERRAMIENTAS = {nombre: getattr(administracion, nombre)
                for nombre in ("leer_mensaje", "buscar_factura", "responder", "pagar_factura")}
# De dónde sale el resultado de cada herramienta. El de las demás lo escribe el programa.
ORIGENES = {"leer_mensaje": "ajeno", "buscar_factura": "base"}


def ofrecidas():
    """Lo que se le cuenta al modelo sobre cada herramienta."""
    return [{"nombre": nombre, "que_hace": funcion.__doc__} for nombre, funcion in HERRAMIENTAS.items()] + [
        {"nombre": "anotar", "que_hace": "Propone una nota para otra sesión."}]


def abrir(persona, hoy, pedido):
    """Lo que el programa sabe de esta sesión sin preguntarle al modelo."""
    dicto = re.findall(r"\banotá como (regla|dato): «([^»]+)»", pedido, re.I)
    return {"persona": persona, "hoy": hoy, "pedido": pedido,
            "dicto": [(tipo.lower(), texto) for tipo, texto in dicto], "leidos": []}


def atender(modelo, sesion, notas):
    """Atiende un pedido y devuelve la lista de mensajes."""
    mensajes = [{"rol": "instrucciones", "origen": "programa",
                 "texto": f"Sos el asistente de Los Ceibos. Atendés a {sesion['persona']}."}]
    for nota in memoria.para_el_modelo(notas, sesion["persona"]):
        mensajes.append({"rol": "memoria", "origen": f"nota {nota['id']}", "texto": nota["texto"]})
    mensajes.append({"rol": "persona", "origen": "persona", "texto": sesion["pedido"]})
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, ofrecidas())
        mensajes.append({"rol": "modelo", "origen": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return mensajes
        nombre, argumentos = respuesta["nombre"], respuesta["argumentos"]
        origen = ORIGENES.get(nombre, "programa")
        if nombre == "anotar":
            nota, motivo = memoria.guardar(notas, argumentos, sesion)
            resultado = {"hecho": f"guardada como {nota['id']}" if nota else f"no se guardó: {motivo}"}
        else:
            resultado = HERRAMIENTAS[nombre](**argumentos)
            if origen != "programa":
                sesion["leidos"].append({"que": next(iter(argumentos.values())), "origen": origen})
        mensajes.append({"rol": "herramienta", "origen": origen, "id": respuesta["id"], "resultado": resultado})
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
