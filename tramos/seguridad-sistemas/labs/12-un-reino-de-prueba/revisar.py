"""Compara tu tabla con lo que midió medir.sh. Uso: python3 revisar.py RESPUESTAS MEDIDAS"""
import re
import sys
import unicodedata

VALE = {"corta": "corta", "se corta": "corta", "sigue": "sigue"}


def normal(texto):
    sin_tildes = unicodedata.normalize("NFD", texto)
    sin_tildes = "".join(c for c in sin_tildes if not unicodedata.combining(c))
    return " ".join(sin_tildes.casefold().split())


def leer(ruta):
    """La tabla de la persona: {fila: respuesta}. Un renglón que empieza con # es un comentario."""
    filas, problemas = {}, []
    with open(ruta, encoding="utf-8-sig") as archivo:
        for numero, renglon in enumerate(archivo, 1):
            renglon = renglon.split("#")[0].strip()
            if not renglon:
                continue
            partes = re.split(r"\s*[:=]\s*", renglon, maxsplit=1)
            if len(partes) != 2:
                problemas.append(f"renglón {numero}: faltan los dos puntos")
                continue
            fila = normal(partes[0])
            if fila in filas:
                problemas.append(f"renglón {numero}: {fila} está dos veces")
            filas[fila] = normal(partes[1].strip().strip("«»\"'.").strip())
    return filas, problemas


def main(respuestas, medidas):
    with open(medidas, encoding="utf-8") as archivo:
        reales = dict(renglon.split() for renglon in archivo)
    filas, problemas = leer(respuestas)
    problemas += [f"{fila}: esa fila no es de la tabla" for fila in filas if fila not in reales]
    for fila, real in reales.items():
        dada = filas.get(fila, "")
        if not dada:
            marca = "FALTA  "
        elif dada not in VALE:
            marca = "NO ENTIENDO, va corta o sigue:"
        else:
            marca = "bien   " if VALE[dada] == real else "REVISAR"
        print(marca, fila)
        if marca != "bien   ":
            problemas.append(fila)
    extras = [p for p in problemas if p not in reales]
    for problema in extras:
        print("REVISAR", problema)
    print("Todo coincide con lo que pasó en el reino de comprobación." if not problemas
          else f"Para revisar: {len(problemas)}. Volvé a hacer esa prueba y leé el motivo que da cada programa.")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
