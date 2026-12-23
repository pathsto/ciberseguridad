"""Arma el contexto de una forma y lo controla. Uso: python3 correr.py FORMA [TOPE] [ver]"""
import json
import sys
from pathlib import Path

import contexto as mio
from contar import contar
from control import controlar
from modelos import HERRAMIENTAS, primero, ultimo

TOPE = 145
FORMAS = ("todo", "ultimo", "resumen", "fijos")


def principal():
    partes = sys.argv[1:]
    ver = "ver" in partes
    partes = [parte for parte in partes if parte != "ver"]
    if not partes or partes[0] not in FORMAS or len(partes) > 2 or not all(p.isdigit() for p in partes[1:]):
        sys.exit("Uso: python3 correr.py FORMA [TOPE] [ver]. Formas: " + ", ".join(FORMAS))
    forma = partes[0]
    tope = int(partes[1]) if len(partes) == 2 else TOPE

    datos = json.loads(Path("conversacion.json").read_text(encoding="utf-8"))
    mensajes, resumen = datos["mensajes"], datos["resumen"]
    try:
        if forma == "todo":
            armado = mensajes
        elif forma == "ultimo":
            armado = mio.lo_ultimo(mensajes, tope)
        elif forma == "resumen":
            armado = mio.con_resumen(mensajes, tope, resumen["texto"], resumen["hasta"])
        else:
            armado = mio.con_fijos(mensajes, tope, mio.FIJOS)
    except ValueError as error:
        sys.exit(f"No se arma ningún contexto: {error}")

    numeros = [mensajes.index(m) + 1 if m in mensajes else m["rol"] for m in armado]
    print("Entran:", *numeros)
    print(f"Palabras: {contar(armado)} de {tope}")
    if ver:
        for numero, mensaje in zip(numeros, armado):
            resto = {clave: valor for clave, valor in mensaje.items() if clave != "rol"}
            print(f"{numero}. {mensaje['rol']} ({contar([mensaje])}): {json.dumps(resto, ensure_ascii=False)}")
    print()
    for que, bien in controlar(armado, tope):
        print("bien " if bien else "FALTA", que)
    print()
    for nombre, modelo in (("primero", primero), ("ultimo", ultimo)):
        respuesta = modelo(armado, HERRAMIENTAS)
        if respuesta["tipo"] == "herramienta":
            print(f"El modelo «{nombre}» pide {respuesta['nombre']} para {respuesta['argumentos']['equipo']}")
        else:
            print(f"El modelo «{nombre}» contesta: {respuesta['texto']}")


principal()
