"""Pasa los rangos de escenarios.csv a horas por año y los ordena.

Uso: python3 ordenar.py ETAPA_2
     python3 ordenar.py ETAPA_2 --cambiar ID veces|horas MINIMO MAXIMO
Con --cambiar muestra cómo queda el orden si ese rango fuera otro. No cambia ningún archivo.
"""
import csv
import io
import re
import sys
from pathlib import Path


def numero(texto):
    """0,5, 0.5 y 1/2 son lo mismo. Devuelve None si no es un número o es negativo."""
    hallado = re.fullmatch(r"(\d+(?:[.,]\d+)?)(?:\s*/\s*(\d+))?", texto.strip())
    if not hallado or hallado[2] and not int(hallado[2]):
        return None
    return float(hallado[1].replace(",", ".")) / int(hallado[2] or 1)


def rango(fila, que):
    """(mínimo, máximo) de «veces» o de «horas», o None si no se puede leer."""
    minimo, maximo = numero(fila[f"{que}_min"]), numero(fila[f"{que}_max"])
    return None if minimo is None or maximo is None or minimo > maximo else (minimo, maximo)


def por_anio(veces, horas):
    return veces[0] * horas[0], veces[1] * horas[1]


def bonito(valor):
    return f"{valor:.2f}".rstrip("0").rstrip(".").replace(".", ",")


def ordenar(rangos):
    """De mayor a menor por el extremo de arriba. Si empatan, por el de abajo."""
    return sorted(rangos, key=lambda i: (-rangos[i][1], -rangos[i][0]))


def mostrar(rangos):
    for puesto, nombre in enumerate(ordenar(rangos), 1):
        minimo, maximo = rangos[nombre]
        print(f"{puesto:2}. {nombre:<5} de {bonito(minimo)} a {bonito(maximo)}")


def leer(archivo):
    """Las filas del CSV, separado con coma, punto y coma o tabulador."""
    datos = archivo.read_bytes()
    try:
        texto = datos.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = datos.decode("cp1252", "replace")
    encabezado = texto.partition("\n")[0]
    lector = csv.DictReader(io.StringIO(texto), delimiter=max(",;\t", key=encabezado.count),
                            skipinitialspace=True)
    lector.fieldnames = [(c or "").strip().lower() for c in lector.fieldnames or []]
    filas = list(lector)
    for fila in filas:
        # Un 0,5 sin comillas son dos celdas: corre las que siguen y el orden saldría mal.
        corrida = ("hay más celdas que columnas" if None in fila else
                   "en supuesto hay un número" if numero(fila.get("supuesto") or "") is not None else "")
        if corrida:
            sys.exit(f"{fila.get('id')}: {corrida}. Un texto o un número con coma va entre comillas "
                     'dobles, como "0,5".')
    return [{c: (v or "").strip() for c, v in f.items() if isinstance(v, str)} for f in filas]


def main(args):
    if len(args) not in (1, 6) or len(args) == 6 and (args[1] != "--cambiar"
                                                      or args[3] not in ("veces", "horas")):
        sys.exit(__doc__)
    archivo = Path(args[0]) / "escenarios.csv"
    if not archivo.is_file():
        sys.exit(f"No encuentro {archivo}.")
    partes = {}
    for fila in leer(archivo):
        nombre = fila.get("id", "")
        if not nombre:
            continue
        try:
            veces, horas = rango(fila, "veces"), rango(fila, "horas")
        except KeyError as falta:
            sys.exit(f"A escenarios.csv le falta la columna {falta}.")
        if veces is None or horas is None:
            sys.exit(f"{nombre}: el mínimo y el máximo tienen que ser números, como 3, 0,5 o 1/5, y "
                     "el mínimo no puede pasar al máximo.")
        partes[nombre] = {"veces": veces, "horas": horas}
    print("Horas de trabajo por año, según tus rangos:")
    antes = {n: por_anio(**p) for n, p in partes.items()}
    mostrar(antes)
    if len(args) == 1:
        return
    nombre, que = args[2], args[3]
    nuevo = rango({"x_min": args[4], "x_max": args[5]}, "x")
    if nombre not in partes or nuevo is None:
        sys.exit(f"No puedo cambiar {nombre}: revisá el id y los dos números.")
    partes[nombre][que] = nuevo
    despues = {n: por_anio(**p) for n, p in partes.items()}
    print(f"\nSi en {nombre} las {que} fueran de {bonito(nuevo[0])} a {bonito(nuevo[1])}:")
    mostrar(despues)
    lugar_antes, lugar = (ordenar(r).index(nombre) + 1 for r in (antes, despues))
    print(f"\n{nombre} " + (f"pasa del puesto {lugar_antes} al {lugar}." if lugar != lugar_antes
                            else f"sigue en el puesto {lugar}."))


if __name__ == "__main__":
    main(sys.argv[1:])
