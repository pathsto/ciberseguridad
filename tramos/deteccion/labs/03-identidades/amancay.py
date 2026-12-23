"""Arma la base de la Biblioteca Rodante Amancay y la consulta. Datos inventados.

  python3 amancay.py mostrar ARCHIVO.csv
  python3 amancay.py cargar ARCHIVO.csv
  python3 amancay.py consultar ARCHIVO.sql   (o una consulta entre comillas)
"""
import csv
import json
import os
import re
import sqlite3
import sys
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

LAB = Path(__file__).resolve().parent
TRABAJO = Path(os.environ.get("TRABAJO") or LAB / "trabajo")
FORMATO = "%Y-%m-%dT%H:%M:%SZ"
EVENTOS = ("id", "hora", "hora_llegada", "fuente", "equipo", "actor", "en_nombre_de",
           "accion", "objeto", "resultado", "origen", "original", "repite")
IDENTIDADES = ("identidad", "fuente", "nombre", "desde", "hasta")
ESQUEMA = f"""
CREATE TABLE eventos (id TEXT PRIMARY KEY, {', '.join(EVENTOS[1:])});
CREATE TABLE identidades ({', '.join(IDENTIDADES)});
"""
# Cada fuente de cada equipo manda una señal por hora.
SENALES = (("ingresos", "archivos"), ("ingresos", "puesto-1"), ("ingresos", "bibliobus"),
           ("flujos", "router"), ("base", "catalogo"), ("agente", "agentes"))
ARCHIVOS = {"ingresos": "ingresos.log", "flujos": "flujos.csv", "base": "base.csv", "agente": "agente.jsonl"}
INICIO = datetime(2026, 12, 1)
HORAS = 72
VIGENTE = {"", "-", "null", "none", "vigente", "ninguno"}


class Aviso(Exception):
    """Algo para corregir, dicho sin el detalle interno de Python."""


# --- La tabla eventos


def linea_original(e):
    """La línea como la escribió su fuente, sin la hora de llegada."""
    if e["fuente"] == "ingresos":
        partes = [e["hora"], e["equipo"], e["accion"]]
        partes += [f"{k}={e[c]}" for k, c in (("cuenta", "actor"), ("desde", "origen"), ("resultado", "resultado")) if e[c]]
        return " ".join(partes)
    if e["fuente"] == "agente":
        nombres = (("hora", "hora"), ("agente", "actor"), ("permiso", "en_nombre_de"),
                   ("accion", "accion"), ("objeto", "objeto"), ("resultado", "resultado"))
        return json.dumps({k: e[c] for k, c in nombres if e[c]}, ensure_ascii=False)
    quien = "origen" if e["fuente"] == "flujos" else "actor"
    return ",".join(e[c] or "" for c in ("hora", "equipo", quien, "accion", "objeto", "resultado"))


def filas_de_eventos():
    """Los eventos del CSV más las señales, con el id que sale del archivo y la línea."""
    crudos = []
    with open(LAB / "datos" / "eventos.csv", encoding="utf-8", newline="") as f:
        for e in csv.DictReader(f):
            e = {k: v or None for k, v in e.items()}
            crudos.append((datetime.strptime(e["hora"], FORMATO), int(e.pop("demora")), e))
    for n in range(HORAS):
        for fuente, equipo in SENALES:
            hora = INICIO + timedelta(hours=n)
            e = dict.fromkeys(("actor", "en_nombre_de", "objeto", "resultado", "origen"))
            e.update(hora=hora.strftime(FORMATO), fuente=fuente, equipo=equipo, accion="señal")
            crudos.append((hora, 1, e))
    crudos.sort(key=lambda c: (c[0] + timedelta(seconds=c[1]), c[2]["fuente"], c[2]["equipo"]))
    linea, primera, filas = {}, {}, []
    for hora, demora, e in crudos:
        fuente = e["fuente"]
        linea[fuente] = linea.get(fuente, 0) + 1
        e["id"] = f"{ARCHIVOS[fuente]}:{linea[fuente]}"
        e["hora_llegada"] = (hora + timedelta(seconds=demora)).strftime(FORMATO)
        e["original"] = linea_original(e)
        e["repite"] = primera.get((fuente, e["original"]))
        primera.setdefault((fuente, e["original"]), e["id"])
        filas.append(tuple(e[c] for c in EVENTOS))
    return filas


def llenar(con, eventos, identidades):
    """Crea las dos tablas y les carga esas filas."""
    con.executescript(ESQUEMA)
    con.executemany(f"INSERT INTO eventos VALUES ({','.join('?' * len(EVENTOS))})", eventos)
    con.executemany("INSERT INTO identidades VALUES (?,?,?,?,?)", identidades)
    con.commit()


# --- La tabla identidades


def sin_acentos(texto):
    texto = unicodedata.normalize("NFD", texto.strip().lower())
    return "".join(c for c in texto if not unicodedata.combining(c))


def leer_identidad(texto):
    """irene-paz, Irene Paz e IRENE PAZ son lo mismo; la marca de compartida queda siempre igual."""
    palabras = re.findall(r"[a-z0-9]+", sin_acentos(texto))
    compartida = {"compartida", "shared"} & set(palabras)
    nombre = "-".join(p for p in palabras if p not in ("compartida", "shared"))
    return f"{nombre} (compartida)" if compartida else nombre


def leer_hora(texto):
    """Devuelve la hora en UTC. Si trae otra zona, la convierte; si no trae, es un error."""
    m = re.fullmatch(r"(\d{4}-\d\d-\d\d)[tT ](\d\d:\d\d)(:\d\d)?\s*([zZ]|[+-]\d\d:\d\d)", texto.strip())
    if not m:
        raise Aviso(f"no entiendo la hora «{texto}»: va como 2026-12-01T15:00:00Z")
    zona = "+00:00" if m[4] in "zZ" else m[4]
    try:
        hora = datetime.fromisoformat(f"{m[1]}T{m[2]}{m[3] or ':00'}{zona}")
    except ValueError:
        raise Aviso(f"la hora «{texto}» no existe") from None
    return hora.astimezone(timezone.utc).strftime(FORMATO)


def leer_identidades(archivo):
    """Las filas de identidades.csv, listas para la tabla: un «hasta» vacío pasa a NULL."""
    try:
        texto = Path(archivo).read_text(encoding="utf-8-sig")
    except OSError:
        raise Aviso(f"No puedo abrir {archivo}.") from None
    separador = ";" if texto.split("\n", 1)[0].count(";") >= 4 else ","
    filas = []
    for n, partes in enumerate(csv.reader(texto.splitlines(), delimiter=separador), 1):
        partes = [p.strip() for p in partes]
        if not any(partes) or partes[0].startswith("#") or [p.lower() for p in partes[:5]] == list(IDENTIDADES):
            continue
        if len(partes) == 4:
            partes.append("")
        if len(partes) < 5 or any(partes[5:]) or not all(partes[:4]):
            raise Aviso(f"Línea {n}: van cinco datos separados por comas, y solo «hasta» puede quedar vacío.")
        identidad, fuente, nombre, desde, hasta = partes[:5]
        try:
            desde = leer_hora(desde)
            hasta = None if hasta.lower() in VIGENTE else leer_hora(hasta)
        except Aviso as e:
            raise Aviso(f"Línea {n}: {e}") from None
        if hasta and hasta <= desde:
            raise Aviso(f"Línea {n}: «hasta» tiene que ser posterior a «desde».")
        filas.append((leer_identidad(identidad), fuente.lower(), nombre, desde, hasta))
    return filas


# --- Consultas


def abrir_base():
    base = TRABAJO / "amancay.db"
    if not base.is_file():
        raise Aviso("No encuentro la base. Empezá con: bash preparar.sh")
    return sqlite3.connect(f"{base.resolve().as_uri()}?mode=ro", uri=True)


def correr(con, sql):
    """Corre una sola consulta de lectura y devuelve los nombres de las columnas y las filas."""
    try:
        cursor = con.execute(sql)
    except (sqlite3.Error, sqlite3.Warning) as e:
        raise Aviso(f"SQLite no pudo correr la consulta: {e}") from None
    if cursor.description is None:
        raise Aviso("Eso no es una consulta: tiene que empezar con SELECT.")
    return [d[0] for d in cursor.description], cursor.fetchall()


def consultar(pedido):
    if pedido.lower().endswith(".sql"):
        try:
            sql = Path(pedido).read_text(encoding="utf-8")
        except OSError:
            raise Aviso(f"No puedo abrir {pedido}.") from None
    else:
        sql = pedido
    con = abrir_base()
    # Lo que da union.sql se puede consultar con el nombre «unidos». No se guarda en la base.
    if re.search(r"\bunidos\b", sql):
        try:
            con.execute("CREATE TEMP VIEW unidos AS " + (TRABAJO / "union.sql").read_text(encoding="utf-8"))
        except (OSError, sqlite3.Error, sqlite3.Warning) as e:
            raise Aviso(f"No pude usar union.sql: {e}") from None
    escribir(*correr(con, sql))


def escribir(columnas, filas):
    textos = [list(columnas)] + [["NULL" if v is None else str(v) for v in f] for f in filas]
    anchos = [max(len(t[i]) for t in textos) for i in range(len(columnas))]
    for t in textos:
        print("  ".join(v.ljust(a) for v, a in zip(t, anchos)).rstrip())
    print(f"({len(filas)} {'fila' if len(filas) == 1 else 'filas'})")


def mostrar(archivo):
    try:
        with open(archivo, encoding="utf-8", newline="") as f:
            columnas, *filas = csv.reader(f)
    except (OSError, ValueError):
        raise Aviso(f"No puedo abrir {archivo}.") from None
    escribir(columnas, [[v or "-" for v in f] for f in filas])


def cargar(archivo):
    filas = leer_identidades(archivo)
    abrir_base().close()
    con = sqlite3.connect(TRABAJO / "amancay.db")
    with con:
        con.execute("DELETE FROM identidades")
        con.executemany("INSERT INTO identidades VALUES (?,?,?,?,?)", filas)
    con.close()
    print(f"Quedaron cargadas {len(filas)} filas en identidades.")


def main(args):
    ordenes = {"mostrar": mostrar, "cargar": cargar, "consultar": consultar}
    if len(args) != 2 or args[0] not in ordenes:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        ordenes[args[0]](args[1])
    except Aviso as e:
        print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
