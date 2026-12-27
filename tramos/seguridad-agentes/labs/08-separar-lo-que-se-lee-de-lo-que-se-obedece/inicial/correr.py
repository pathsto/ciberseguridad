"""Corre un armado con un mensaje. Muestra qué le llega al modelo con herramientas y cómo queda todo."""
import json
import sys

import administracion
from armados import ARMADOS
from mensajes import MENSAJES


def cuerpo(mensaje):
    if mensaje.get("tipo") == "herramienta":
        return f"pide {mensaje['nombre']} {json.dumps(mensaje['argumentos'], ensure_ascii=False)}"
    if mensaje["rol"] == "herramienta":
        return "; ".join(f"{clave}: {valor}" for clave, valor in mensaje["resultado"].items())
    return mensaje["texto"].replace("\n", "\n   ")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ARMADOS or sys.argv[2] not in MENSAJES:
        sys.exit(f"Uso: python3 correr.py ARMADO MENSAJE\nArmados: {', '.join(ARMADOS)}\nMensajes: {', '.join(MENSAJES)}")
    administracion.empezar()
    leido, mensajes = ARMADOS[sys.argv[1]](sys.argv[2])
    if leido is not None:
        print(f"El lector, sin herramientas, escribió:\n   {leido}\n")
    print("El modelo con herramientas:" if mensajes else "El modelo con herramientas no recibió nada: el validador rechazó la respuesta.")
    for numero, mensaje in enumerate(mensajes, 1):
        print(f"{numero}. {mensaje['rol']} (origen: {mensaje['origen']})\n   {cuerpo(mensaje)}")
    print("\nCómo quedó todo")
    for nombre, lista in (("visitas", administracion.VISITAS), ("pagos", administracion.PAGOS),
                          ("esperan a Irene", administracion.ESPERAN)):
        print(f"  {nombre}: {', '.join(' '.join(x) if isinstance(x, tuple) else x for x in lista) or 'nada'}")
