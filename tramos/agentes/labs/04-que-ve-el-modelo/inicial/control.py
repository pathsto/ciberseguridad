"""Cuatro controles sobre un contexto ya armado. No hace falta cambiar este archivo."""
import re

from contar import contar

TAREA = "crear una tarea"
EQUIPO = "E-7"


def como_texto(contexto):
    return "\n".join(str(mensaje) for mensaje in contexto)


def controlar(contexto, tope):
    """Devuelve cuatro pares: qué se controla y si se cumple."""
    pedidos = set()
    sin_pedido = 0
    for mensaje in contexto:
        if mensaje.get("tipo") == "herramienta":
            pedidos.add(mensaje["id"])
        if mensaje["rol"] == "herramienta" and mensaje["id"] not in pedidos:
            sin_pedido = sin_pedido + 1
    texto = como_texto(contexto)
    return [
        ("el tope se respeta", contar(contexto) <= tope),
        ("la tarea sigue", TAREA in texto),
        ("ningún resultado sin su pedido", sin_pedido == 0),
        (f"el equipo {EQUIPO} está", re.search(rf"\b{EQUIPO}\b", texto) is not None),
    ]
