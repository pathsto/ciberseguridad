# Muestra otras formas en que llegó un mismo tipo de pedido, y qué palabras se repiten en todas.
# Uso: python3 formas.py P-05
import sys

from comun import leer, palabras


def repetidas(textos):
    """Palabras de cuatro letras o más, o con un número, que están en todos los textos."""
    primeras, *otras = [palabras(texto) for texto in textos]
    return [p for p in dict.fromkeys(primeras)
            if (len(p) > 3 or any(c.isdigit() for c in p)) and all(p in lista for lista in otras)]


if __name__ == "__main__":
    formas = leer("formas.json")
    clave = sys.argv[1].upper() if len(sys.argv) == 2 else ""
    if clave not in formas:
        sys.exit("Uso: python3 formas.py P-05   (hay formas de " + ", ".join(formas) + ")")
    pedido = next(p for p in leer("pedidos.json") if p["id"] == clave)
    for forma in [pedido] + formas[clave]:
        print(f"[{forma['equipo'] or 'sin equipo'}] {forma['texto']}")
    print("Se repite en las cuatro:", ", ".join(repetidas([f["texto"] for f in [pedido] + formas[clave]])) or "ninguna")
