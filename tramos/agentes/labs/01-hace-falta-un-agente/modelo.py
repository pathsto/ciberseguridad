# Un fake model: una función con la forma de un modelo, que contesta textos escritos para la clase.
from comun import leer


def modelo(mensajes, herramientas):
    """Recibe la lista de mensajes y la de herramientas. Devuelve un diccionario con la respuesta."""
    respuestas = leer("respuestas.json")
    ultimo = mensajes[-1]["contenido"]
    texto = next((r for clave, r in respuestas.items() if ultimo.startswith(clave + ".")), "No tengo una respuesta escrita.")
    return {"tipo": "respuesta", "texto": texto}
