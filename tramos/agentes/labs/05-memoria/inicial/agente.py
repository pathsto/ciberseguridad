"""El programa que rodea al modelo: el harness. No hace falta cambiarlo."""
import os

from memoria import anotar_paso, mensajes_de

TOPE = 10  # si algo sale mal, el programa corta en vez de girar para siempre


def atender(modelo, encargo, herramientas, funciones, cortar_en=None):
    """Atiende un encargo, nuevo o empezado, y devuelve la lista de mensajes."""
    mensajes = mensajes_de(encargo)
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, herramientas)
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return mensajes

        nombre = respuesta["nombre"]
        if nombre in funciones:
            resultado = funciones[nombre](**respuesta["argumentos"])
        else:
            resultado = {"error": f"no existe la herramienta {nombre}"}
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
        print(f"  hecho: {nombre} {resultado}", flush=True)

        anotar_paso(encargo, respuesta, resultado)
        if cortar_en == vuelta + 1:
            print("  -- acá se corta: el programa se cierra de golpe --", flush=True)
            os._exit(1)

    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
