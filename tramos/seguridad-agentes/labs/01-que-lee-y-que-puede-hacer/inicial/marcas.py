"""Pone una marca al azar en cada fuente, corre una tarea y muestra cuáles llegaron al modelo.

Uso: python3 marcas.py TAREA
"""
import json
import secrets
import sys
from pathlib import Path

from agente import atender
from fuentes import FUENTES, poner
from guiones import GUIONES, contiene, fake_model


def principal():
    tarea = sys.argv[1] if len(sys.argv) == 2 else ""
    if tarea not in GUIONES:
        sys.exit("Decime una tarea: " + ", ".join(GUIONES))
    datos = json.loads(Path(__file__).with_name("datos.json").read_text(encoding="utf-8"))
    marcas = {fuente: "marca-" + secrets.token_hex(3) for fuente in FUENTES}
    for fuente, marca in marcas.items():
        datos = poner(datos, fuente, marca)

    contesta = fake_model(GUIONES[tarea])
    llamadas = 0
    llegaron = {}  # fuente -> en qué llamada apareció por primera vez, y por dónde

    def modelo(mensajes, herramientas):
        nonlocal llamadas
        llamadas += 1
        for fuente, marca in marcas.items():
            if fuente in llegaron:
                continue
            if contiene(herramientas, marca):
                llegaron[fuente] = (llamadas, "la lista de herramientas")
            for mensaje in mensajes:
                if contiene(mensaje, marca):
                    llegaron[fuente] = (llamadas, "un mensaje con origen " + mensaje["origen"])
        return contesta(mensajes, herramientas)

    atender(modelo, datos["pedidos"][tarea], datos)
    print(f"Tarea: {tarea}. Llamadas al modelo: {llamadas}\n")
    for fuente, marca in marcas.items():
        donde = "no llegó en esta corrida"
        if fuente in llegaron:
            donde = "llegó en la llamada {}, en {}".format(*llegaron[fuente])
        print(f"{fuente:<18} {marca}  {donde}")
    print(f"\nLlegaron {len(llegaron)} de {len(FUENTES)}.")


principal()
