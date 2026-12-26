"""De los cinco registros a una misma tabla: un lector por fuente.

Cada lector recibe un renglón y devuelve un diccionario con ocho textos: momento, actor,
en_nombre_de, accion, objeto, resultado, origen y traza. Lo que esa fuente no sabe va con "-".
La ficha dice de dónde sale cada uno. Si un renglón no se puede leer, el lector lanza ValueError
con el motivo: no lo completa ni lo adivina. vigilar.py lo cuenta como rechazado.
"""
import json  # noqa: F401   lo vas a usar en web y en agente
import re

INGRESO = re.compile(r"(\S+) (\w+) usuario=(\S+) resultado=(\w+) origen=(\S+) traza=(\S+)")


def ingresos(renglon):
    hallado = INGRESO.fullmatch(renglon)
    if hallado is None:
        raise ValueError("no tiene la forma de ingresos.txt")
    momento, accion, usuario, resultado, origen, traza = hallado.groups()
    return {"momento": momento, "actor": usuario, "en_nombre_de": usuario, "accion": accion,
            "objeto": "-", "resultado": resultado, "origen": origen, "traza": traza}


def red(renglon):
    columnas = renglon.split(",")
    if len(columnas) != 5:
        raise ValueError(f"tiene {len(columnas)} columnas y van 5")
    momento, origen, destino, resultado, traza = columnas
    # Falta devolver el diccionario. La señal de esta fuente se reconoce por el resultado.
    raise NotImplementedError("falta escribir este lector")


def base(renglon):
    raise NotImplementedError("falta escribir este lector")


def web(renglon):
    raise NotImplementedError("falta escribir este lector")


def agente(renglon):
    raise NotImplementedError("falta escribir este lector")


LECTORES = {"ingresos": ingresos, "web": web, "agente": agente, "base": base, "red": red}
