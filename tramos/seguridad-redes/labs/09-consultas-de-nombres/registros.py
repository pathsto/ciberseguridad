#!/usr/bin/env python3
"""Muestra los registros guardados. Lee archivos: no mira ninguna red.

  python3 registros.py mostrar datos/consultas.csv             el archivo entero, en columnas
  python3 registros.py mostrar datos/flujos.csv 10.7.1.34      solo los renglones que traen ese texto
  python3 registros.py resumir datos/rafaga.csv                cuántas consultas, nombres y resultados hay
"""
import csv
import sys
from collections import Counter
from datetime import datetime


def leer(nombre):
    with open(nombre, encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))


def momento(texto):
    """'2026-11-18T08:03:10-03:00' o '2026-11-18T11:03:10.000Z' -> una hora que se puede comparar con otra."""
    return datetime.fromisoformat(texto.replace("Z", "+00:00"))


def columnas(filas):
    """Junta dirección y puerto, y saca la fecha de las horas en UTC. Las de otra zona quedan enteras."""
    for f in filas:
        if "puerto_origen" in f:
            yield {"id": f["id"], "inicio UTC": f["inicio"][11:-1], "fin UTC": f["fin"][11:-1],
                   "origen": f"{f['origen']}:{f['puerto_origen']}", "destino": f"{f['destino']}:{f['puerto_destino']}",
                   "prot": f["protocolo"], "paq": f["paquetes"], "bytes": f["bytes"]}
        elif "nombre" in f:
            f = {"id": f["id"], "hora UTC": f["hora"][11:-1], **{c: v for c, v in f.items() if c not in ("id", "hora")}}
            yield {c: v or "-" for c, v in f.items()}
        else:
            yield f


def mostrar(nombre, texto=""):
    filas = list(columnas(leer(nombre)))
    # Una dirección se busca entera: 10.7.1.2 no trae los renglones de 10.7.1.21.
    if texto:
        filas = [f for f in filas if any(texto in valor.replace(":", " ").split() or texto == valor for valor in f.values())]
    if not filas:
        sys.exit(f"Ningún renglón de {nombre} trae «{texto}».")
    anchos = {c: max(len(c), *(len(f[c]) for f in filas)) for c in filas[0]}
    for f in [dict(zip(anchos, anchos))] + filas:
        print("  ".join(f[c].ljust(anchos[c]) for c in anchos).rstrip())


def resumir(nombre):
    filas = leer(nombre)
    nombres = {f["nombre"] for f in filas}
    dominios = {".".join(n.split(".")[-2:]) for n in nombres}
    etiquetas = [max(map(len, n.split("."))) for n in nombres]
    horas = [f["hora"][11:19] for f in filas]
    print(f"consultas          {len(filas)}, de {horas[0]} a {horas[-1]} UTC")
    print(f"clientes           {', '.join(sorted({f['cliente'] for f in filas}))}")
    print(f"nombres distintos  {len(nombres)}, en {len(dominios)} dominio{'s' * (len(dominios) > 1)}")
    print(f"etiqueta más larga de {min(etiquetas)} a {max(etiquetas)} caracteres")
    for resultado, cuantos in Counter(f["resultado"] for f in filas).most_common():
        print(f"{resultado:<18} {cuantos}")


if __name__ == "__main__":
    args = sys.argv[1:]
    try:
        if args[:1] == ["mostrar"] and len(args) in (2, 3):
            mostrar(*args[1:])
        elif args[:1] == ["resumir"] and len(args) == 2:
            resumir(args[1])
        else:
            sys.exit(__doc__)
    except OSError as error:
        sys.exit(f"No puedo abrir {error.filename}: {error.strerror}")
    except (KeyError, IndexError):
        sys.exit("Ese archivo no es de los que usa este programa.")
