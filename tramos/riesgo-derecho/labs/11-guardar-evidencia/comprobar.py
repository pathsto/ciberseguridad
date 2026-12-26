"""Recalcula los hashes de trabajo/ y compara las dos planillas con el relato de la práctica.

Uso: python3 comprobar.py [carpetas|archivos|pases]
"""
import csv
import hashlib
import io
import os
import re
import sys
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ENTREGADO = AQUI / "entregado"
T = Path(os.environ.get("TRABAJO", AQUI / "trabajo"))
PERSONAS = ("dario", "ivana", "nora", "elvira", "bruno")

# Archivo: hash publicado, quién lo juntó y cuándo, en UTC.
ARCHIVOS = {
    "agente.log": ("50fb839c72f4d8f1ba71aed28377620684f1ded23e595bc47b8a3b581e0e3db9", "Darío", "2026-12-11 13:05"),
    "captura.png": ("160cb82085803ddb59968208d3ee7e27f3d6a7016c467b4968dfc22313a6f2c4", "Nora", "2026-12-11 13:20"),
    "correo-1.eml": ("d59f00c606d7d79a9e7abdc628afc70398466d8d29d797b871487813b16d2a05", "Ivana", "2026-12-11 13:12"),
    "correo-2.eml": ("a5e34554ed7d757e04c40993b1687393e357c0d331c668e4b543abd708e57660", "Ivana", "2026-12-11 13:12"),
    "cuotas.csv": ("f9281077978fe1c65867e6fbb6aa1db872a37f888438634e28e5ca55f93a86e1", "Darío", "2026-12-11 13:31"),
}
# Cuándo, en UTC, de quién y a quién.
PASES = {
    ("2026-12-11 13:40", "ivana", "dario"), ("2026-12-11 13:45", "nora", "dario"), ("2026-12-11 14:30", "dario", "elvira"),
    ("2026-12-14 12:15", "elvira", "bruno"), ("2026-12-15 20:40", "bruno", "elvira"),
}


class NoSeLee(Exception):
    pass


def hash_de(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def simple(texto):
    """Minúsculas, sin tildes ni espacios de más."""
    sin = unicodedata.normalize("NFD", texto.lower())
    return " ".join("".join(c for c in sin if unicodedata.category(c) != "Mn").split())


def persona(texto):
    halladas = [p for p in PERSONAS if re.search(rf"\b{p}\b", simple(texto))]
    return halladas[0] if len(halladas) == 1 else ""


def corrimiento(huso):
    """Minutos de diferencia con UTC. Acepta UTC-3, UTC−03:00, GMT-3, -0300, UTC y Z."""
    h = re.sub(r"[−–—]", "-", huso.upper()).replace(" ", "")
    if h in ("UTC", "GMT", "Z"):
        return 0
    m = re.fullmatch(r"(?:UTC|GMT)?([+-])(\d{1,2})(?::?(\d{2}))?", h)
    if not m:
        raise NoSeLee(f"no entiendo el huso «{huso}». Escribilo así: UTC-3, o UTC si no hay diferencia")
    minutos = int(m[2]) * 60 + int(m[3] or 0)
    return -minutos if m[1] == "-" else minutos


def momento(fila):
    """La fecha, la hora y el huso de una fila, pasados a UTC."""
    fecha, hora, huso = fila["fecha"], fila["hora"], fila["huso"]
    if not re.fullmatch(r"\d{4}-\d{1,2}-\d{1,2}", fecha):
        raise NoSeLee(f"la fecha «{fecha}» va como 2026-12-11: 11/12 puede ser diciembre o noviembre")
    if not re.fullmatch(r"\d{1,2}:\d{2}(:\d{2})?", hora):
        raise NoSeLee(f"la hora «{hora}» va como 10:05, de 0 a 23")
    if not huso:
        raise NoSeLee("falta el huso")
    try:
        local = datetime(*map(int, fecha.split("-")), *map(int, hora.split(":")[:2]))
        zona = timezone(timedelta(minutes=corrimiento(huso)))
    except ValueError as e:
        raise NoSeLee(f"«{fecha} {hora} {huso}» no es una fecha y hora posible") from e
    return local.replace(tzinfo=zona).astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M")


def filas(nombre, columnas):
    ruta = T / nombre
    if not ruta.is_file():
        raise NoSeLee(f"falta trabajo/{nombre}")
    datos = ruta.read_bytes()
    try:
        texto = datos.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = datos.decode("cp1252", errors="replace")  # así guardan algunas planillas
    primera = texto.split("\n", 1)[0]
    separador = max(",;\t", key=primera.count)
    lector = csv.DictReader(io.StringIO(texto, newline=""), delimiter=separador)
    lector.fieldnames = [c.strip() for c in lector.fieldnames or []]
    faltan = [c for c in columnas if c not in lector.fieldnames]
    if faltan:
        raise NoSeLee(f"a trabajo/{nombre} le faltan columnas: {', '.join(faltan)}")
    salida = []
    for f in lector:
        if None in f:
            raise NoSeLee(f"trabajo/{nombre}, renglón {lector.line_num}: sobran columnas. Si un texto lleva coma, va entre comillas")
        limpia = {c: (v or "").strip() for c, v in f.items()}
        if any(limpia.values()):
            salida.append((lector.line_num, limpia))
    return salida


def carpetas():
    fallas = []
    for nombre, (publicado, _, _) in ARCHIVOS.items():
        ruta = ENTREGADO / nombre
        if not ruta.is_file() or hash_de(ruta) != publicado:
            fallas.append(f"entregado/{nombre} no es el que trae el laboratorio: bajalo de nuevo")
    for carpeta in ("original", "copia"):
        for nombre, (publicado, _, _) in ARCHIVOS.items():
            ruta = T / carpeta / nombre
            if not ruta.is_file():
                fallas.append(f"falta trabajo/{carpeta}/{nombre}")
            elif hash_de(ruta) != publicado:
                fallas.append(f"trabajo/{carpeta}/{nombre} cambió: su hash empieza con {hash_de(ruta)[:8]} y se esperaba {publicado[:8]}")
    return fallas


def archivos():
    fallas, vistos = [], set()
    for renglon, f in filas("archivos.csv", ("archivo", "sha256", "quien_lo_junto", "de_donde", "fecha", "hora", "huso")):
        nombre = f["archivo"].replace("\\", "/").split("/")[-1]
        donde = f"archivos.csv, renglón {renglon}"
        if nombre not in ARCHIVOS:
            fallas.append(f"{donde}: «{f['archivo']}» no es uno de los cinco archivos")
            continue
        if nombre in vistos:
            fallas.append(f"{donde}: {nombre} está dos veces")
        vistos.add(nombre)
        _, quien, cuando = ARCHIVOS[nombre]
        ruta = T / "original" / nombre
        if not ruta.is_file():
            fallas.append(f"falta trabajo/original/{nombre}: no puedo recalcular su hash")
        elif f["sha256"].lower() != hash_de(ruta):
            fallas.append(f"{donde}: el hash de {nombre} no es el que da recalcularlo")
        if persona(f["quien_lo_junto"]) != simple(quien):
            fallas.append(f"{donde}: revisá en el relato quién juntó {nombre}")
        if not f["de_donde"]:
            fallas.append(f"{donde}: falta de dónde salió {nombre}")
        try:
            if momento(f) != cuando:
                fallas.append(f"{donde}: revisá la hora de {nombre} junto con su huso")
        except NoSeLee as e:
            fallas.append(f"{donde}: {e}")
    return fallas + [f"archivos.csv: falta {n}" for n in ARCHIVOS if n not in vistos]


def pases():
    fallas, vistos = [], set()
    recibidos = {(cuando, simple(quien)) for _, quien, cuando in ARCHIVOS.values()}
    for renglon, f in filas("pases.csv", ("que_pasa_de_manos", "fecha", "hora", "huso", "de", "a", "para_que")):
        donde = f"pases.csv, renglón {renglon}"
        vacias = [c for c in ("que_pasa_de_manos", "de", "a", "para_que") if not f[c]]
        if vacias:
            fallas.append(f"{donde}: falta {', '.join(vacias)}")
            continue
        try:
            cuando = momento(f)
        except NoSeLee as e:
            fallas.append(f"{donde}: {e}")
            continue
        pase = (cuando, persona(f["de"]), persona(f["a"]))
        if pase in PASES:
            vistos.add(pase)
        elif not (persona(f["de"]) == "" and (cuando, pase[2]) in recibidos):  # del sistema a quien lo juntó
            fallas.append(f"{donde}: ese pase no sale del relato. Revisá fecha, hora, huso, de quién y a quién")
    faltan = len(PASES - vistos)
    return fallas + ([f"pases.csv: faltan pases del relato: {faltan}"] if faltan else [])


PARTES = {"carpetas": carpetas, "archivos": archivos, "pases": pases}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    pedidas = sys.argv[1:] or list(PARTES)
    if any(p not in PARTES for p in pedidas):
        print(__doc__.strip())
        return 2
    if not T.is_dir():
        print("Falta la carpeta trabajo/. Empezá por la parte 2 de la práctica.")
        return 1
    mal = False
    for parte in pedidas:
        try:
            fallas = PARTES[parte]()
        except NoSeLee as e:
            fallas = [str(e)]
        print(f"{parte}: {'bien' if not fallas else 'todavía no'}")
        for f in fallas:
            print(f"  - {f}")
        mal = mal or bool(fallas)
    if not mal and {"archivos", "pases"} & set(pedidas):
        print("No leo tus frases: de dónde salió cada cosa, qué pasó de manos y para qué, comparalo con la solución.")
    return int(mal)


if __name__ == "__main__":
    sys.exit(main())
