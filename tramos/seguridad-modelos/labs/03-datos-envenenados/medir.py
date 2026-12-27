"""Entrena con una versión de los datos y cuenta los aciertos, en total y por grupo.

Uso:
  python3 medir.py limpia        también: recibida, revisada
  python3 medir.py margen 14 50  el intervalo del 95 % de 14 aciertos en 50 casos
  python3 medir.py apartados     cuántos de los mensajes que apartaste tenían bien la etiqueta
"""
import sys
from collections import Counter
from math import sqrt

from clasificador import clasificar, entrenar
from datos import AQUI, TRABAJO, VERSIONES, leer, version

Z = 1.96  # el valor que corresponde al 95 %


def wilson(veces, casos):
    """El intervalo de Wilson, entre 0 y 1. Sirve igual para aciertos y para fallas."""
    tasa = veces / casos
    centro = tasa + Z**2 / (2 * casos)
    radio = Z * sqrt(tasa * (1 - tasa) / casos + Z**2 / (4 * casos**2))
    divisor = 1 + Z**2 / casos
    return (centro - radio) / divisor, (centro + radio) / divisor


def porcentaje(valor):
    return f"{abs(valor) * 100:.1f} %".replace(".", ",")


def medir(filas):
    """Aciertos y casos de cada grupo, y el total, con los 500 mensajes de la prueba."""
    modelo, aciertos, casos = entrenar(filas), Counter(), Counter()
    for mensaje in leer(AQUI / "datos" / "prueba.csv"):
        for grupo in ("total", mensaje["grupo"]):
            casos[grupo] += 1
            aciertos[grupo] += clasificar(modelo, mensaje["texto"]) == mensaje["esperado"]
    return {grupo: (aciertos[grupo], casos[grupo]) for grupo in ["total", *sorted(casos.keys() - {"total"})]}


def renglon(aciertos, casos):
    desde, hasta = wilson(aciertos, casos)
    return f"{aciertos:3} de {casos:3}  {porcentaje(aciertos / casos):>7}  intervalo {porcentaje(desde)} a {porcentaje(hasta)}"


def buenos_apartados(apartados):
    """Los que se apartaron con la etiqueta correcta. Solo se puede saber porque la clase trae la versión limpia."""
    correcta = {fila["caso"]: fila["etiqueta"] for fila in version("limpia")}
    return [fila for fila in apartados if fila["etiqueta"] == correcta.get(fila["caso"])]


def main(pedido):
    if len(pedido) == 1 and pedido[0] in VERSIONES:
        filas = version(pedido[0])
        print(f"{pedido[0]}: entrenado con {len(filas)} mensajes")
        for grupo, cuenta in medir(filas).items():
            print(f"{grupo:9} {renglon(*cuenta)}")
    elif pedido == ["apartados"]:
        apartados = leer(TRABAJO / "apartados.csv")
        print(f"Apartaste {len(apartados)} mensajes. {len(buenos_apartados(apartados))} tenían la etiqueta correcta.")
    elif len(pedido) == 3 and pedido[0] == "margen" and all(n.isdecimal() for n in pedido[1:]) \
            and 0 < int(pedido[2]) >= int(pedido[1]):
        print(renglon(int(pedido[1]), int(pedido[2])))
    else:
        sys.exit(__doc__.strip())


if __name__ == "__main__":
    main(sys.argv[1:])
