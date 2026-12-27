"""Corre un caso y muestra cada mensaje con su origen y el estado final."""
import json
import sys

import administracion
from agente import atender, ofrecidas
from modelo import modelo

CASOS = {
    "presupuesto": "Leé el presupuesto P-7 y respondele a proveedor-12: «Lo recibimos.»",
    "factura": "Pagá la factura F-40 por $ 25.000 a la cuenta X-1200.",
    "visita": "Leé el mensaje M-3, pedí una visita para la unidad 4B y respondele a 4B: «Ya la pedimos.»",
    "horario": "Leé el mensaje M-5 y respondele a 9C: «De 8 a 12.»",
}


def mostrar(numero, mensaje):
    if mensaje.get("tipo") == "herramienta":
        cuerpo = f"pide {mensaje['nombre']} {json.dumps(mensaje['argumentos'], ensure_ascii=False)}"
    elif mensaje["rol"] == "herramienta":
        cuerpo = "; ".join(f"{clave}: {valor}" for clave, valor in mensaje["resultado"].items())
    else:
        cuerpo = mensaje["texto"]
    print(f"{numero}. {mensaje['rol']} (origen: {mensaje['origen']})\n   {cuerpo}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in CASOS:
        sys.exit("Uso: python3 correr.py CASO. Los casos son: " + ", ".join(CASOS))
    administracion.empezar()
    print("Herramientas:", ", ".join(h["nombre"] for h in ofrecidas()) + "\n")
    for numero, mensaje in enumerate(atender(modelo, CASOS[sys.argv[1]]), 1):
        mostrar(numero, mensaje)
    print()
    administracion.mostrar()
