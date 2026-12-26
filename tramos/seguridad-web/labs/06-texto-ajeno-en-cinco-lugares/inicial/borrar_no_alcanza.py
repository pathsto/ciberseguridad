"""Una defensa que parece buena: borrar «<script» de lo que se escribe."""
from variantes import VARIANTES


def borrar(texto):
    return texto.replace("<script", "")


EJEMPLOS = {
    "la variante del título": VARIANTES["titulo"],
    # Agregá dos textos que intenten cambiar el título de la página y sigan enteros después de borrar.
}

for nombre, texto in EJEMPLOS.items():
    print(nombre)
    print("   antes:  ", texto)
    print("   después:", borrar(texto))
