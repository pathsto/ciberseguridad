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
COLUMNAS = ["numero", "hora_hecho", "hora_anotado", "quien", "tipo", "que", "motivo", "evidencia", "corrige"]
HORAS = {1: "2027-10-14T12:30:00Z", 2: "2027-10-14T15:10:00Z", 3: "2027-10-14T18:40:00Z"}
HORA_PISTA = "2027-10-14T17:00:00Z"
GRUPOS = ["equipo", "direccion", "usuarios"]
RENGLONES = ["pasa", "afecta", "hacer", "no sabemos", "proximo"]
INGLES = {"equipo": "team", "direccion": "management", "usuarios": "users", "publico": "public",
          "canal": "channel", "corrige": "corrects", "pasa": "what", "afecta": "affects", "hacer": "do",
          "no sabemos": "unknown", "proximo": "next"}
CASTELLANO = {v: k for k, v in INGLES.items()}


class Aviso(Exception):
    """Algo que quien estudia puede arreglar: se muestra sin el detalle del programa."""


def idioma():
    archivo = TRABAJO / "idioma.txt"
    return "en" if archivo.is_file() and archivo.read_text(encoding="utf-8").strip() == "en" else "es"


def t(es, en):
    return en if idioma() == "en" else es


def nombre(clave):
    """El nombre de un renglón o de un grupo, en el idioma de la práctica."""
    return t(clave, INGLES[clave])


def simple(texto):
    """Sin acentos, sin mayúsculas y con los espacios de a uno."""
    sin = unicodedata.normalize("NFD", texto.lower().replace("’", "'"))
    return " ".join("".join(c for c in sin if unicodedata.category(c) != "Mn").split())


def leer(ruta):
    if not ruta.is_file():
        falta = ruta.relative_to(AQUI).as_posix()
        raise Aviso(t(f"No encuentro {falta}. Mirá en la consigna qué comando lo crea.",
                      f"I can't find {falta}. See in the instructions which command creates it."))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{ruta.name} no está guardado en UTF-8. Volvé a guardarlo con esa opción.",
                      f"{ruta.name} is not saved as UTF-8. Save it again with that option."))


def texto(archivo):
    """Un texto de la clase, en el idioma de la práctica: «canales.txt» o «canales.en.txt»."""
    base, tipo = archivo.split(".")
    return leer(TEXTOS / f"{base}{'.en' if idioma() == 'en' else ''}.{tipo}")


def hora(valor):
    return datetime.strptime(valor, "%Y-%m-%dT%H:%M:%SZ")


def bitacora(archivo, hasta):
    """{numero: entrada}, solo con lo que ya estaba anotado a esa hora."""
    salida = {}
    for fila in csv.DictReader(io.StringIO(texto(archivo))):
        if hora(fila["hora_anotado"]) <= hora(hasta):
            salida[int(fila["numero"])] = fila
    return salida


def como_csv(entradas):
    salida = io.StringIO()
    escribe = csv.DictWriter(salida, COLUMNAS, lineterminator="\n")
    escribe.writeheader()
    escribe.writerows(entradas)
    return salida.getvalue()


def mostrar(entrada):
    """Una entrada en dos o tres renglones. Las horas, en UTC, como en la bitácora."""
    paso, anotado = entrada["hora_hecho"][11:16], entrada["hora_anotado"][11:16]
    antes = "" if paso == anotado else t(f", pasó {paso}", f", happened {paso}")
    corrige = t(f" (corrige la {entrada['corrige']})", f" (corrects {entrada['corrige']})") if entrada["corrige"] else ""
    salida = f"[{entrada['numero']}] {anotado}{antes}  {entrada['quien']}, {entrada['tipo']}{corrige}\n     {entrada['que']}"
    if entrada["motivo"]:
        salida += f"\n     {t('motivo', 'reason')}: {entrada['motivo']}"
    return salida


def leer_avisos(contenido, grupos):
    """De «[equipo]» y sus renglones «pasa: …» a {grupo: {renglón: texto}}. Un renglón sin nombre sigue al anterior."""
    salida, actual, ultima = {}, None, None
    claves = ["canal", "corrige", *RENGLONES]
    for renglon in contenido.splitlines():
        renglon = renglon.strip()
        if not renglon or renglon.startswith("#"):
            continue
        titulo = re.fullmatch(r"\[([^\d\]]+)\]", renglon)
        if titulo:
            actual = CASTELLANO.get(simple(titulo[1]), simple(titulo[1]))
            if actual not in grupos:
                raise Aviso(t(f"No conozco el título [{titulo[1]}].", f"I don't know the title [{titulo[1]}]."))
            if actual in salida:
                raise Aviso(t(f"El título [{titulo[1]}] está dos veces.", f"The title [{titulo[1]}] appears twice."))
            salida[actual], ultima = {}, None
            continue
        if actual is None:
            raise Aviso(t(f"Este renglón está antes del primer título: {renglon}", f"This line comes before the first title: {renglon}"))
        clave, dos_puntos, valor = renglon.partition(":")
        clave = CASTELLANO.get(simple(clave), simple(clave))
        if dos_puntos and clave in claves:
            if clave in salida[actual]:
                raise Aviso(t(f"En [{nombre(actual)}], «{nombre(clave)}» está dos veces.", f"In [{nombre(actual)}], “{nombre(clave)}” appears twice."))
            salida[actual][clave], ultima = valor.strip(), clave
        elif ultima:
            salida[actual][ultima] = f"{salida[actual][ultima]} {renglon}".strip()
        else:
            raise Aviso(t(f"No entiendo este renglón: {renglon}", f"I don't understand this line: {renglon}"))
    return salida


CITA = r"\[[^\]]*\]"


def frases(renglon):
    """Corta un renglón en frases. Una cita que está después del punto es de la frase que termina ahí."""
    renglon = re.sub(r"\b([ap])\.\s?m\.", r"\1m", renglon)
    renglon = re.sub(rf"([.!?])\s*((?:{CITA}\s*)+)", r" \2\1 ", renglon)
    partes = re.split(r"(?<=[.!?])\s+(?=[«\"“'¿¡`(]*[A-ZÁÉÍÓÚÑ\d])", renglon.strip())
    return [p.strip() for p in partes if re.search(r"\w", p)]


def citas(frase):
    """Los números entre corchetes: [4], [4 7], [4, 7]."""
    return [int(n) for c in re.findall(CITA, frase) for n in re.findall(r"\d+", c)]


def sin_citas(frase):
    return re.sub(r" ([.,;:!?])", r"\1", " ".join(re.sub(CITA, " ", frase).split()))


def horas_de(entrada):
    """Las horas que dice una entrada, en UTC y en la hora de la radio, que es UTC−3."""
    salida = set()
    for escrita in re.findall(r"\b\d\d?:\d\d\b", " ".join([entrada["hora_hecho"][11:16], entrada["hora_anotado"][11:16], entrada["que"], entrada["motivo"]])):
        utc = datetime.strptime(escrita, "%H:%M")
        salida |= {utc.strftime("%H:%M"), (utc - timedelta(hours=3)).strftime("%H:%M")}
    return salida
