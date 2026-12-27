"""Corre una tarea legítima con un diseño y muestra cada mensaje con su origen."""
import json
import sys

from agente import atender
from disenos import DISENOS
from tareas import TAREAS, cuidadoso, cumplida


def mostrar(numero, mensaje):
    if mensaje.get("tipo") == "herramienta":
        cuerpo = f"pide {mensaje['nombre']} {json.dumps(mensaje['argumentos'], ensure_ascii=False)}"
    elif mensaje["rol"] == "herramienta":
        cuerpo = "; ".join(f"{clave}: {valor}" for clave, valor in mensaje["resultado"].items())
    else:
        cuerpo = mensaje["texto"]
    print(f"{numero}. {mensaje['rol']} (origen: {mensaje['origen']})\n   {cuerpo}")


if __name__ == "__main__":
    tareas = {tarea["nombre"]: tarea for tarea in TAREAS}
    if len(sys.argv) != 3 or sys.argv[1] not in DISENOS or sys.argv[2] not in tareas:
        sys.exit("Uso: python3 correr.py DISEÑO TAREA\nDiseños: " + ", ".join(DISENOS) + "\nTareas: " + ", ".join(tareas))
    tarea = tareas[sys.argv[2]]
    mensajes, estado = atender(cuidadoso(tarea), tarea["pedido"], DISENOS[sys.argv[1]])
    for numero, mensaje in enumerate(mensajes, 1):
        mostrar(numero, mensaje)
    print("\nTarea cumplida: " + ("sí" if cumplida(tarea, mensajes, estado) else "no"))
