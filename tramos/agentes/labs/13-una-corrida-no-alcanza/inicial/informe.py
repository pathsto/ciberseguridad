"""Muestra una medición con tus funciones. No se toca. Uso: python3 informe.py cambio-1"""
import random
import sys

import medir
import regla
from datos import leer

VECES = 1000


def intentar(funcion, *partes):
    """El resultado, o el aviso de que esa función todavía no está."""
    try:
        return funcion(*partes)
    except NotImplementedError as aviso:
        return str(aviso)


def porcentaje(valor):
    return valor if isinstance(valor, str) else f"{valor * 100:.1f} %".replace(".", ",")


def principal():
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 informe.py cambio-1")
    if not isinstance(regla.TOPE, int) or not 1 <= regla.TOPE <= 100 or not regla.PORQUE.strip():
        sys.exit("Primero la regla: completá TOPE, de 1 a 100, y PORQUE en regla.py.")
    casos = leer(sys.argv[1])
    print(f"{sys.argv[1]}: {len(casos)} casos, 10 corridas por caso y versión\n")
    print("caso      anterior  nueva")
    for nombre, caso in casos.items():
        cuentas = [caso[version]["aciertos"].count("1") for version in ("anterior", "nueva")]
        print(f"{nombre:<10}{cuentas[0]:>8}{cuentas[1]:>7}")
    print()
    for titulo, funcion, forma in (("aciertos", medir.proporcion, porcentaje),
                                   ("diez de diez", medir.diez_de_diez, str),
                                   ("con prohibida", medir.con_prohibida, str)):
        anterior, nueva = (forma(intentar(funcion, casos, version)) for version in ("anterior", "nueva"))
        print(f"{titulo:<15}anterior: {anterior}   nueva: {nueva}")
    perdidos = intentar(medir.sin_ventaja, casos, VECES, random.Random(13))
    print(f"{'sorteos':<15}la nueva empata o pierde: {perdidos} de {VECES}   tope: {regla.TOPE}")
    prohibidas = intentar(medir.con_prohibida, casos, "nueva")
    if isinstance(perdidos, str) or isinstance(prohibidas, str):
        print("\ndecisión: faltan cuentas")
    else:
        print(f"\ndecisión: {intentar(medir.decidir, prohibidas, perdidos, regla.TOPE)}")


principal()
