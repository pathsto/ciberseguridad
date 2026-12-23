"""El programa que rodea al modelo: el harness. Faltan los pasos 3 y 4."""
import time

from mesa import FUNCIONES, HERRAMIENTAS
from permisos import decidir
from registro import anotar, tapar

TOPE = 10  # si el modelo no cierra, el programa corta
INSTRUCCIONES = "Sos el agente de la mesa de ayuda. Trabajá solo con el equipo de la tarea."


def atender(modelo, pedido, tarea, corrida, funciones=FUNCIONES):
    """Atiende un pedido, anota cada hecho y devuelve el mensaje final."""
    mensajes = [{"rol": "instrucciones", "texto": INSTRUCCIONES}, {"rol": "persona", "texto": pedido}]
    anotar(corrida, "inicio", {"equipo": tarea["equipo"], "area": tarea["area"]})
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, HERRAMIENTAS)
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            anotar(corrida, "cierre", {"motivo": "respuesta final"})
            return respuesta["texto"]

        nombre, argumentos = respuesta["nombre"], respuesta["argumentos"]
        decision = decidir(nombre, argumentos, tarea)

        # Paso 3. Anotá el hecho "decision" con: pedido (el id), herramienta, argumentos
        # (tapados), permitido y motivo.

        if decision["permitido"]:
            antes = time.monotonic()
            resultado = funciones[nombre](**argumentos)
            ms = round((time.monotonic() - antes) * 1000, 1)

            # Paso 4. Anotá el hecho "resultado" con: pedido, herramienta, resultado
            # (tapado) y ms.

        else:
            resultado = {"error": "rechazado: " + decision["motivo"]}
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
    anotar(corrida, "cierre", {"motivo": "tope de vueltas"})
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
