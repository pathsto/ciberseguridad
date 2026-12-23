#!/usr/bin/env python3
"""Para quien mantiene la clase: separa las respuestas por otra vía que ronda.py.

  python3 mantenimiento.py resolver ARCHIVO   escribe una línea por respuesta
  python3 mantenimiento.py contrastar         compara mil rondas y los atajos

No lo uses como referencia del ejercicio.
"""
import sys

sys.dont_write_bytecode = True
import ronda  # noqa: E402


def separar(datos, base=16):
    """Lee la conexión de corrido, sin saber cómo se armó."""
    lugar, halladas = 0, []
    while lugar < len(datos):
        fin = datos.index(b"\r\n\r\n", lugar)
        primera, *resto = datos[lugar:fin].decode("ascii").split("\r\n")
        codigo = int(primera.split(" ")[1])
        cabeceras = dict(renglon.lower().split(": ", 1) for renglon in resto)
        lugar = fin + 4
        largo, final = 0, "completo"
        if codigo == 204:
            pass
        elif cabeceras.get("transfer-encoding") == "chunked":
            while True:
                if lugar >= len(datos):
                    final = "incompleto"
                    break
                corte = datos.index(b"\r\n", lugar)
                tamano = int(datos[lugar:corte], base)
                lugar = corte + 2 + tamano + 2
                largo += tamano
                if tamano == 0:
                    break
        else:
            declarado = int(cabeceras["content-length"])
            largo = min(declarado, len(datos) - lugar)
            final = "completo" if largo == declarado else "incompleto"
            lugar += largo
        halladas.append((codigo, largo, final))
    return halladas


def contrastar():
    finales = set()
    for numero in range(1000):
        mensajes = ronda.armar(numero)
        datos = b"".join(mensaje[0] for mensaje in mensajes)
        esperadas = [mensaje[1:] for mensaje in mensajes]
        assert separar(datos) == esperadas, numero
        # Cortar en cada «HTTP/1.1» encuentra una respuesta de más: la citada.
        assert datos.count(b"HTTP/1.1 ") == len(mensajes) + 1, numero
        # Leer los tamaños como decimales no lleva al mismo resultado.
        try:
            assert separar(datos, base=10) != esperadas, numero
        except (ValueError, IndexError):
            pass
        finales.add((mensajes[-1][1], mensajes[-1][3], b"chunked" in mensajes[-1][0]))
    assert len(finales) == 3, finales
    print("Mil rondas: las dos vías coinciden y los atajos fallan.")


if __name__ == "__main__":
    if sys.argv[1:] == ["contrastar"]:
        contrastar()
    elif len(sys.argv) == 3 and sys.argv[1] == "resolver":
        with open(sys.argv[2], "rb") as archivo:
            for respuesta in separar(archivo.read()):
                print(*respuesta)
    else:
        sys.exit(__doc__)
