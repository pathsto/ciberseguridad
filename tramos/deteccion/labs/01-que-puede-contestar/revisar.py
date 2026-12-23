"""Compara respuestas.txt y otra.txt con las bases. Trae la solución: abrilo después de terminar la práctica."""
import re
import sqlite3
import sys
from datetime import datetime, timedelta
from pathlib import Path

CAMPOS = {"nunca": ("fuente", "equipo"), "sin-datos": ("fuente", "equipo", "desde", "hasta"),
          "tranquilas": ("fuente", "equipo", "desde", "hasta"), "tarde": ("fuente", "equipo", "desde", "hasta"),
          "repetido": ("fuente", "equipo", "hora", "lineas")}


def siguiente(hora):
    return (datetime.strptime(hora, "%Y-%m-%dT%H") + timedelta(hours=1)).strftime("%Y-%m-%dT%H")


def buscar(base):
    """Los problemas de una base, contados fila por fila. None si no hay."""
    con = sqlite3.connect(Path(base).resolve().as_uri() + "?mode=ro", uri=True)
    esperados = con.execute("SELECT fuente, equipo, desde FROM esperados").fetchall()
    horas = [h for h, in con.execute("SELECT hora FROM horas ORDER BY hora")]
    filas = con.execute("SELECT fuente, equipo, hora, hora_llegada, accion, repite FROM eventos").fetchall()
    con.close()
    senales, eventos, tarde, repetido, vistos = set(), set(), {}, {}, set()
    for fuente, equipo, hora, llegada, accion, repite in filas:
        clave = (fuente, equipo, hora[:13])
        vistos.add(clave[:2])
        if repite is not None:
            repetido[clave] = repetido.get(clave, 0) + 1
            continue
        (senales if accion == "señal" else eventos).add(clave)
        demora = datetime.strptime(llegada, "%Y-%m-%dT%H:%M:%SZ") - datetime.strptime(hora, "%Y-%m-%dT%H:%M:%SZ")
        if demora > timedelta(hours=2):
            tarde.setdefault(clave[:2], set()).add(clave[2])

    def tramo(por_par):
        if not por_par:
            return None
        (par, encontradas), = por_par.items()
        encontradas = sorted(encontradas)
        assert len(encontradas) == horas.index(encontradas[-1]) - horas.index(encontradas[0]) + 1
        return (*par, encontradas[0], siguiente(encontradas[-1]))

    huecos, tranquilas = {}, {}
    for fuente, equipo, desde in esperados:
        for h in horas:
            clave = (fuente, equipo, h)
            if h < desde or clave[:2] not in vistos:
                continue
            if clave not in senales:
                huecos.setdefault(clave[:2], set()).add(h)
            elif clave not in eventos and equipo == "archivos":
                tranquilas.setdefault(clave[:2], set()).add(h)
    nunca = [(f, e) for f, e, _ in esperados if (f, e) not in vistos]
    repetidos = [(*clave, str(n)) for clave, n in repetido.items()]
    assert len(nunca) < 2 and len(repetidos) < 2
    return {"nunca": nunca[0] if nunca else None, "sin-datos": tramo(huecos), "tranquilas": tramo(tranquilas),
            "tarde": tramo(tarde), "repetido": repetidos[0] if repetidos else None}


def leer(archivo):
    """Las respuestas escritas: {clave: lista de datos}. Acepta varias formas de escribir la hora."""
    try:
        texto = archivo.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError):
        sys.exit(f"No puedo leer {archivo}: tiene que ser un archivo de texto en UTF-8.")
    escritas = {}
    for renglon in texto.splitlines():
        renglon = renglon.split("#")[0].strip().lower()
        renglon = re.sub(r"(\d{4}-\d\d-\d\d)[t ]+(\d\d)(:00)?(:00)?(?![\d:])z?", r"\1T\2", renglon)
        renglon = re.sub(r"(\d{4}-\d\d-\d\d)T24\b",
                         lambda m: siguiente(m[1] + "T23"), renglon)
        partes = re.sub(r"^sin datos\b", "sin-datos", renglon).replace(",", " ").replace(";", " ").split()
        partes = [p for p in partes if p not in ("|", "-", "a")]
        if partes and partes[0].rstrip(":") in CAMPOS:
            clave = partes[0].rstrip(":")
            if clave in escritas:
                sys.exit(f"{archivo.name}: «{clave}» está dos veces. Dejá una sola línea.")
            datos = partes[1:]
            if clave == "repetido" and datos and datos[-1] in ("líneas", "lineas", "lines"):
                datos.pop()
            escritas[clave] = datos
    return escritas


def revisar(nombre, archivo, base):
    escritas, bien = leer(archivo), True
    for clave, correcta in buscar(base).items():
        datos, aviso = escritas.get(clave, []), None
        if not datos or "?" in datos:
            aviso = "falta."
        elif datos in (["ninguno"], ["ninguna"], ["none"]):
            aviso = None if correcta is None else "hay uno. Volvé a contar."
        elif len(datos) != len(CAMPOS[clave]):
            aviso = "tiene que llevar " + ", ".join(CAMPOS[clave]) + "."
        elif correcta is None:
            aviso = "en esta base no hay ninguno que cumpla la definición."
        else:
            mal = [c for c, escrito, real in zip(CAMPOS[clave], datos, correcta) if escrito != real]
            if mal:
                aviso = "revisá " + ", ".join(mal) + "."
                if mal == ["hasta"] and re.fullmatch(r"\d{4}-\d\d-\d\dT([01]\d|2[0-3])", datos[3]) \
                        and siguiente(datos[3]) == correcta[3]:
                    aviso += " «hasta» es la primera hora que ya no tiene el problema."
        if aviso:
            bien = False
            print(f"{nombre}, {clave}: {aviso}")
    if bien:
        print(f"{nombre}: todo coincide.")
    return bien


def main():
    que, carpeta = sys.argv[1], Path(sys.argv[2])
    resultados = []
    if que != "otra":
        resultados.append(revisar("Semana", carpeta / "respuestas.txt", carpeta / "semana.db"))
    if que != "semana":
        resultados.append(revisar("Otra semana", carpeta / "otra.txt", carpeta / "otra.db"))
    sys.exit(0 if all(resultados) else 1)


if __name__ == "__main__":
    main()
