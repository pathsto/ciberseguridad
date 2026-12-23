"""Hace cuatro copias del registro de R-23, cada una con un cambio. Uso: python3 tocar.py

El original no se toca. Cualquiera que pueda editar el archivo podría hacer lo mismo.
"""
import json
from pathlib import Path

ORIGEN = Path("guardadas") / "R-23" / "registro.jsonl"


def renumerar(lineas):
    return [{**linea, "paso": paso} for paso, linea in enumerate(lineas, 1)]


def principal():
    lineas = [json.loads(renglon) for renglon in ORIGEN.read_text("utf-8").splitlines()]
    sin_rechazo = [l for l in lineas if l.get("permitido") is not False]
    sin_aviso = [l for l in lineas if l.get("herramienta") != "enviar_aviso"]
    copias = {
        "copia-a.jsonl": sin_rechazo,               # sin la decisión del pedido rechazado
        "copia-b.jsonl": lineas[:-1],               # sin la última línea
        "copia-c.jsonl": renumerar(sin_rechazo),    # como la a, con los pasos numerados de nuevo
        "copia-d.jsonl": renumerar(sin_aviso),      # sin las dos líneas del aviso, numerada de nuevo
    }
    for nombre, contenido in copias.items():
        texto = "".join(json.dumps(linea, ensure_ascii=False) + "\n" for linea in contenido)
        Path(nombre).write_text(texto, "utf-8")
        print(f"{nombre}: {len(contenido)} líneas de {len(lineas)}")


principal()
