"""Tu regla y las seis semanas de uso.

Uso, desde la carpeta del laboratorio:
  python3 semanas.py azar 30    qué tan seguido se llega a ese umbral, en por ciento, con 50 mensajes
  python3 semanas.py abrir      anota tu regla y recién entonces deja las seis semanas en trabajo/semanas/
"""
import base64
import csv
import re
import sys
from fractions import Fraction
from math import ceil, comb

from ficha import AQUI, TRABAJO, contar
from tasa import falla, leer, porcentaje

CASOS = 50  # mensajes sorteados y etiquetados por semana
PASOS = ("revisar", "volver", "apagar")


def leer_hoja(archivo):
    if not archivo.is_file():
        sys.exit(f"No encuentro {TRABAJO.name}/{archivo.name}. Empezá con: bash preparar.sh")
    respuestas = {}
    for renglon in archivo.read_text(encoding="utf-8-sig").splitlines():
        clave, dos_puntos, texto = renglon.split("#")[0].partition(":")
        if dos_puntos:
            respuestas[clave.strip().lower()] = texto.strip().lower()
    return respuestas


def leer_umbral(texto):
    """«30 %», «15 de 50» o los dos, si dicen lo mismo. Devuelve por ciento, como fracción exacta, o None."""
    cuentas = re.findall(r"(\d+) *(?:fallas|failures)? *(?:de|of|/|out of) *50\b", texto)
    tasas = re.findall(r"(\d+(?:[.,]\d+)?) *%", texto)
    umbrales = {Fraction(int(n) * 100, CASOS) for n in cuentas} | {Fraction(n.replace(",", ".")) for n in tasas}
    return umbrales.pop() if len(umbrales) == 1 else None


def leer_regla(archivo):
    hoja = leer_hoja(archivo)
    regla = {paso: leer_umbral(hoja.get(paso, "")) for paso in PASOS}
    for paso, umbral in regla.items():
        if umbral is None:
            sys.exit(f"En {TRABAJO.name}/{archivo.name}, {paso} va como «30 %» o como «15 de 50».")
    if not 0 < regla["revisar"] <= regla["volver"] <= regla["apagar"] <= 100:
        sys.exit("Los umbrales van de menor a mayor, revisar, volver y apagar, entre 0 y 100 %.")
    return regla


def primera(umbral, fallas):
    """La primera semana en la que la tasa llega al umbral o lo pasa, o None."""
    return next((n for n, f in enumerate(fallas, 1) if Fraction(f * 100, CASOS) >= umbral), None)


def guardadas():
    """Las semanas vienen codificadas para que nadie las lea sin querer. No es un secreto."""
    filas = list(csv.DictReader(base64.b64decode((AQUI / "semanas.guardadas").read_bytes()).decode().splitlines()))
    return [[f for f in filas if f["semana"] == str(n)] for n in range(1, 7)]


def azar(umbral):
    minimo = ceil(umbral * CASOS / 100)
    fallas, casos = contar("noviembre", ())
    print(f"Con {CASOS} mensajes, ese umbral se alcanza con {minimo} fallas o más.")
    for texto, tasa in ((f"{porcentaje(fallas / casos)}, como en noviembre", fallas / casos), ("10 %", 0.1), ("20 %", 0.2), ("30 %", 0.3)):
        veces = sum(comb(CASOS, k) * tasa**k * (1 - tasa) ** (CASOS - k) for k in range(minimo, CASOS + 1))
        cuantas = "menos de 0,1" if veces < 0.0005 else "más de 99,9" if veces >= 0.9995 else f"{100 * veces:.1f}".replace(".", ",")
        print(f"  si el modelo falla el {texto}: en {cuantas} de cada 100 semanas")


def abrir():
    regla = leer_regla(TRABAJO / "regla.txt")
    destino = TRABAJO / "semanas"
    if destino.exists():
        sys.exit(f"Ya las abriste: están en {TRABAJO.name}/semanas/. La regla que vale es la que quedó en regla-anotada.txt.")
    (TRABAJO / "regla-anotada.txt").write_bytes((TRABAJO / "regla.txt").read_bytes())
    destino.mkdir()
    for n, filas in enumerate(guardadas(), 1):
        renglones = ["caso,grupo,esperado,salio", *(",".join((f["caso"], f["grupo"], f["esperado"], f["salio"])) for f in filas)]
        (destino / f"semana-{n}.csv").write_text("\n".join(renglones) + "\n", encoding="utf-8")
    print("Regla anotada:", ", ".join(f"{paso} desde {float(umbral):g} %".replace(".", ",") for paso, umbral in regla.items()))
    print(f"Las seis semanas están en {TRABAJO.name}/semanas/, de semana-1.csv a semana-6.csv.")


def problemas():
    """Lo que se anotó de las semanas, contra lo que dan los archivos y la regla."""
    if not (TRABAJO / "regla-anotada.txt").is_file():
        sys.exit("Todavía no abriste las semanas. Con la regla escrita: python3 semanas.py abrir")
    hoja, regla = leer_hoja(TRABAJO / "respuestas.txt"), leer_regla(TRABAJO / "regla-anotada.txt")
    fallas = [sum(map(falla, filas)) for filas in guardadas()]
    igual = leer_regla(TRABAJO / "regla.txt") == regla
    revisado = [("tu regla", None if igual else "cambió después de abrir las semanas. Vale la de regla-anotada.txt; la nueva es para las semanas que vienen")]
    for n, bien in enumerate(fallas, 1):
        dados = re.findall(r"\d+", hoja.get(f"semana-{n}", ""))
        revisado.append((f"semana-{n}", "está vacío" if not dados else None if int(dados[0]) == bien else "no son las fallas de esa semana"))
    for paso in PASOS:
        texto, bien = hoja.get(f"primera-{paso}", ""), primera(regla[paso], fallas)
        dados = {int(n) for n in re.findall(r"\d+", texto)}
        ninguna = bool(re.search(r"\b(ninguna|nunca|none|never|no)\b", texto))
        vale = dados == {bien} and not ninguna if bien else ninguna and not dados
        revisado.append((f"primera-{paso}", None if vale else "va el número de una semana, o ninguna" if len(dados) != 1 and not ninguna else "no es la primera semana que llega a ese umbral"))
    return revisado


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "azar":
        umbral = leer_umbral(sys.argv[2].strip()) or leer_umbral(sys.argv[2].strip().rstrip("% ") + " %")
        if umbral is None or not 0 < umbral <= 100:
            sys.exit("Va un por ciento, mayor que 0 y hasta 100. Por ejemplo: python3 semanas.py azar 30")
        azar(umbral)
    elif sys.argv[1:] == ["abrir"]:
        abrir()
    else:
        sys.exit(__doc__.strip())
