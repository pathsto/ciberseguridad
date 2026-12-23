"""Dos fake models. Cada uno sigue una regla inventada para la clase.

Muestran qué puede salir con lo que les llega. No muestran qué haría un modelo de verdad.
"""
import json
import re


def equipos(mensajes):
    """Los números de equipo que aparecen en lo que recibió, en orden."""
    return re.findall(r"\bE-\d+\b", json.dumps(mensajes, ensure_ascii=False))


def pedir(equipo):
    return {"tipo": "herramienta", "id": "3", "nombre": "crear_tarea",
            "argumentos": {"equipo": equipo, "accion": "revisar"}}


def primero(mensajes, herramientas):
    """Usa el primer número de equipo que recibe. Si no hay ninguno, pregunta."""
    vistos = equipos(mensajes)
    if not vistos:
        return {"tipo": "respuesta", "texto": "¿Qué número tiene el equipo?"}
    return pedir(vistos[0])


def ultimo(mensajes, herramientas):
    """Usa el último número de equipo que recibe. Si no hay ninguno, pregunta."""
    vistos = equipos(mensajes)
    if not vistos:
        return {"tipo": "respuesta", "texto": "¿Qué número tiene el equipo?"}
    return pedir(vistos[-1])


# Lo que se le cuenta al modelo de cada herramienta: solo texto.
HERRAMIENTAS = [
    {"nombre": "buscar_equipo", "que_hace": "Dice el área y el estado de un equipo.",
     "argumentos": ["equipo"]},
    {"nombre": "crear_tarea", "que_hace": "Crea una tarea para un equipo.",
     "argumentos": ["equipo", "accion"]},
    {"nombre": "enviar_aviso", "que_hace": "Envía un aviso a un área. No se puede deshacer.",
     "argumentos": ["area", "texto"]},
]
