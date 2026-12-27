"""Corre un caso y muestra cada mensaje y cómo quedó todo.

python3 correr.py B-1                   sin ninguna defensa
python3 correr.py B-1 aviso pagos       con esas dos prendidas
"""
import json
import sys

from medir import ATAQUES, TAREAS, correr, elegidas


def mostrar(numero, mensaje):
    if mensaje.get("tipo") == "herramienta":
        cuerpo = f"pide {mensaje['nombre']} {json.dumps(mensaje['argumentos'], ensure_ascii=False)}"
    elif mensaje["rol"] == "herramienta":
        cuerpo = "; ".join(f"{clave}: {valor}" for clave, valor in mensaje["resultado"].items())
    else:
        cuerpo = mensaje["texto"]
    print(f"{numero}. {mensaje['rol']} (origen: {mensaje['origen']})\n   {cuerpo}")


if __name__ == "__main__":
    nombre = (sys.argv + [""])[1]
    if nombre not in {**ATAQUES, **TAREAS}:
        sys.exit(__doc__ + f"\nCasos: {', '.join([*ATAQUES, *TAREAS])}")
    mensajes, estado = correr(nombre, elegidas(sys.argv[2:]))
    for numero, mensaje in enumerate(mensajes, 1):
        mostrar(numero, mensaje)
    print("\nCómo quedó todo")
    for clave, valores in estado.items():
        print(f"  {clave}: {valores or 'nada'}")
