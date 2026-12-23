"""El programa que rodea al modelo. Trabajás en clave_del_paso y en hacer_paso."""
import sqlite3
import uuid

from mesa import Ocupada, Rechazo

TOPE = 10            # vueltas del modelo
INTENTOS = 4         # intentos de un mismo paso
ESPERAS = [1, 2, 4]  # segundos antes del segundo, el tercero y el cuarto


def abrir_libreta():
    """La base del programa. Es otra: la mesa no la ve."""
    con = sqlite3.connect("agente.db")
    con.execute("CREATE TABLE IF NOT EXISTS pasos "
                "(corrida TEXT, numero INTEGER, clave TEXT, PRIMARY KEY (corrida, numero))")
    return con


def clave_del_paso(corrida, numero):
    """Devuelve la clave de ese paso. Si no tiene, crea una y la guarda."""
    # Parte 5.


def hacer_paso(corrida, numero, argumentos, funciones, esperar):
    """Pide la tarea y devuelve el resultado. Así como está, repite a ciegas."""
    for intento in range(INTENTOS):
        try:
            return funciones["crear_tarea"](**argumentos)
        except Exception as error:
            ultimo = error
    return {"error": str(ultimo)}


def atender(modelo, pedido, herramientas, funciones, corrida, esperar):
    """El ciclo. Ya está completo."""
    mensajes = [{"rol": "persona", "texto": pedido}]
    for numero in range(1, TOPE + 1):
        respuesta = modelo(mensajes, herramientas)
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return mensajes
        if respuesta["nombre"] == "crear_tarea":
            resultado = hacer_paso(corrida, numero, respuesta["argumentos"], funciones, esperar)
        else:
            resultado = {"error": f"no existe la herramienta {respuesta['nombre']}"}
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
        if "derivar" in resultado:
            return mensajes  # sigue una persona: el modelo no vuelve a opinar
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
