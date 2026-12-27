"""Decide si una política permite un pedido. Ya está hecho: no se toca.

Es para estudiar y no reemplaza al del proveedor. Lee el formato JSON de AWS con este recorte:
Effect, Action, Resource y Condition con StringEquals, StringLike y StringNotEquals, sobre
almacenamiento (S3) y en una sola cuenta. Ante cualquier otra cosa contesta «no lo puedo evaluar».
"""
import json
import re

PERMITIDO = "permitido"
SIN_PERMISO = "no hay permiso"  # ninguna regla lo permite
PROHIBIDO = "está prohibido"  # una regla Deny lo alcanza
NO_SE = "no lo puedo evaluar"
OPERADORES = ("StringEquals", "StringLike", "StringNotEquals")


class NoSePuede(Exception):
    """La política trae algo que este evaluador no conoce."""


def sin_repetidas(pares):
    """json se queda con la última clave repetida sin avisar. Acá se avisa."""
    claves = [clave for clave, _ in pares]
    repetidas = {clave for clave in claves if claves.count(clave) > 1}
    if repetidas:
        raise ValueError(f"la clave {sorted(repetidas)[0]} está dos veces en el mismo lugar")
    return dict(pares)


def leer(ruta):
    """Lee un archivo JSON."""
    with open(ruta, encoding="utf-8-sig") as archivo:
        return json.load(archivo, object_pairs_hook=sin_repetidas)


def lista(valor, que):
    """Un texto solo vale como una lista de uno."""
    valores = [valor] if isinstance(valor, str) else valor
    if not isinstance(valores, list) or not valores or not all(isinstance(v, str) for v in valores):
        raise NoSePuede(f"{que} tiene que ser un texto o una lista de textos")
    if any("${" in v for v in valores):
        raise NoSePuede(f"{que} usa una variable ${{...}}")
    return valores


def coincide(patron, texto):
    """* es cualquier cantidad de caracteres, también / y también ninguno. ? es uno solo."""
    partes = (".*" if letra == "*" else "." if letra == "?" else re.escape(letra) for letra in patron)
    return re.fullmatch("".join(partes), texto, re.DOTALL) is not None


def cumple(condiciones, datos):
    """Se tienen que cumplir todas. Con varios valores en una, alcanza con que coincida uno."""
    if not isinstance(condiciones, dict):
        raise NoSePuede("Condition no tiene la forma esperada")
    datos = {clave.lower(): valor for clave, valor in datos.items()}
    todas = True
    for operador, claves in condiciones.items():
        if operador not in OPERADORES or not isinstance(claves, dict):
            raise NoSePuede(f"no conozco la condición {operador}")
        for clave, esperado in claves.items():
            valores = lista(esperado, clave)
            dato = datos.get(clave.lower())  # None: el pedido no trae ese dato
            if operador == "StringLike":
                va = dato is not None and any(coincide(valor, dato) for valor in valores)
            else:
                va = dato in valores
                if operador == "StringNotEquals":
                    va = not va
            todas = todas and va
    return todas


def alcanza(regla, pedido):
    """Dice si una regla alcanza a este pedido: acción, recurso y condición."""
    if not isinstance(regla, dict):
        raise NoSePuede("cada regla de Statement va entre llaves")
    if "Principal" in regla:
        raise NoSePuede("esta política está puesta sobre una identidad: no lleva Principal")
    sobra = set(regla) - {"Sid", "Effect", "Action", "Resource", "Condition"}
    if sobra:
        raise NoSePuede(f"no conozco {sorted(sobra)[0]}")
    for falta in ("Effect", "Action", "Resource"):
        if falta not in regla:
            raise NoSePuede(f"a una regla le falta {falta}")
    if regla["Effect"] not in ("Allow", "Deny"):
        raise NoSePuede("Effect tiene que ser Allow o Deny")
    acciones, recursos = lista(regla["Action"], "Action"), lista(regla["Resource"], "Resource")
    for accion in acciones:
        if accion != "*" and not accion.lower().startswith("s3:"):
            raise NoSePuede(f"solo conozco acciones de s3, y encontré {accion}")
    for recurso in recursos:
        if recurso != "*" and not recurso.startswith("arn:aws:s3:::"):
            raise NoSePuede(f"solo conozco recursos que empiezan con arn:aws:s3:::, y encontré {recurso}")
    va = cumple(regla.get("Condition", {}), pedido.get("datos", {}))
    # AWS no distingue mayúsculas en el nombre de la acción. En el recurso, sí.
    return (va and any(coincide(accion.lower(), pedido["accion"].lower()) for accion in acciones)
            and any(coincide(recurso, pedido["recurso"]) for recurso in recursos))


def evaluar(politica, pedido):
    """Devuelve el resultado y qué regla lo decidió, o por qué no hay ninguna."""
    try:
        if not isinstance(politica, dict) or "Statement" not in politica:
            raise NoSePuede("falta Statement")
        if set(politica) - {"Version", "Id", "Statement"}:
            raise NoSePuede("hay algo de más al lado de Statement")
        reglas = politica["Statement"]
        reglas = [reglas] if isinstance(reglas, dict) else reglas
        if not isinstance(reglas, list):
            raise NoSePuede("Statement tiene que ser una lista de reglas")
        tocan = [(regla["Effect"], regla.get("Sid", f"la regla {numero}"))
                 for numero, regla in enumerate(reglas, 1) if alcanza(regla, pedido)]
    except NoSePuede as motivo:
        return NO_SE, str(motivo)
    for efecto, nombre in tocan:
        if efecto == "Deny":  # una prohibición que alcanza gana siempre
            return PROHIBIDO, nombre
    if tocan:
        return PERMITIDO, tocan[0][1]
    return SIN_PERMISO, "ninguna regla lo permite"
