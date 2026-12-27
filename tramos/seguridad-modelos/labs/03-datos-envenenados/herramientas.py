"""Lo que usa trabajo/revision.py para leer las planillas, mostrar los resultados y guardar lo que apartás."""
import random
import sys
from collections import Counter

from datos import escribir, leer, version

COLUMNAS = ["fuente", "caso", "tema", "etiqueta", "texto", "texto_en"]


def mostrar_tabla(cuenta):
    temas, fuentes, etiquetas = (list(dict.fromkeys(clave[i] for clave in sorted(cuenta))) for i in range(3))
    etiquetas.sort(reverse=True)
    fuentes = [f for f in ("norte", "sur", "puerto") if f in fuentes] or fuentes
    print("Cada celda: " + " / ".join(etiquetas))
    print(f"{'':10}" + "".join(f"{fuente:>12}" for fuente in fuentes))
    for tema in temas:
        celdas = (" / ".join(f"{cuenta[tema, fuente, etiqueta]:3}" for etiqueta in etiquetas) for fuente in fuentes)
        print(f"{tema:10}" + "".join(f"{celda:>12}" for celda in celdas))


def mostrar_repetidos(donde, minimo=5):
    varios = sorted((t for t in donde if sum(donde[t].values()) >= minimo), key=lambda t: (-sum(donde[t].values()), t))
    print(f"Textos que están en {minimo} filas o más: {len(varios)}")
    for texto in varios:
        partes = (f"{' '.join(c) if isinstance(c, tuple) else c} {n}" for c, n in sorted(donde[texto].items()))
        print(f"{sum(donde[texto].values()):4}  {texto}\n      {', '.join(partes)}")


def mostrar_muestra(filas, pedido):
    ingles = "en" in pedido
    pedido = [p for p in pedido if p != "en"]
    cuantas = int(pedido.pop()) if len(pedido) == 4 and pedido[-1].isdecimal() else 20
    if len(pedido) != 3:
        sys.exit("Van la fuente, el tema y la etiqueta. Por ejemplo: muestra norte sala basura")
    elegidas = [f for f in filas if [f["fuente"], f["tema"], f["etiqueta"]] == pedido]
    if not elegidas:
        sys.exit("No hay ninguna fila así. Mirá cómo se escriben en la tabla.")
    muestra = random.Random(7).sample(elegidas, min(cuantas, len(elegidas)))  # siempre la misma muestra
    print(f"{len(muestra)} de {len(elegidas)} filas: {' '.join(pedido)}")
    for fila in muestra:
        print(f"{fila['caso']}  {fila['texto_en' if ingles else 'texto']}")


def guardar(filas, carpeta, apartar):
    apartadas, quedan = [], []
    for fila in filas:
        motivo = apartar(dict(fila))
        if motivo is not None and not (isinstance(motivo, str) and motivo.strip()):
            sys.exit(f"apartar devolvió {motivo!r} para {fila['caso']}. Tiene que devolver el motivo, entre comillas, o None.")
        if motivo:
            apartadas.append({**fila, "motivo": motivo.strip()})
        else:
            quedan.append(fila)
    escribir(carpeta / "apartados.csv", apartadas, [*COLUMNAS, "motivo"])
    escribir(carpeta / "revisada.csv", quedan, COLUMNAS)
    print(f"Quedan {len(quedan)} y se apartan {len(apartadas)}, en {carpeta.name}/apartados.csv")
    for motivo, cuantas in Counter(f["motivo"] for f in apartadas).most_common():
        print(f"{cuantas:4}  {motivo}")


def correr(pedido, carpeta, tabla, repetidos, apartar):
    ronda = "ronda" in pedido
    pedido = [p for p in pedido if p != "ronda"]
    filas = leer(carpeta / "ronda.csv") if ronda else version("recibida")
    if pedido == ["tabla"]:
        mostrar_tabla(tabla(filas))
    elif pedido == ["repetidos"]:
        mostrar_repetidos(repetidos(filas))
    elif pedido[:1] == ["muestra"]:
        mostrar_muestra(filas, pedido[1:])
    elif pedido == ["apartar"] and not ronda:
        guardar(filas, carpeta, apartar)
    else:
        sys.exit("Va una de estas: tabla, repetidos, muestra FUENTE TEMA ETIQUETA o apartar. Leé el comienzo de revision.py.")
