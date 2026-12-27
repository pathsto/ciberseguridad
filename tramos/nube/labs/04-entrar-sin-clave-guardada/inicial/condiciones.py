"""Decide si un token cumple una condición. No se toca: lo usan entrar.py y el verificador.

Lee tres comparaciones de AWS: StringEquals, StringLike y StringNotEquals. Ante
cualquier otra contesta «no lo puedo evaluar». Es para estudiar: no habla con la nube.
"""
import json
import re

PREFIJO = "token.actions.githubusercontent.com:"
OPERADORES = ("StringEquals", "StringLike", "StringNotEquals")


class Aviso(Exception):
    """Algo que quien estudia puede arreglar."""


def _sin_repetir(pares):
    hecho = {}
    for clave, valor in pares:
        if clave in hecho:
            raise Aviso(f"«{clave}» está dos veces en el mismo lugar, y solo contaría la última. Juntá las dos en una.")
        hecho[clave] = valor
    return hecho


def abrir(ruta):
    try:
        with open(ruta, encoding="utf-8-sig") as archivo:
            return json.load(archivo, object_pairs_hook=_sin_repetir)
    except FileNotFoundError:
        raise Aviso(f"No encuentro {ruta}. Fijate en qué carpeta estás.") from None
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise Aviso(f"No pude leer {ruta}: {error}. Mirá comas, comillas y llaves cerca de ese renglón.") from None
    except Aviso as aviso:
        raise Aviso(f"{ruta}: {aviso}") from None


def abrir_tokens(ruta):
    """Devuelve la lista de tokens, cada uno con todos sus datos juntos."""
    todo = abrir(ruta)
    return [{**t, "datos": {**todo["ya_comprobado"], **t["datos"]}} for t in todo["tokens"]]


def leer_condicion(ruta):
    """Devuelve una lista de (operador, dato, valores)."""
    condicion = abrir(ruta)
    if isinstance(condicion, dict) and set(condicion) == {"Condition"}:
        condicion = condicion["Condition"]
    if not isinstance(condicion, dict):
        raise Aviso(f"{ruta}: la condición va entre llaves.")
    lineas = []
    for operador, partes in condicion.items():
        if operador not in OPERADORES:
            raise Aviso(f"{ruta}: no lo puedo evaluar. «{operador}» no es una de las tres comparaciones de esta clase: {', '.join(OPERADORES)}.")
        if not isinstance(partes, dict) or not partes:
            raise Aviso(f"{ruta}: adentro de {operador} va al menos un dato con su valor, entre llaves.")
        for dato, valores in partes.items():
            valores = valores if isinstance(valores, list) else [valores]
            if not valores or any(isinstance(v, (dict, list, bool)) or v is None for v in valores):
                raise Aviso(f"{ruta}: el valor de «{dato}» va entre comillas.")
            corto = dato[len(PREFIJO):] if dato.lower().startswith(PREFIJO) else dato
            lineas.append((operador, corto.lower(), [str(v) for v in valores]))
    return lineas


def coincide(patron, texto):
    """* es cualquier cantidad de caracteres, también ninguno. ? es uno solo."""
    partes = (".*" if c == "*" else "." if c == "?" else re.escape(c) for c in patron)
    return re.fullmatch("".join(partes), texto, re.DOTALL) is not None


def cumple(operador, valores, recibido):
    if operador == "StringNotEquals":
        return recibido not in valores
    if recibido is None:
        return False
    if operador == "StringEquals":
        return recibido in valores
    return any(coincide(v, recibido) for v in valores)


def fallas(lineas, datos):
    """Las líneas que el token no cumple. Si no hay ninguna, entra."""
    return [(o, d, v, datos.get(d)) for o, d, v in lineas if not cumple(o, v, datos.get(d))]
