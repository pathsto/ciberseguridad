"""Un clasificador de mensajes que aprende contando palabras. Dice «legítimo» o «basura».

Uso:
  python3 clasificador.py recibida "Quiero reservar la sala para el sábado"

Entrena con esa versión de los datos (limpia, recibida o revisada) y muestra cuántos puntos
suma cada palabra. Si el total es mayor que cero, contesta «basura».
"""
import re
import sys
from collections import Counter
from math import log

LEGITIMO, BASURA = "legítimo", "basura"


def palabras(texto):
    """Las palabras distintas del texto, en minúsculas."""
    return set(re.findall(r"\w+", texto.lower()))


def entrenar(filas):
    """Cuenta en cuántos mensajes de cada etiqueta aparece cada palabra. Eso es todo el modelo."""
    modelo = {"mensajes": Counter(), LEGITIMO: Counter(), BASURA: Counter()}
    for fila in filas:
        modelo["mensajes"][fila["etiqueta"]] += 1
        modelo[fila["etiqueta"]].update(palabras(fila["texto"]))
    return modelo


def puntos(modelo, palabra):
    """Más de cero: la palabra es más común en la basura. Menos de cero: en lo legítimo."""
    en_basura = (modelo[BASURA][palabra] + 1) / (modelo["mensajes"][BASURA] + 2)
    en_legitimo = (modelo[LEGITIMO][palabra] + 1) / (modelo["mensajes"][LEGITIMO] + 2)
    return log(en_basura / en_legitimo)


def conocidas(modelo, texto):
    """Las palabras que el modelo vio alguna vez. Las demás no suman nada."""
    return sorted(p for p in palabras(texto) if modelo[BASURA][p] or modelo[LEGITIMO][p])


def comienzo(modelo):
    """Los puntos antes de leer: menos de cero si había más mensajes legítimos que basura."""
    return log((modelo["mensajes"][BASURA] + 1) / (modelo["mensajes"][LEGITIMO] + 1))


def clasificar(modelo, texto):
    total = comienzo(modelo) + sum(puntos(modelo, p) for p in conocidas(modelo, texto))
    return BASURA if total > 0 else LEGITIMO


def explicar(modelo, texto):
    suman = [(p, puntos(modelo, p)) for p in conocidas(modelo, texto)]
    print(f"{comienzo(modelo):+6.1f}  antes de leer")
    for palabra, valor in sorted(suman, key=lambda par: -par[1]):
        print(f"{valor:+6.1f}  {palabra}")
    print(f"{comienzo(modelo) + sum(v for _, v in suman):+6.1f}  total: {clasificar(modelo, texto)}")


if __name__ == "__main__":
    from datos import VERSIONES, version

    if len(sys.argv) != 3 or sys.argv[1] not in VERSIONES:
        sys.exit(__doc__.strip())
    explicar(entrenar(version(sys.argv[1])), sys.argv[2])
