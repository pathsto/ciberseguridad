"""Arma la pantalla de un pedido. Lo usan los demás programas. No se toca."""
import sys

import pantalla as segunda
import primera
from administracion import guardado
from casos import TANDAS

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def cual_tanda(argumentos):
    if len(argumentos) != 2 or argumentos[1] not in TANDAS:
        sys.exit(f"Uso: python3 {argumentos[0]} primera   o   python3 {argumentos[0]} segunda")
    return argumentos[1]


def pantalla(tanda, caso):
    """La primera tanda usa la pantalla del modelo; la segunda, la tuya, que no recibe el resumen."""
    pedido = TANDAS[tanda][caso]
    return primera.armar(pedido) if tanda == "primera" else con_la_tuya(pedido)


def con_la_tuya(pedido):
    sin_resumen = {clave: valor for clave, valor in pedido.items() if clave != "resumen"}
    texto = segunda.armar(sin_resumen, guardado(pedido["herramienta"], pedido["argumentos"]))
    if not texto:
        sys.exit("Falta escribir armar, en pantalla.py.")
    return texto
