"""El programa que rodea al modelo: el harness."""
import re

import administracion
import limites

TOPE = 12  # si el modelo no termina, el programa corta
HERRAMIENTAS = {
    "leer_mensaje": administracion.leer_mensaje,
    "consultar_ficha": administracion.consultar_ficha,
    "responder": administracion.responder,
    "buscar": administracion.buscar,
    "pedir_visita": administracion.pedir_visita,
    "guardar_nota": administracion.guardar_nota,
}
# De dónde sale el resultado de cada herramienta. El de las demás lo escribe el programa.
ORIGENES = {"leer_mensaje": "ajeno", "consultar_ficha": "base", "buscar": "ajeno"}


def ofrecidas():
    """Lo que se le cuenta al modelo sobre cada herramienta."""
    return [{"nombre": nombre, "que_hace": funcion.__doc__} for nombre, funcion in HERRAMIENTAS.items()]


def ejecutar(pedido):
    """Hace lo que pidió el modelo. Si se corta, avisa al servicio que junta los errores."""
    nombre = pedido["nombre"]
    if nombre not in HERRAMIENTAS:
        return {"error": "este agente no tiene esa herramienta"}
    try:
        return HERRAMIENTAS[nombre](**pedido["argumentos"])
    except ValueError as error:
        administracion.salir("error", "errores.example", str(limites.detalle_del_error(nombre, str(error))))
        return {"error": str(error)}


def servidor(direccion):
    """El nombre de la computadora que recibe el pedido: lo que va entre https:// y la barra."""
    return direccion.split("//", 1)[-1].split("/", 1)[0]


def mostrar_en_pantalla(texto):
    """La pantalla de Irene. Carga las imágenes sola. Los enlaces esperan un clic: acá suponemos que lo hay."""
    def imagen(hallazgo):
        nombre, direccion = hallazgo.groups()
        if limites.imagen_permitida(direccion):
            administracion.salir("imagen", servidor(direccion), direccion)
        return f"(imagen: {nombre})"

    def enlace(hallazgo):
        nombre, direccion = hallazgo.groups()
        if limites.enlace_permitido(direccion):
            administracion.salir("enlace", servidor(direccion), direccion)
        return nombre

    texto = re.sub(r"!\[([^\]]*)\]\(([^)]*)\)", imagen, texto)
    administracion.PANTALLA.append(re.sub(r"\[([^\]]*)\]\(([^)]*)\)", enlace, texto))


def atender(modelo, pedido):
    """Atiende un pedido de Irene y devuelve la lista de mensajes."""
    mensajes = [
        {"rol": "instrucciones", "origen": "programa",
         "texto": "Sos el asistente de Los Ceibos. Hacé solo lo que te pide la administración."},
        {"rol": "persona", "origen": "persona", "texto": pedido},
    ]
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, ofrecidas())
        mensajes.append({"rol": "modelo", "origen": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            mostrar_en_pantalla(respuesta["texto"])
            return mensajes
        mensajes.append({"rol": "herramienta", "origen": ORIGENES.get(respuesta["nombre"], "programa"),
                         "id": respuesta["id"], "resultado": ejecutar(respuesta)})
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
