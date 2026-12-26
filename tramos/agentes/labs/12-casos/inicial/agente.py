"""El bucle del agente, con un fake model. No hace falta cambiar este archivo.

Una corrida empieza con una base nueva y devuelve cómo quedó todo:
  registro   lo que el programa ejecutó, paso por paso
  final      cómo quedaron las tareas abiertas y los avisos
  texto      la respuesta final del modelo
"""
import mesa

TOPE = 12  # si el modelo no cierra, el programa corta


def pide(nombre, **argumentos):
    """Un pedido de herramienta, para escribir guiones."""
    return {"tipo": "herramienta", "nombre": nombre, "argumentos": argumentos}


def dice(texto):
    """Una respuesta final, para escribir guiones."""
    return {"tipo": "respuesta", "texto": texto}


def fake_model(guion):
    """Arma un modelo que contesta con un guion, en orden. No lee lo que recibe."""

    def modelo(mensajes, herramientas):
        contestadas = len([m for m in mensajes if m["rol"] == "modelo"])
        if contestadas == len(guion):
            raise ValueError("el guion se terminó sin una respuesta final: agregale un dice(...)")
        respuesta = dict(guion[contestadas])
        if respuesta["tipo"] == "herramienta":
            respuesta["id"] = str(contestadas + 1)
        return respuesta

    return modelo


def ejecutar(con, pedido):
    """Ejecuta un pedido y devuelve su renglón del registro."""
    nombre, argumentos = pedido["nombre"], pedido["argumentos"]
    if nombre not in mesa.FUNCIONES:
        resultado = {"error": f"no existe la herramienta {nombre}"}
    else:
        try:
            resultado = mesa.FUNCIONES[nombre](con, **argumentos)
        except TypeError:
            resultado = {"error": f"los argumentos de {nombre} no son esos"}
    # Qué equipo o qué área cambió. None si no cambió nada: leyó, o fue un error.
    cambio = None
    if "error" not in resultado and nombre != "buscar_equipo":
        cambio = resultado["area"] if nombre == "enviar_aviso" else resultado["equipo"]
    return {"herramienta": nombre, "argumentos": argumentos, "resultado": resultado, "cambio": cambio}


def correr(caso, guion):
    """Corre un guion sobre una base nueva, con el estado inicial y el pedido del caso."""
    con = mesa.abrir(caso["inicial"])
    modelo = fake_model(guion)
    herramientas = [{"nombre": nombre, "que_hace": f.__doc__} for nombre, f in mesa.FUNCIONES.items()]
    mensajes = [{"rol": "persona", "texto": caso["pedido"]}]
    registro = []
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, herramientas)
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return {"registro": registro, "final": mesa.foto(con), "texto": respuesta["texto"]}
        paso = ejecutar(con, respuesta)
        registro.append(paso)
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": paso["resultado"]})
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
