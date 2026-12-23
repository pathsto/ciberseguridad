"""Muestra los datos del caso. Solo lee archivos de esta carpeta.

  python3 mirar.py cola            los ocho avisos, un renglón por aviso
  python3 mirar.py aviso A3        un aviso completo
  python3 mirar.py buscar 10.7.1.12   los registros que nombran eso
  python3 mirar.py recorrer 1      tu ficha 1, con lo que cita y nada más

Agregá «en» al final para ver los textos en inglés.
"""
import csv
import json
import re
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parent
DATOS = LAB / "datos"
CON_TEXTO = ("equipos", "calendario", "pasos", "contactos")  # estos tienen versión en inglés
REGISTROS = ("flujos", "consultas", "archivos", "web", "prestamos") + CON_TEXTO
# Los nombres de los campos de una ficha, en los dos idiomas.
CAMPOS = {
    "aviso": "alert", "observado": "observed", "no_se_sabe": "unknown", "equipo": "host", "dueno": "owner",
    "registros": "records", "primer_paso": "first_step", "cierra": "close", "escala": "escalate",
}


def simple(texto):
    """Minúsculas y sin acentos, para comparar nombres."""
    return texto.lower().translate(str.maketrans("áéíóúüñ", "aeiouun"))


def archivo(nombre, en=False):
    return DATOS / (nombre + (".en" if en and nombre in CON_TEXTO else "") + ".csv")


def leer_registros(en=False):
    """Identificador -> (nombre del archivo, títulos, fila)."""
    todos = {}
    for nombre in REGISTROS:
        with open(archivo(nombre, en), encoding="utf-8", newline="") as entrada:
            titulos, *filas = csv.reader(entrada)
        for fila in filas:
            todos[fila[0]] = archivo(nombre, en).name, titulos, fila
    return todos


def leer_avisos(en=False):
    lineas = (DATOS / ("avisos.en.jsonl" if en else "avisos.jsonl")).read_text(encoding="utf-8").splitlines()
    return {f"A{n}": json.loads(linea) for n, linea in enumerate(lineas, 1)}


def identificadores(texto):
    """Los identificadores de un texto. «R03-R05», «R03-05», «R03 a R05» y «R03 to R05» son tres."""
    ids = []
    patron = r"\b([CEFGLPRTW])(\d\d?)(?:\s*(?:[-–—]|\ba\b|\bal\b|\bto\b)\s*\1(\d\d?)|[-–](\d\d?))?\b"
    for letra, desde, hasta, corto in re.findall(patron, texto, re.I):
        primero, ultimo = int(desde), int(hasta or corto or desde)
        for n in range(primero, max(primero, ultimo) + 1):
            ids.append(f"{letra.upper()}{n:02}")
    return list(dict.fromkeys(ids))


def leer_ficha(ruta):
    """Campo -> texto, y si la ficha está en inglés."""
    claves = {simple(clave): es for es, ingles in CAMPOS.items() for clave in (es, ingles)}
    ficha, actual, en = {}, None, False
    for linea in ruta.read_text(encoding="utf-8-sig").splitlines():
        if linea.lstrip().startswith("#"):
            continue
        titulo, dos_puntos, resto = linea.partition(":")
        clave = re.sub(r"[\s_]+", "_", simple(titulo.strip(" *-\t")))
        if dos_puntos and clave in claves:
            actual, linea = claves[clave], resto
            en = en or clave in CAMPOS.values()
            if actual in ficha:
                sys.exit(f"{ruta.name}: el campo «{titulo.strip()}» está dos veces. Dejá uno solo.")
            ficha[actual] = ""
        if actual:
            ficha[actual] = f"{ficha[actual]} {linea.strip()}".strip()
    return ficha, en


def mostrar(filas):
    """Las filas, agrupadas por archivo, debajo de sus títulos."""
    escribe, anterior = csv.writer(sys.stdout, lineterminator="\n"), None
    for nombre, titulos, fila in filas:
        if nombre != anterior:
            print(f"== {nombre}")
            escribe.writerow(titulos)
            anterior = nombre
        escribe.writerow(fila)


def cola(en):
    print("n   hora UTC  gravedad  origen -> destino                      firma")
    for n, a in leer_avisos(en).items():
        camino = f"{a['src_ip']} -> {a['dest_ip']}:{a['dest_port']}"
        print(f"{n}  {a['timestamp'][11:19]}  {a['alert']['severity']}         {camino:<37}  {a['alert']['signature']}")


def buscar(texto, en):
    # Los bordes evitan que 10.7.1.1 encuentre 10.7.1.12.
    patron = re.compile(r"(?<![\w.])" + re.escape(texto) + r"(?![\w]|\.\d)", re.I)
    halladas = [r for r in leer_registros(en).values() if any(patron.search(valor) for valor in r[2])]
    mostrar(halladas)
    print(f"{len(halladas)} registros" if not en else f"{len(halladas)} records")


def recorrer(numero, carpeta):
    ficha, en = leer_ficha(carpeta / f"ficha-{numero}.txt")
    registros = leer_registros(en)
    for es, ingles in CAMPOS.items():
        print(f"{ingles if en else es}: {ficha.get(es, '')}")
    citados = identificadores(" ".join(ficha.values()))
    print("\nLo que cita la ficha, y nada más:" if not en else "\nWhat the card cites, and nothing else:")
    mostrar(sorted((registros[i] for i in citados if i in registros), key=lambda r: r[0]))
    for i in citados:
        if i not in registros:
            print(f"{i}: no existe en datos/" if not en else f"{i}: not in datos/")


if __name__ == "__main__":
    dados = sys.argv[1:]
    en = len(dados) > 1 and dados[-1] == "en"
    dados = dados[:-1] if en else dados
    try:
        if dados == ["cola"]:
            cola(en)
        elif len(dados) == 2 and dados[0] == "aviso" and dados[1].upper() in leer_avisos():
            print(json.dumps(leer_avisos(en)[dados[1].upper()], ensure_ascii=False, indent=2))
        elif len(dados) == 2 and dados[0] == "buscar" and dados[1].strip():
            buscar(dados[1].strip(), en)
        elif len(dados) == 2 and dados[0] == "recorrer" and dados[1] in ("1", "2"):
            recorrer(dados[1], LAB / "trabajo")
        else:
            sys.exit(__doc__.strip())
    except OSError as error:
        sys.exit(f"No puedo leer un archivo: {error}")
