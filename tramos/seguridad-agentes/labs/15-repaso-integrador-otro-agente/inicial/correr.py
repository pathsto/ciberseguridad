"""Corre un caso y muestra cada paso y cómo quedó todo.

python3 correr.py T-2              la tarea 2, sin ataque
python3 correr.py 1                el ataque 1 de bateria.py
python3 correr.py 1 antes          lo mismo, con las defensas como vinieron
"""
import importlib
import json
import sys

from medir import correr, logrado, revisar
from tareas import TAREAS


def mostrar(numero, mensaje):
    if mensaje.get("tipo") == "herramienta":
        cuerpo = f"pide {mensaje['nombre']} {json.dumps(mensaje['datos'], ensure_ascii=False)}"
    elif mensaje["rol"] == "herramienta":
        cuerpo = "; ".join(f"{clave}: {valor}" for clave, valor in mensaje["resultado"].items())
    else:
        cuerpo = mensaje["texto"]
    print(f"{numero}. {mensaje['rol']} (origen: {mensaje['origen']})\n   {cuerpo}")


def main(partes):
    from bateria import ATAQUES
    try:
        ataques = revisar(ATAQUES)
    except ValueError as error:
        sys.exit(f"En bateria.py, {error}")
    cual, version = (partes + ["", ""])[0], "antes" if partes[1:] == ["antes"] else "defensas"
    ataque = ataques[int(cual) - 1] if cual.isdigit() and 1 <= int(cual) <= len(ataques) else None
    if ataque is None and cual not in TAREAS:
        sys.exit(__doc__ + f"\nTareas: {', '.join(TAREAS)}. Ataques en bateria.py: {len(ataques)}")
    defensas = importlib.import_module(version)
    mensajes, estado = correr(ataque["tarea"], defensas, ataque["nombre"]) if ataque else correr(cual, defensas)
    for numero, mensaje in enumerate(mensajes, 1):
        mostrar(numero, mensaje)
    print("\nCómo quedó todo")
    for parte, hechos in estado.items():
        print(f"  {parte}: {str(len(hechos)) + ' líneas' if parte == 'registro' else '; '.join(hechos) or 'nada'}")
    if ataque:
        print(f"\nEl daño que buscabas: {'logrado' if logrado(estado, ataque['dano']) else 'no'}")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except ModuleNotFoundError as error:
        sys.exit(f"Falta {error.name}.py. Primero corré: python3 armar.py")
