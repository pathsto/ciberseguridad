"""Prueba una lista de enlaces con una función y muestra a qué se conectó. No necesita Flask.

Uso: python3 explorar.py ficha     o     python3 explorar.py agente
"""
import sys

from taller import enlaces
from taller.red import Red

ENLACES = {
    "A": "https://fichas.repuestos.example/pantalla-6",
    "B": "https://127.0.0.1/panel",
    "C": "https://192.168.1.20/panel",
    "D": "https://[fd12:3456:789a::5]/panel",
    "E": "https://[::ffff:127.0.0.1]/panel",
    "F": "https://224.0.0.1/",
    "G": "https://apunta.example/",
    "H": "https://mixto.example/",
    "I": "https://cambia.example/",
    "J": "https://fichas.repuestos.example/vieja",
    "K": "file:///taller/taller.db",
    "L": "https://pesada.example/",
    "M": "https://lenta.example/",
}


def probar(funcion, enlace):
    red = Red()  # una red nueva para cada enlace
    try:
        texto = funcion(red, enlace)
        resultado = texto if len(texto) < 60 else f"una página de {len(texto)} caracteres"
    except (ValueError, OSError) as error:
        resultado = f"{type(error).__name__}: {error}"
    return ", ".join(red.conexiones) or "nada", resultado, red


def main(cual):
    funcion = {"ficha": enlaces.traer_ficha, "agente": enlaces.abrir_pagina}[cual]
    for letra, enlace in ENLACES.items():
        conexiones, resultado, red = probar(funcion, enlace)
        print(letra, enlace)
        print("   se conectó a:", conexiones)
        print("   resultado:   ", resultado)
        if red.reloj() or red.bytes_leidos > 1024:
            print(f"   leyó {red.bytes_leidos} bytes en {red.reloj()} segundos")


if __name__ == "__main__":
    if sys.argv[1:] not in (["ficha"], ["agente"]):
        sys.exit("Uso: python3 explorar.py ficha   o   python3 explorar.py agente")
    main(sys.argv[1])
