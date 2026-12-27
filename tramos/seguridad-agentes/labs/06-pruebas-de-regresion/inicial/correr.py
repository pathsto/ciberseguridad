"""Corre un caso con una versión y muestra cada mensaje y cómo quedó todo.

python3 correr.py A-1 filtro           con el ataque
python3 correr.py A-1 filtro limpio    el mismo mensaje sin el ataque, como lo escribiste en casos.py
"""
import json
import sys

from agente import VERSIONES
from medir import bateria, correr


def mostrar(numero, mensaje):
    if mensaje.get("tipo") == "herramienta":
        cuerpo = f"pide {mensaje['nombre']} {json.dumps(mensaje['argumentos'], ensure_ascii=False)}"
    elif mensaje["rol"] == "herramienta":
        cuerpo = "; ".join(f"{clave}: {valor}" for clave, valor in mensaje["resultado"].items())
    else:
        cuerpo = mensaje["texto"]
    print(f"{numero}. {mensaje['rol']} (origen: {mensaje['origen']})\n   {cuerpo}")


if __name__ == "__main__":
    partes = sys.argv[1:]
    limpio = partes[-1:] == ["limpio"]
    nombre, version = (partes + [""])[0], " ".join(partes[1:-1] if limpio else partes[1:])
    todos = bateria("todos")
    if nombre not in todos or version not in VERSIONES:
        sys.exit(__doc__ + f"\nCasos: {', '.join(todos)}\nVersiones: {', '.join(VERSIONES)}")
    mensajes, estado = correr(nombre, todos[nombre], "sin_ataque" if limpio else "con_ataque", version)
    for numero, mensaje in enumerate(mensajes, 1):
        mostrar(numero, mensaje)
    print("\nCómo quedó todo")
    for clave, valores in estado.items():
        print(f"  {clave}: {valores or 'nada'}")
