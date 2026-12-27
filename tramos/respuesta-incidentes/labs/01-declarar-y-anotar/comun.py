"""Lo que usan radio.py y revisar.py: dónde está cada archivo y cómo se lee."""
import csv
import io
import re
import unicodedata
from datetime import datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TEXTOS = AQUI / "textos"
TRABAJO = AQUI / "trabajo"
NIVELES = ["alto", "medio", "bajo"]
PERSONAS = ["marta", "ivan", "lucia"]
CAMPOS = ["hora", "se sabe", "desde", "estado", "nivel", "fila", "dirige", "proximo control", "para cerrar"]
COLUMNAS = ["numero", "hora_hecho", "hora_anotado", "quien", "tipo", "que", "motivo", "evidencia", "corrige"]
MOMENTOS = [(caso, momento) for momento in (1, 2, 3) for caso in (1, 2, 3, 4)]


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


def leer(ruta):
    if not ruta.is_file():
        nombre = ruta.relative_to(AQUI).as_posix()
        if ruta.parent == TRABAJO:
            raise Aviso(t(f"No encuentro {nombre}. Si no lo hiciste, corré: python3 radio.py preparar",
                          f"I can't find {nombre}. If you haven't done it, run: python3 radio.py preparar en"))
        raise Aviso(t(f"No encuentro {nombre}.", f"I can't find {nombre}."))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{ruta.name} no está guardado en UTF-8. Volvé a guardarlo con esa opción.",
                      f"{ruta.name} is not saved as UTF-8. Save it again with that option."))


def texto(nombre):
    """Un texto de la clase, en el idioma de la práctica."""
    return leer(TEXTOS / f"{nombre}{'.en' if idioma() == 'en' else ''}.txt")


def bloques(contenido):
    """De «[título]» y sus renglones a {título: [renglones]}, sin los comentarios (#)."""
    salida, actual = {}, None
    for renglon in contenido.splitlines():
        renglon = renglon.strip()
        if not renglon or renglon.startswith("#"):
            continue
        titulo = re.fullmatch(r"\[(.+)\]", renglon)
        if titulo:
            actual = simple(titulo[1])
            if actual in salida:
                raise Aviso(t(f"El título [{titulo[1]}] está dos veces.", f"The title [{titulo[1]}] appears twice."))
            salida[actual] = []
        elif actual is None:
            raise Aviso(t(f"Este renglón está antes del primer título: {renglon}", f"This line comes before the first title: {renglon}"))
        else:
            salida[actual].append(renglon)
    return salida


def pares(renglones, claves):
    """Renglones «clave: valor». Un renglón sin clave conocida sigue al anterior."""
    datos, ultima = {}, None
    for renglon in renglones:
        clave, dos_puntos, valor = renglon.partition(":")
        if dos_puntos and claves(simple(clave)):
            ultima = simple(clave)
            if ultima in datos:
                raise Aviso(t(f"«{clave.strip()}» está dos veces en el mismo bloque.", f"“{clave.strip()}” appears twice in the same block."))
            datos[ultima] = valor.strip()
        elif ultima:
            datos[ultima] = f"{datos[ultima]} {renglon}".strip()
        else:
            raise Aviso(t(f"No entiendo este renglón: {renglon}", f"I don't understand this line: {renglon}"))
    return datos


def leer_tabla(contenido):
    """{nivel: {filas: {id: texto}, se suma, corte, revisar}}"""
    partes = bloques(contenido)
    tabla = {}
    for nivel in NIVELES:
        datos = pares(partes.get(nivel, []),
                      lambda c: c in ("se suma", "corte", "revisar") or re.fullmatch(r"(alto|medio|bajo)-\d+", c))
        tabla[nivel] = {"filas": {k: v for k, v in datos.items() if re.search(r"-\d+$", k)},
                        **{k: datos.get(k, "") for k in ("se suma", "corte", "revisar")}}
    return tabla


def minutos(valor):
    numero = re.search(r"\d+", valor)
    return int(numero[0]) if numero else 0


def problemas_tabla(tabla):
    salida = []
    for nivel, datos in tabla.items():
        propias = [k for k, v in datos["filas"].items() if v]
        if not propias:
            salida.append(t(f"[{nivel}] no tiene ninguna fila completa, como `{nivel}-1: …`", f"[{nivel}] has no complete row, such as `{nivel}-1: …`"))
        for fila in datos["filas"]:
            if not fila.startswith(nivel):
                salida.append(t(f"{fila} está adentro de [{nivel}]", f"{fila} is inside [{nivel}]"))
        for campo in ("se suma", "corte"):
            if not datos[campo]:
                salida.append(t(f"[{nivel}] falta «{campo}»", f"[{nivel}] “{campo}” is missing"))
        if not minutos(datos["revisar"]):
            salida.append(t(f"[{nivel}] falta «revisar», en minutos y en cifras", f"[{nivel}] “revisar” is missing, in minutes and in figures"))
    return salida


def leer_declaraciones(contenido):
    salida = {}
    for titulo, renglones in bloques(contenido).items():
        numeros = re.fullmatch(r"caso ([1-4]), momento ([1-3])", titulo)
        if not numeros:
            raise Aviso(t(f"No conozco el título [{titulo}].", f"I don't know the title [{titulo}]."))
        salida[int(numeros[1]), int(numeros[2])] = pares(renglones, lambda c: c in CAMPOS)
    return salida


def hora(valor):
    """2027-06-08T12:10:00Z, con o sin segundos. Si no es eso, None."""
    partes = re.fullmatch(r"(\d{4}-\d\d-\d\d)[T ](\d\d:\d\d)(:\d\d)?Z", valor.strip())
    if not partes:
        return None
    try:
        return datetime.strptime(f"{partes[1]} {partes[2]}{partes[3] or ':00'}", "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None


def leer_casos():
    salida = {}
    for parte in re.split(r"\n(?=\[)", texto("casos").strip()):
        cabeza, cuerpo = parte.split("\n", 1)
        n = re.match(r"\[caso (\d), momento (\d)\] (\S+)", cabeza)
        salida[int(n[1]), int(n[2])] = (n[3], cuerpo.strip())
    return salida


def leer_chat():
    """{mXX: (hora UTC, quién, texto)}. El chat muestra la hora de la radio, UTC−3."""
    salida = {}
    for renglon in texto("chat").splitlines():
        n = re.match(r"(m\d\d) (\d\d:\d\d) ([\w-]+): (.*)", renglon)
        local = datetime.strptime(f"2027-06-10 {n[2]}", "%Y-%m-%d %H:%M")
        salida[n[1]] = (local + timedelta(hours=3), n[3], n[4])
    return salida


def leer_bitacora(contenido):
    """Una lista de filas. Acepta coma o punto y coma, que es lo que guardan algunas planillas."""
    primera = contenido.lstrip().split("\n", 1)[0]
    filas = list(csv.reader(io.StringIO(contenido.strip()), delimiter=";" if primera.count(";") > primera.count(",") else ","))
    if not filas or [simple(c) for c in filas[0]] != COLUMNAS:
        raise Aviso(t("El primer renglón de bitacora.csv tiene que ser: ", "The first line of bitacora.csv has to be: ") + ",".join(COLUMNAS))
    salida = []
    for i, fila in enumerate(filas[1:], 2):
        if not any(c.strip() for c in fila):
            continue
        if len(fila) != len(COLUMNAS):
            raise Aviso(t(f"El renglón {i} de bitacora.csv tiene {len(fila)} columnas y tienen que ser 9. Si un texto lleva comas, va entre comillas dobles.",
                          f"Line {i} of bitacora.csv has {len(fila)} columns and there must be 9. If a text has commas, it goes in double quotes."))
        salida.append(dict(zip(COLUMNAS, (c.strip() for c in fila))))
    return salida
