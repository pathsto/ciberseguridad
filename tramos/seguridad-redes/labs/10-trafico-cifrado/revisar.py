"""Arma trabajo/ y revisa lo que escribas ahí. Dice qué afirmación mirar, no la respuesta.

  python3 revisar.py preparar NUMERO CARPETA
  python3 revisar.py doce|ronda|todo CARPETA
"""
import hashlib
import re
import sys
import unicodedata
from pathlib import Path

import rondas

CATEGORIAS = {
    "probada": "probada", "probado": "probada", "proven": "probada", "proved": "probada",
    "compatible": "compatible",
    "sinevidencia": "sin", "sin": "sin", "withoutevidence": "sin", "noevidence": "sin", "without": "sin",
}
HOJA = """\
# Un renglón por afirmación:  número | categoría | líneas | qué dato falta
# Categorías: probada, compatible, sin evidencia
# Líneas: el id de los registros, por ejemplo F01 o F01 T01. En «sin evidencia» queda vacío.
# Qué dato falta: en las compatibles y en las que quedan sin evidencia.

# Parte 2. Las doce afirmaciones
{doce}
# Parte 4. La ronda
{ronda}"""

# Las líneas de cada conexión no son un secreto: se arman con las direcciones, los puertos y la hora.
CONEXIONES = {
    "A": "D01 F01 F02 T01", "B": "F03 F04 T02",
    "C": "F05 F06 F07 F08 D02 T03 X01", "D": "D03 F09 F10 T04 E01 E02",
}
DE_QUIEN = dict(zip(range(1, 13), "BACDACBBACDD"))  # la conexión de la que habla cada afirmación
# Las respuestas de las doce van como huellas, para no leerlas sin querer.
HUELLAS = {
    1: "39186e2ce5 46918e7ae6 8e55b43c9c c3784c289c",
    2: "4232e98cc1 aa847f7609",
    3: "7473681fd9 b47ae7f635",
    4: "43aa5556d9 e3ed62473e",
    5: "72ce955183",
    6: "12c7212f33 16c9211887",
    7: "615b3cf9b9 de6ba481c4",
    8: "1d3f6a2565",
    9: "bd67a92f4a d3e13e4d04",
    10: "93d20279f7",
    11: "81c4b76804 8e3f796071",
    12: "1c1d134ec2 424d2b978b 5001d1f74c c620a1ba2f",
}


def huella(*partes):
    return hashlib.sha256("|".join(map(str, ("acordeones", *partes))).encode()).hexdigest()[:10]


def pelar(texto):
    sin_tildes = unicodedata.normalize("NFD", texto.lower())
    return re.sub(r"[^a-z0-9]", "", sin_tildes)


def leer_hoja(carpeta):
    dadas = {}
    for linea in (carpeta / "respuestas.txt").read_text(encoding="utf-8-sig").splitlines():
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        partes = [p.strip() for p in linea.strip().strip("|").split("|", 3)]
        numero = re.fullmatch(r"(R?)0*(\d+)\.?", partes[0], re.I)
        if not numero or len(partes) < 2:
            sys.exit(f"No entiendo este renglón de respuestas.txt:\n  {linea}\nVa así: 1 | categoría | líneas | qué dato falta")
        clave = numero[1].upper() + numero[2]
        if clave in dadas:
            sys.exit(f"La afirmación {clave} está dos veces en respuestas.txt. Dejá una sola.")
        partes += [""] * (4 - len(partes))
        citas = [f"{letra.upper()}{int(n):02d}" for letra, n in re.findall(r"\b([A-Za-z])0*(\d+)\b", partes[2])]
        dadas[clave] = partes[1], citas, partes[3]
    return dadas


def revisar(dada, categoria_bien, linea_sirve, propias, existe):
    """Devuelve qué hay que mirar, o None si está bien."""
    if dada is None or not dada[0]:
        return "falta."
    escrita, citas, falta = dada
    categoria = CATEGORIAS.get(pelar(escrita))
    if categoria is None:
        return f"no entiendo «{escrita}». Va probada, compatible o sin evidencia."
    desconocidas = [c for c in citas if not existe(c)]
    if desconocidas:
        return f"no hay ningún registro {', '.join(desconocidas)}."
    if not categoria_bien(categoria):
        return "revisá la categoría. ¿Qué línea lo dice, o al menos te haría pensar en eso?"
    if categoria != "sin":
        if not citas:
            return "falta la línea que la sostiene." if categoria == "probada" else "falta la línea que apunta a eso."
        ajenas = [c for c in citas if c not in propias]
        if ajenas:
            return f"{', '.join(ajenas)} es de otra conexión. Compará direcciones, puertos y hora."
        if not any(linea_sirve(c) for c in citas):
            return "la categoría está bien, pero esa línea no alcanza. ¿Hay otra que hable de esto mismo?"
    if categoria != "probada" and len(pelar(falta)) < 3:
        return "falta escribir qué dato la decidiría."
    return None


def informar(titulo, problemas):
    for clave, problema in problemas:
        if problema:
            print(f"Afirmación {clave}: {problema}")
    bien = not any(p for _, p in problemas)
    print(f"{titulo}: todo coincide." if bien else f"{titulo}: todavía no coincide.")
    if bien:
        print("Qué dato falta no se corrige solo: comparalo con la solución.")
    return bien


def revisar_doce(carpeta):
    dadas = leer_hoja(carpeta)
    todas = " ".join(CONEXIONES.values()).split()
    problemas = []
    for n in range(1, 13):
        problemas.append((n, revisar(
            dadas.get(str(n)),
            lambda categoria: huella(n, categoria) in HUELLAS[n],
            lambda linea: huella(n, linea) in HUELLAS[n],
            CONEXIONES[DE_QUIEN[n]].split(), todas.__contains__)))
    return informar("Las doce", problemas)


def revisar_ronda(carpeta):
    dadas = leer_hoja(carpeta)
    tablas, afirmaciones, _ = rondas.armar(int((carpeta / "numero.txt").read_text(encoding="utf-8")))
    todas = [fila["id"] for filas in tablas.values() for fila in filas]
    problemas = []
    for n, a in enumerate(afirmaciones, 1):
        problemas.append((f"R{n}", revisar(
            dadas.get(f"R{n}"), a["categoria"].__eq__, a["lineas"].__contains__, a["propias"], todas.__contains__)))
    return informar("La ronda", problemas)


def preparar(numero, carpeta):
    (carpeta / "ronda").mkdir(parents=True)
    (carpeta / "numero.txt").write_text(f"{numero}\n", encoding="utf-8")
    (carpeta / "respuestas.txt").write_text(HOJA.format(
        doce="".join(f"{n} | | |\n" for n in range(1, 13)), ronda="".join(f"R{n} | | |\n" for n in range(1, 7))), encoding="utf-8")
    rondas.guardar(numero, carpeta / "ronda")
    print(f"Ronda {numero} lista en {carpeta}/")


if __name__ == "__main__":
    que, carpeta = sys.argv[1], Path(sys.argv[-1])
    if que == "preparar":
        preparar(int(sys.argv[2]), carpeta)
    else:
        partes = {"doce": [revisar_doce], "ronda": [revisar_ronda], "todo": [revisar_doce, revisar_ronda]}
        try:
            resultados = [parte(carpeta) for parte in partes[que]]
        except (OSError, UnicodeDecodeError) as error:
            sys.exit(f"No puedo leer lo que hay en {carpeta}/: {error}")
        sys.exit(0 if all(resultados) else 1)
