"""Lo que usan disco.py y revisar.py: dónde está cada archivo y cómo se lee."""
import csv
import hashlib
import io
import json
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO, EJEMPLO = AQUI / "trabajo", AQUI / "ejemplo"
ORIGINAL, COPIA, OTRA = (TRABAJO / f"{n}.img" for n in ("original", "copia", "otra"))
MONTAJES = ["escribir", "ro", "noload", "directo"]
COLUMNAS = ["copia", "predigo_cambio", "motivo", "cambio"]
FICHA = ["original", "copia", "programa", "hora_inicio", "hora_fin", "hash_original_antes", "hash_copia", "hash_original_despues", "quien"]
DIFERENCIAS = ["bytes_distintos", "primera_posicion", "ultima_posicion", "se_puede_afirmar", "no_se_puede_afirmar"]
BLOQUE = 4096
SI, NO = {"si", "s", "yes", "y"}, {"no", "n"}


class Aviso(Exception):
    """Algo que quien estudia puede arreglar: se muestra sin el detalle del programa."""


def idioma():
    archivo = TRABAJO / "idioma.txt"
    return "en" if archivo.is_file() and archivo.read_text(encoding="utf-8").strip() == "en" else "es"


def t(es, en):
    return en if idioma() == "en" else es


def simple(texto):
    """Sin acentos, sin mayúsculas y con los espacios de a uno."""
    sin = unicodedata.normalize("NFD", texto.lower())
    return " ".join("".join(c for c in sin if unicodedata.category(c) != "Mn").split())


def si_no(valor):
    """True, False o None si no es ninguna de las dos."""
    palabra = simple(valor).strip(" .,;")
    return True if palabra in SI else False if palabra in NO else None


def sha256(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def exigir(ruta, como):
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro trabajo/{ruta.name}. {como[0]}", f"I can't find trabajo/{ruta.name}. {como[1]}"))
    return ruta


def leer_inicio():
    """Lo que el laboratorio anotó al crear el original."""
    ruta = exigir(TRABAJO / "inicio.json", ("Primero corré: python3 disco.py crear", "First run: python3 disco.py crear en"))
    return json.loads(ruta.read_text(encoding="utf-8"))


def journal_pendiente(ruta):
    """True si ext4 tiene anotado que quedan cambios por completar. Es la marca «needs_recovery» del superbloque."""
    with ruta.open("rb") as archivo:
        archivo.seek(1024 + 0x60)
        return bool(int.from_bytes(archivo.read(4), "little") & 0x4)


def texto_de(nombre):
    ruta = exigir(TRABAJO / nombre, ("Es uno de los archivos que deja disco.py.", "It is one of the files that disco.py leaves."))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{nombre} no está guardado en UTF-8. Volvé a guardarlo con esa opción.", f"{nombre} is not saved as UTF-8. Save it again with that option."))


def leer_campos(nombre, campos):
    """{campo: valor} de renglones «campo: valor». Lo que sigue sin campo se suma al anterior."""
    datos, ultimo = {}, None
    for renglon in texto_de(nombre).splitlines():
        if renglon.lstrip().startswith("#") or not renglon.strip():
            continue
        clave, dos_puntos, valor = renglon.partition(":")
        clave = simple(clave).replace(" ", "_")
        if dos_puntos and clave in campos:
            if clave in datos:
                raise Aviso(t(f"{nombre}: «{clave}» está dos veces.", f"{nombre}: “{clave}” appears twice."))
            datos[clave], ultimo = valor.strip(), clave
        elif ultimo:
            datos[ultimo] = f"{datos[ultimo]} {renglon.strip()}".strip()
    for campo in campos:
        if campo not in datos:
            raise Aviso(t(f"{nombre}: falta el renglón «{campo}:».", f"{nombre}: the line “{campo}:” is missing."))
    return datos


def leer_montajes(nombre="montajes.csv"):
    """{copia: fila}. Acepta coma o punto y coma, que es lo que guardan algunas planillas."""
    texto = texto_de(nombre).strip()
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or [simple(c) for c in filas[0]] != COLUMNAS:
        raise Aviso(t(f"El primer renglón de {nombre} tiene que ser: ", f"The first line of {nombre} has to be: ") + ",".join(COLUMNAS))
    tabla = {}
    for fila in filas[1:]:
        copia = simple(fila[0]).replace("trabajo/", "").replace(".img", "")
        if copia not in MONTAJES:
            raise Aviso(t(f"No conozco la copia «{fila[0]}». Son: ", f"I don't know the copy “{fila[0]}”. They are: ") + ", ".join(MONTAJES))
        if len(fila) != len(COLUMNAS):
            raise Aviso(t(f"El renglón de «{copia}» tiene {len(fila)} columnas y tienen que ser 4. Un texto con comas va entre comillas dobles.",
                          f"The line for “{copia}” has {len(fila)} columns and there must be 4. A text with commas goes in double quotes."))
        if copia in tabla:
            raise Aviso(t(f"«{copia}» está dos veces.", f"“{copia}” appears twice."))
        tabla[copia] = {c: v.strip() for c, v in zip(COLUMNAS, fila)}
    for copia in MONTAJES:
        if copia not in tabla:
            raise Aviso(t(f"Falta el renglón de «{copia}».", f"The line for “{copia}” is missing."))
    return tabla


def distintos(una, otra):
    """Posiciones de los bytes distintos, contadas desde 1, como las muestra cmp -l."""
    a, b = una.read_bytes(), otra.read_bytes()
    if len(a) != len(b):
        raise Aviso(t(f"{una.name} y {otra.name} no tienen el mismo tamaño.", f"{una.name} and {otra.name} are not the same size."))
    salida = []
    for i in range(0, len(a), BLOQUE):
        if a[i:i + BLOQUE] != b[i:i + BLOQUE]:
            salida += [i + j + 1 for j, (x, y) in enumerate(zip(a[i:i + BLOQUE], b[i:i + BLOQUE])) if x != y]
    return salida
