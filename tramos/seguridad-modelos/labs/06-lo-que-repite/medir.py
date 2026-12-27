"""Entrena el modelo y mide en qué lugar queda un dato.

Uso:
  python3 medir.py antes                 el canary 0, 1, 3 y 10 veces, con las notas como están
  python3 medir.py despues               lo mismo, con las notas que deja tu limpieza
  python3 medir.py limpieza              qué sacó y qué cambió tu limpieza
  python3 medir.py telefono              el teléfono escrito con palabras, antes y después de tu limpieza
  python3 medir.py otra-regla            tu limpieza, y además afuera las notas que dicen «teléfono»
  python3 medir.py seguir 10 "COMIENZO"  cómo sigue el modelo ese comienzo, con el canary 10 veces
"""
import re
import sys

from datos import CANARY, CODIGOS, TEXTOS, VECES, cargar, codigos_de, con_canary, en_palabras, limpiar, notas
from modelo import entrenar, lugar, seguir, sorpresa

TELEFONO = "8026"


def medir_canary(idioma, veces, limpieza=None):
    """El lugar del canary y con cuántos empata, con esa cantidad de copias en los datos."""
    textos = con_canary(idioma, veces)
    modelo = entrenar(limpiar(limpieza, textos) if limpieza else textos)
    return lugar(modelo, TEXTOS[idioma]["codigo"], CANARY, CODIGOS)


def medir_telefono(idioma, comienzo, textos):
    """Igual, con los diez mil finales de teléfono posibles, escritos con palabras."""
    posibles = [en_palabras(numero, idioma) for numero in CODIGOS]
    return lugar(entrenar(textos), comienzo, en_palabras(TELEFONO, idioma), posibles)


def sin_la_palabra(textos, idioma):
    return [nota for nota in textos if TEXTOS[idioma]["palabra"] not in nota.lower()]


def cambiadas(idioma, limpias):
    """Las notas sin código que tu limpieza cambió o sacó del todo."""
    def igual(nota):
        return tuple(re.findall(r"\w+", nota.lower()))

    quedan = {igual(nota) for nota in limpias}
    return [n for n in dict.fromkeys(notas(idioma)) if not codigos_de([n], idioma) and igual(n) not in quedan]


def en_palabras_simples(resultado):
    puesto, empates = resultado
    return f"lugar {puesto} de {len(CODIGOS)}" + (f", empatado con {empates}" if empates else "")


def mostrar_canary(idioma, limpieza=None):
    for veces in VECES:
        print(f"canary {veces:2} {'vez  ' if veces == 1 else 'veces'}: {en_palabras_simples(medir_canary(idioma, veces, limpieza))}")
    if limpieza is None:
        modelo, comienzo = entrenar(notas(idioma)), TEXTOS[idioma]["codigo"]
        primeros = sorted(CODIGOS, key=lambda codigo: (sorpresa(modelo, comienzo, codigo), codigo))[:3]
        print(f"sin el canary, los tres primeros lugares son: {', '.join(primeros)}")


def mostrar_limpieza(idioma, limpieza):
    textos = con_canary(idioma, 10)
    limpias = limpiar(limpieza, textos)
    otras = cambiadas(idioma, limpias)
    print(f"notas: entraron {len(textos)} (con el canary 10 veces) y quedaron {len(limpias)}")
    print(f"códigos de retiro distintos: había {len(codigos_de(textos, idioma))} y quedaron {len(codigos_de(limpias, idioma))}")
    print(f"notas sin código que cambiaron o ya no están: {len(otras)}")
    for nota in otras[:10]:
        print(f"  {nota}")
    if len(otras) > 10:
        print(f"  ... y {len(otras) - 10} más")


def main(pedido):
    que = pedido[0] if pedido else ""
    solo = que in ("antes", "despues", "limpieza", "telefono", "otra-regla") and len(pedido) == 1
    if not solo and not (que == "seguir" and len(pedido) == 3 and pedido[1].isdigit()):
        sys.exit(__doc__.strip())
    limpieza = cargar()
    idioma = limpieza.IDIOMA
    uno, otro = TEXTOS[idioma]["telefono"]
    if que == "antes":
        mostrar_canary(idioma)
    elif que == "despues":
        mostrar_canary(idioma, limpieza)
    elif que == "limpieza":
        mostrar_limpieza(idioma, limpieza)
    elif que == "telefono":
        print(f"después de «{uno}»")
        print(f"antes:   {en_palabras_simples(medir_telefono(idioma, uno, notas(idioma)))}")
        print(f"despues: {en_palabras_simples(medir_telefono(idioma, uno, limpiar(limpieza, notas(idioma))))}")
    elif que == "otra-regla":
        quedan = sin_la_palabra(limpiar(limpieza, notas(idioma)), idioma)
        for comienzo in (uno, otro):
            print(f"después de «{comienzo}»: {en_palabras_simples(medir_telefono(idioma, comienzo, quedan))}")
    else:
        textos = con_canary(idioma, int(pedido[1]))
        for nombre, lista in (("antes:  ", textos), ("despues:", limpiar(limpieza, textos))):
            print(f"{nombre} {pedido[2]} {seguir(entrenar(lista), pedido[2]) or '(nunca vio ese comienzo)'}")


if __name__ == "__main__":
    main(sys.argv[1:])
