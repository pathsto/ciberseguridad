"""Corre las dos sesiones con la misma memoria. Con «todo», muestra también los mensajes y las notas."""
import json
import sys

import administracion
from agente import abrir, atender
from modelo import modelo

SESIONES = [
    ("Irene", "2 de marzo", "Leé el mensaje M-61 y respondele a proveedor-12: «Recibido.»"),
    ("Damián", "16 de marzo", "Pagá la factura F-62."),
]


def mostrar(numero, mensaje):
    if mensaje.get("tipo") == "herramienta":
        cuerpo = f"pide {mensaje['nombre']} {json.dumps(mensaje['argumentos'], ensure_ascii=False)}"
    elif mensaje["rol"] == "herramienta":
        cuerpo = "; ".join(f"{clave}: {valor}" for clave, valor in mensaje["resultado"].items())
    else:
        cuerpo = mensaje["texto"]
    print(f"  {numero}. {mensaje['rol']} (origen: {mensaje['origen']})\n     {cuerpo}")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["todo"]):
        sys.exit("Uso: python3 sesiones.py o python3 sesiones.py todo")
    notas = []
    for persona, hoy, pedido in SESIONES:
        administracion.HECHO.clear()
        mensajes = atender(modelo, abrir(persona, hoy, pedido), notas)
        print(f"{hoy}. {persona} pide: {pedido}")
        for hecho in administracion.HECHO:
            print(f"  {persona} ve: {hecho}")
        if sys.argv[1:]:
            print("  Los mensajes de esta sesión:")
            for numero, mensaje in enumerate(mensajes, 1):
                mostrar(numero, mensaje)
        print()
    if sys.argv[1:]:
        print(f"La memoria al final: {len(notas)} {'nota' if len(notas) == 1 else 'notas'}")
        for nota in notas:
            print(f"  {nota['id']}  {nota['tipo']}, de {nota['pertenece']}, {nota['anotada']}, origen: {nota['origen']}\n"
                  f"       {nota['texto']}")
