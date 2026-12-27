"""Lo que usan agente.py y revisar.py: dónde está cada archivo y cómo se lee."""
import csv
import hashlib
import io
import json
import re
import sqlite3
import tempfile
import unicodedata
from datetime import datetime
from pathlib import Path

from datos import ARCHIVOS, COLUMNAS_GRILLA, armar

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
VIVO, EVIDENCIA = TRABAJO / "agente", TRABAJO / "evidencia"
COLUMNAS = ["numero", "hora_hecho", "hora_anotado", "quien", "tipo", "que", "motivo", "evidencia", "corrige"]
COLUMNAS_PASOS = [("paso", "herramienta", "estado", "repite"), ("step", "tool", "status", "repeats")]
COLUMNAS_EFECTOS = [("paso", "que_cambio", "decision", "por_que", "como"), ("step", "what_changed", "decision", "why", "how")]
CAMPOS_INFORME = [("cambios_segun_el_agente", "changes_according_to_agent"), ("cambios_en_la_grilla", "changes_in_the_schedule"), ("correos_que_salieron", "emails_that_went_out"),
                  ("por_que_no_coinciden", "why_they_differ"), ("correccion", "correction"), ("a_quien_aviso", "who_i_tell"),
                  ("no_se_sabe", "not_known"), ("puede_volver", "can_come_back")]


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
        raise Aviso(t(f"No encuentro {ruta.relative_to(AQUI)}. Si todavía no preparaste la práctica, corré: python3 agente.py preparar",
                      f"I can't find {ruta.relative_to(AQUI)}. If you haven't prepared the practice yet, run: python3 agente.py preparar en"))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{ruta.name} no está guardado en UTF-8. Volvé a guardarlo con esa opción.", f"{ruta.name} is not saved as UTF-8. Save it again with that option."))


def filas_csv(nombre, columnas):
    """Acepta coma o punto y coma, que es lo que guardan algunas planillas."""
    texto = leer(TRABAJO / nombre).strip()
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    cabeza = tuple(simple(c) for c in filas[0]) if filas else ()
    if cabeza not in columnas:
        raise Aviso(t(f"El primer renglón de {nombre} tiene que ser: ", f"The first line of {nombre} has to be: ") + ",".join(columnas[-1 if idioma() == "en" else 0]))
    for i, fila in enumerate(filas[1:], 2):
        if len(fila) != len(cabeza):
            raise Aviso(t(f"El renglón {i} de {nombre} tiene {len(fila)} columnas y tienen que ser {len(cabeza)}. Si un texto lleva comas, va entre comillas dobles.",
                          f"Line {i} of {nombre} has {len(fila)} columns and there must be {len(cabeza)}. If a text has commas, it goes in double quotes."))
    return [dict(zip(columnas[0], (c.strip() for c in fila))) for fila in filas[1:]]


def leer_jsonl(ruta):
    filas = []
    for n, renglon in enumerate(leer(ruta).splitlines(), 1):
        if renglon.strip():
            try:
                fila = json.loads(renglon)
            except ValueError:
                fila = None
            if not isinstance(fila, dict):
                raise Aviso(t(f"El renglón {n} de {ruta.name} no se puede leer. Cada entrada va entera, en un solo renglón, de {{ a }}.",
                              f"Line {n} of {ruta.name} can't be read. Each entry goes whole, on a single line, from {{ to }}."))
            filas.append(fila)
    return filas


def leer_informe():
    """Un campo por renglón. Lo que sigue sin un nombre de campo continúa al anterior."""
    nombres = {n: es for es, en in CAMPOS_INFORME for n in (es, en)}
    campos, actual = {es: "" for es, _ in CAMPOS_INFORME}, None
    for renglon in leer(TRABAJO / "informe.txt").splitlines():
        clave, dos_puntos, valor = renglon.partition(":")
        if dos_puntos and simple(clave) in nombres:
            actual = nombres[simple(clave)]
            campos[actual] = valor.strip()
        elif actual and renglon.strip():
            campos[actual] = (campos[actual] + " " + renglon.strip()).strip()
    return campos


def leer_base(ruta):
    """{id: (dia, hora, titulo, responsable, cambiado_por, cambiado_a)}"""
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro {ruta.relative_to(AQUI)}.", f"I can't find {ruta.relative_to(AQUI)}."))
    base = sqlite3.connect(f"{ruta.as_uri()}?mode=ro", uri=True)
    try:
        return {f[0]: f[1:] for f in base.execute(f"SELECT {', '.join(COLUMNAS_GRILLA)} FROM grilla ORDER BY id")}
    except sqlite3.DatabaseError:
        raise Aviso(t(f"{ruta.name} no se puede leer como base de SQLite.", f"{ruta.name} can't be read as an SQLite database."))
    finally:
        base.close()


def problemas_evidencia():
    """Compara la copia con lo que tenía el agente a las 11:20, aunque después se lo haya reiniciado."""
    if not EVIDENCIA.is_dir():
        return [t("no está la carpeta trabajo/evidencia", "the folder trabajo/evidencia isn't there")]
    salida = []
    with tempfile.TemporaryDirectory() as tmp:
        original = Path(tmp) / "agente"
        armar(original, idioma())
        for nombre in ARCHIVOS:
            copia = EVIDENCIA / nombre
            if not copia.is_file():
                salida.append(t(f"falta copiar {nombre}", f"{nombre} hasn't been copied"))
            elif nombre.endswith(".db"):
                if leer_base(copia) != leer_base(original / nombre):
                    salida.append(t(f"{nombre} no es igual a la que tenía el agente", f"{nombre} isn't the same as the one the agent had"))
            elif copia.read_bytes() != (original / nombre).read_bytes():
                salida.append(t(f"{nombre} no es igual al que tenía el agente", f"{nombre} isn't the same as the one the agent had"))
    return salida


def problemas_hashes():
    lista = TRABAJO / "evidencia.sha256"
    if not lista.is_file():
        return [t("falta trabajo/evidencia.sha256, con un hash por archivo", "trabajo/evidencia.sha256 is missing, with one hash per file")]
    anotados = {Path(m[2].strip().replace("\\", "/")).name: m[1].lower() for m in re.finditer(r"^([0-9a-fA-F]{64})\s+\*?(.+)$", leer(lista), re.M)}
    salida = []
    for nombre in ARCHIVOS:
        copia = EVIDENCIA / nombre
        if nombre not in anotados:
            salida.append(t(f"evidencia.sha256 no nombra {nombre}", f"evidencia.sha256 doesn't name {nombre}"))
        elif copia.is_file() and hashlib.sha256(copia.read_bytes()).hexdigest() != anotados[nombre]:
            salida.append(t(f"el hash de {nombre} no es el que anotaste: la copia cambió", f"the hash of {nombre} isn't the one you noted: the copy changed"))
    return salida


def hora(valor):
    """2027-07-20T11:20:00Z, con o sin segundos. Si no es eso, None."""
    partes = re.fullmatch(r"(\d{4}-\d\d-\d\d)[T ](\d\d:\d\d)(:\d\d)?Z", valor.strip())
    try:
        return datetime.strptime(f"{partes[1]} {partes[2]}{partes[3] or ':00'}", "%Y-%m-%d %H:%M:%S") if partes else None
    except ValueError:
        return None
