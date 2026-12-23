"""Corre tu agente con un guion y muestra los mensajes. Uso: python3 correr.py GUION"""
import json
import sys

from agente import atender
from guiones import GUIONES, PEDIDOS, fake_model
from mesa import FUNCIONES, HERRAMIENTAS, crear_base


def principal():
    guion = sys.argv[1] if len(sys.argv) == 2 else ""
    if guion not in GUIONES:
        sys.exit("Decime un guion: " + ", ".join(GUIONES))
    crear_base()
    contesta = fake_model(GUIONES[guion])
    vueltas = 0

    def modelo(mensajes, herramientas):
        nonlocal vueltas
        vueltas += 1
        print(f"Vuelta {vueltas}: mensajes que recibe el modelo: {len(mensajes)}")
        return contesta(mensajes, herramientas)

    try:
        mensajes = atender(modelo, PEDIDOS[guion], HERRAMIENTAS, FUNCIONES)
    except RuntimeError as error:
        sys.exit(f"El programa se cortó: {error}")
    print("\nMensajes al terminar:")
    for numero, mensaje in enumerate(mensajes, 1):
        resto = {clave: valor for clave, valor in mensaje.items() if clave != "rol"}
        print(f"{numero}. {mensaje['rol']:<12}{json.dumps(resto, ensure_ascii=False)}")


principal()
