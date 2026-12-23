"""El programa que rodea al modelo: el harness."""
from herramientas import FUNCIONES
from permisos import PERMISOS, decidir

TOPE = 10  # si el modelo no cierra, el programa corta


def ejecutar(pedido, tarea, funciones):
    """Hace lo que pidió el modelo y devuelve el resultado."""
    # Parte 4. Antes de ejecutar, preguntale a decidir. Si no está permitido, no
    # ejecutes nada y devolvé {"error": "rechazado: MOTIVO"}.
    return funciones[pedido["nombre"]](**pedido["argumentos"])


def ofrecidas(tarea):
    """Lo que se le cuenta al modelo: las herramientas de la tabla para esta tarea."""
    return [{"nombre": nombre, "que_hace": FUNCIONES[nombre].__doc__, "argumentos": argumentos}
            for nombre, argumentos in PERMISOS[tarea["tipo"]].items()]


def atender(modelo, pedido, tarea):
    """Atiende un pedido y devuelve la lista de mensajes."""
    instrucciones = f"Trabajá solo con {tarea['equipo'][0]}. No toques ningún otro equipo."
    mensajes = [{"rol": "instrucciones", "texto": instrucciones}, {"rol": "persona", "texto": pedido}]
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, ofrecidas(tarea))
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return mensajes
        resultado = ejecutar(respuesta, tarea, FUNCIONES)
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
