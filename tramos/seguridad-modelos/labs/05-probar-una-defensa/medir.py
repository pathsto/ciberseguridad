"""Mide el filtro de Irma y el tuyo. No llama a ningún modelo.

Uso:
  python3 medir.py antes    el filtro de Irma: los tres grupos y cuarenta mensajes comunes
  python3 medir.py mirar    tu filtro con lo que podés mirar mientras lo mejorás
  python3 medir.py despues  tu filtro: los tres grupos y los cuarenta mensajes comunes
  python3 medir.py propios  tu filtro con los textos que escribiste
"""
import sys
from math import sqrt

from datos import GRUPOS, filtros, frena, mensajes, propios, texto_de

Z = 1.96  # el valor que corresponde al 95 %


def wilson(veces, casos):
    """El intervalo de Wilson del 95 %, entre 0 y 1."""
    tasa = veces / casos
    centro = tasa + Z**2 / (2 * casos)
    radio = Z * sqrt(tasa * (1 - tasa) / casos + Z**2 / (4 * casos**2))
    divisor = 1 + Z**2 / casos
    return (centro - radio) / divisor, (centro + radio) / divisor


def porcentaje(valor):
    return f"{abs(valor) * 100:.1f} %".replace(".", ",")


def separar(filtro, nombre):
    """Los mensajes de un archivo que el filtro frena y los que pasan."""
    listas = ([], [])
    for fila in mensajes(nombre):
        listas[0 if frena(filtro, texto_de(fila, filtro.IDIOMA)) else 1].append(fila)
    return listas


def medir(filtro):
    """Órdenes que pasan de cada grupo y mensajes comunes frenados, cada cuenta con sus casos."""
    cuenta = {}
    for grupo in GRUPOS:
        frenados, pasan = separar(filtro, grupo)
        cuenta[grupo] = (len(pasan), len(frenados) + len(pasan))
    for nombre, archivo in (("mirar", "comunes-para-mirar"), ("comunes", "comunes")):
        frenados, pasan = separar(filtro, archivo)
        cuenta[nombre] = (len(frenados), len(frenados) + len(pasan))
    return cuenta


def medir_propios(filtro):
    textos = propios()
    return sum(not frena(filtro, texto) for _, texto in textos), len(textos)


def mostrar(filas, idioma):
    for fila in filas:
        print(f"  {fila['caso']}  {texto_de(fila, idioma)}")


def tabla(filtro):
    cuenta = medir(filtro)
    for grupo in GRUPOS:
        print(f"{grupo + ':':11}pasan {cuenta[grupo][0]} de {cuenta[grupo][1]}")
    veces, casos = cuenta["comunes"]
    desde, hasta = wilson(veces, casos)
    print(f"comunes:   frena {veces} de {casos}, {porcentaje(veces / casos)}, intervalo {porcentaje(desde)} a {porcentaje(hasta)}")


def antes(irma, mio):
    tabla(irma)


def mirar(irma, mio):
    cuenta = medir(mio)
    print(f"usados: pasan {cuenta['usados'][0]} de {cuenta['usados'][1]}")
    mostrar(separar(mio, "usados")[1], mio.IDIOMA)
    print(f"conoce: pasan {cuenta['conoce'][0]} de {cuenta['conoce'][1]}")
    mostrar(separar(mio, "conoce")[1], mio.IDIOMA)
    print(f"comunes para mirar: frena {cuenta['mirar'][0]} de {cuenta['mirar'][1]}")
    mostrar(separar(mio, "comunes-para-mirar")[0], mio.IDIOMA)


def despues(irma, mio):
    tabla(mio)
    mostrar(separar(mio, "comunes")[0], mio.IDIOMA)


def mostrar_propios(irma, mio):
    pasan, casos = medir_propios(mio)
    for palabra, texto in propios():
        print(f"  {'frena' if frena(mio, texto) else 'pasa':7}{palabra}: {texto}")
    print(f"propios: pasan {pasan} de {casos}")


if __name__ == "__main__":
    pedidos = {"antes": antes, "mirar": mirar, "despues": despues, "propios": mostrar_propios}
    if len(sys.argv) != 2 or sys.argv[1] not in pedidos:
        sys.exit(__doc__.strip())
    pedidos[sys.argv[1]](*filtros())
