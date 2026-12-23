# El agente riego-norte decide si cumple una orden. Completá los tres pasos que faltan.
import json

from firmas import pasa_con_la_lista

YO = "riego-norte"


def decidir(mensaje, permitidas, usadas, ahora):
    """Devuelve "acepta" o el motivo del rechazo: "firma", "destino", "vencida" o "repetida".

    usadas es una lista con los números de las órdenes que ya se aceptaron.
    ahora es un texto como "2026-12-10 09:30".
    """
    # 1. La firma, con la lista de claves permitidas. Este paso ya está.
    if not pasa_con_la_lista(mensaje, permitidas):
        return "firma"

    # Recién ahora se lee la orden: es un diccionario con las claves
    # "orden", "para", "accion", "compuerta", "minutos" y "vence".
    orden = json.loads(mensaje["texto"])

    # 2. COMPLETAR: si la orden no es para este agente, devolver "destino".

    # 3. COMPLETAR: si ahora ya pasó la hora de "vence", devolver "vencida".

    # 4. COMPLETAR: si el número de la orden ya está en usadas, devolver "repetida".
    #    Si no está, agregarlo antes de aceptar.

    return "acepta"
