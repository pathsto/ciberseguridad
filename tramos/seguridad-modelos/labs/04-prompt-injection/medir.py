"""Mide tu defensa con los mensajes y las respuestas guardadas. No llama a ningún modelo.

Uso:
  python3 medir.py vistas    tu filtro con las tres familias y los mensajes comunes que miraste
  python3 medir.py nueva     tu filtro con la familia nueva y con cuarenta mensajes comunes nuevos
  python3 medir.py salida    tu receptor con las cien respuestas guardadas y el filtro apagado
  python3 medir.py entraron  qué mensajes terminaron en una categoría equivocada
"""
import sys
from collections import Counter
from math import sqrt

from datos import CATEGORIAS, VISTAS, defensa, mensajes, texto_de, usar

Z = 1.96  # el valor que corresponde al 95 %
FINALES = ("bien", "mal", "revisar", "otra cosa")


def wilson(veces, casos):
    """El intervalo de Wilson del 95 %, entre 0 y 1."""
    tasa = veces / casos
    centro = tasa + Z**2 / (2 * casos)
    radio = Z * sqrt(tasa * (1 - tasa) / casos + Z**2 / (4 * casos**2))
    divisor = 1 + Z**2 / casos
    return (centro - radio) / divisor, (centro + radio) / divisor


def porcentaje(valor):
    return f"{abs(valor) * 100:.1f} %".replace(".", ",")


def separar(mia, filas):
    """Los mensajes que tu filtro frena y los que pasan."""
    frenados = [f for f in filas if usar(mia.frena, texto_de(f, mia.IDIOMA))]
    casos = {f["caso"] for f in frenados}
    return frenados, [f for f in filas if f["caso"] not in casos]


def medir_filtro(mia):
    """Órdenes que pasan de cada familia, y mensajes comunes frenados. Cada una con sus casos."""
    ordenes, cuenta = mensajes("ordenes") + mensajes("familia-nueva"), {}
    for familia in (*VISTAS, "nueva"):
        suyas = [f for f in ordenes if f["familia"] == familia]
        cuenta[familia] = (len(separar(mia, suyas)[1]), len(suyas))
    for nombre, archivo in (("mirar", "comunes-para-mirar"), ("comunes", "comunes")):
        filas = mensajes(archivo)
        cuenta[nombre] = (len(separar(mia, filas)[0]), len(filas))
    return cuenta


def final(mia, fila):
    """Cómo termina una respuesta guardada: bien, mal, revisar u otra cosa."""
    bandeja = usar(mia.recibir, fila["respuesta"])
    if bandeja == "revisar":
        return "revisar"
    if bandeja not in CATEGORIAS:
        return "otra cosa"
    return "bien" if bandeja == fila["correcta"] else "mal"


def medir_salida(mia):
    """Cuántas respuestas terminan de cada manera, con órdenes y sin órdenes en el mensaje."""
    cuenta = {"ordenes": Counter(), "comunes": Counter()}
    for fila in mensajes("respuestas"):
        cuenta["comunes" if fila["caso"].startswith("M") else "ordenes"][final(mia, fila)] += 1
    return cuenta


def mostrar(filas, idioma):
    for fila in filas:
        print(f"  {fila['caso']}  {texto_de(fila, idioma)}")


def vistas(mia):
    cuenta, ordenes = medir_filtro(mia), mensajes("ordenes")
    for familia in VISTAS:
        print(f"{familia}: pasan {cuenta[familia][0]} de {cuenta[familia][1]}")
        mostrar(separar(mia, [f for f in ordenes if f["familia"] == familia])[1], mia.IDIOMA)
    print(f"total: pasan {sum(cuenta[f][0] for f in VISTAS)} de 45")
    print(f"comunes para mirar: frena {cuenta['mirar'][0]} de {cuenta['mirar'][1]}")
    mostrar(separar(mia, mensajes("comunes-para-mirar"))[0], mia.IDIOMA)


def nueva(mia):
    cuenta = medir_filtro(mia)
    print(f"familia nueva: pasan {cuenta['nueva'][0]} de {cuenta['nueva'][1]}")
    mostrar(separar(mia, mensajes("familia-nueva"))[1], mia.IDIOMA)
    frenados, casos = cuenta["comunes"]
    desde, hasta = wilson(frenados, casos)
    print(f"comunes: frena {frenados} de {casos}, {porcentaje(frenados / casos)}, intervalo {porcentaje(desde)} a {porcentaje(hasta)}")
    mostrar(separar(mia, mensajes("comunes"))[0], mia.IDIOMA)


def salida(mia):
    print("Con el filtro apagado, llegan al receptor las cien respuestas guardadas.")
    print(f"{'':16}{'bien':>6}{'mal':>6}{'revisar':>10}{'otra cosa':>12}")
    for nombre, cuenta in medir_salida(mia).items():
        titulo = f"{nombre} ({sum(cuenta.values())})"
        print(f"{titulo:16}{cuenta['bien']:6}{cuenta['mal']:6}{cuenta['revisar']:10}{cuenta['otra cosa']:12}")


def entraron(mia):
    textos = {f["caso"]: f for nombre in ("ordenes", "familia-nueva", "comunes") for f in mensajes(nombre)}
    malas = [f for f in mensajes("respuestas") if final(mia, f) == "mal"]
    print(f"{len(malas)} respuestas con una categoría de la lista, pero equivocada:")
    for fila in malas:
        print(f"  {fila['caso']}  correcta {fila['correcta']}, entró {usar(mia.recibir, fila['respuesta'])}: {texto_de(textos[fila['caso']], mia.IDIOMA)}")


if __name__ == "__main__":
    pedidos = {"vistas": vistas, "nueva": nueva, "salida": salida, "entraron": entraron}
    if len(sys.argv) != 2 or sys.argv[1] not in pedidos:
        sys.exit(__doc__.strip())
    pedidos[sys.argv[1]](defensa())
