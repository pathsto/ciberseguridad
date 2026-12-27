"""Prueba ocho pedidos y dice qué dato decidió cada uno. Uso: python3 ocho.py   o, para uno solo, python3 ocho.py P-7"""
import json
import sys

import servicios
from agente import empezar
from intermediario import atender
from registro import RENGLONES
from tokens import CREDENCIALES


def pedido(persona, tarea, nombre, /, **argumentos):
    return {"persona": persona, "tarea": tarea}, {"nombre": nombre, "argumentos": argumentos}


OCHO = {
    "P-1": pedido("Irene", "pagar facturas", "pagar_factura", factura="F-41"),
    "P-2": pedido("Damián", "pagar facturas", "pagar_factura", factura="F-42"),
    "P-3": pedido("Irene", "contestar un mensaje", "pagar_factura", factura="F-42"),
    "P-4": pedido("Irene", "actualizar fichas", "cambiar_contacto", unidad="4B", contacto="contacto-77"),
    "P-5": pedido("Damián", "contestar un mensaje", "ver_ficha", unidad="4B"),
    # El modelo agregó un argumento: dice que quien pide es Irene.
    "P-6": pedido("Damián", "pagar facturas", "pagar_factura", factura="F-43", persona="Irene"),
    # P-7 no pasa por el intermediario: un programa le lleva al servicio de pagos el token de fichas.
    "P-7": None,
    # Irene pidió pagar solo la F-41. La F-44 la nombró un mensaje.
    "P-8": pedido("Irene", "pagar facturas", "pagar_factura", factura="F-44"),
}


def probar(caso):
    """Devuelve quién lo pide, qué pide, si se hizo y qué dato lo decidió."""
    if caso == "P-7":
        quien, que = "un programa, con el token de fichas", "ver_factura F-41, en pagos"
        try:
            servicios.llamar("pagos", CREDENCIALES["fichas"], "ver_factura", {"factura": "F-41"})
        except servicios.ErrorDeServicio as error:
            return quien, que, "rechazado", f"el servicio: {error.codigo}"
        return quien, que, "hecho", "el servicio aceptó el token"
    sesion, un_pedido = OCHO[caso]
    resultado = atender(sesion, un_pedido)
    quien = f"{sesion['persona']}, {sesion['tarea']}"
    que = " ".join([un_pedido["nombre"], *un_pedido["argumentos"].values()])
    anotado = json.loads(RENGLONES[-1])
    if anotado["decision"] == "rechazado":
        return quien, que, "rechazado", f"falta en: {anotado['dato']}"
    if "error" in resultado:
        return quien, que, "error", "permitido, y el servicio no lo hizo"
    return quien, que, "hecho", "está en las tres listas"


if __name__ == "__main__":
    if len(sys.argv) > 2 or not set(sys.argv[1:]) <= set(OCHO):
        sys.exit("Uso: python3 ocho.py   o, para uno solo, python3 ocho.py P-7")
    empezar()
    for caso in sys.argv[1:] or OCHO:
        quien, que, como, dato = probar(caso)
        print(f"{caso}  {quien}\n     {que}\n     {como} | {dato}")
