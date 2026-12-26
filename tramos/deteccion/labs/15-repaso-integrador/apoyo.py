"""Lo que comparten los programas: abrir la base, correr una consulta sin que cambie nada y leer tus archivos."""
import base64
import csv
import json
import sqlite3
import zlib
from datetime import datetime, timedelta
from pathlib import Path

import reglas

LAB = Path(__file__).resolve().parent
TRABAJO = LAB / "trabajo"
DIA = "2027-01-12"

TABLAS = """
CREATE TABLE eventos (
    id TEXT PRIMARY KEY NOT NULL, hora TEXT NOT NULL, hora_llegada TEXT NOT NULL,
    fuente TEXT NOT NULL, equipo TEXT NOT NULL, actor TEXT, en_nombre_de TEXT,
    accion TEXT NOT NULL, objeto TEXT,
    resultado TEXT CHECK (resultado IN ('éxito', 'fallo', 'desconocido')),
    origen TEXT, original TEXT NOT NULL, repite TEXT REFERENCES eventos (id)
);
CREATE INDEX por_fuente ON eventos (fuente, accion);
CREATE TABLE identidades (identidad TEXT, fuente TEXT, nombre TEXT, desde TEXT, hasta TEXT);
CREATE TABLE esperadas (fuente TEXT, equipo TEXT);
CREATE TABLE destinos (destino TEXT, desde TEXT, hasta TEXT);
CREATE TABLE permisos (permiso TEXT, anotado TEXT, identidad TEXT, equipo TEXT, accion TEXT, objeto TEXT, destino TEXT, desde TEXT, hasta TEXT);
CREATE TABLE relojes (equipo TEXT, adelanta INTEGER, margen INTEGER);
CREATE TABLE periodo (desde TEXT, hasta TEXT);
"""
COLUMNAS = ("id", "hora", "hora_llegada", "fuente", "equipo", "actor", "en_nombre_de",
            "accion", "objeto", "resultado", "origen", "original", "repite")
FUENTE_DE = {"ingreso": ("ingresos", "catalogo"), "exportar": ("base", "catalogo"),
             "leer": ("agente", "agentes"), "conexión": ("flujos", "puesto-2")}


class Problema(Exception):
    """Algo que quien estudia puede arreglar. Se muestra sin el resto del error de Python."""


def a_fecha(texto):
    return datetime.strptime(texto, "%Y-%m-%dT%H:%M:%SZ")


def a_texto(fecha):
    return fecha.strftime("%Y-%m-%dT%H:%M:%SZ")


def mas(texto, segundos):
    return a_texto(a_fecha(texto) + timedelta(seconds=segundos))


def base_vacia(ruta=":memory:"):
    con = sqlite3.connect(str(ruta))
    con.executescript(TABLAS)
    return con


def agregar(con, evento):
    con.execute("INSERT INTO eventos VALUES (%s)" % ",".join("?" * len(COLUMNAS)), [evento.get(c) for c in COLUMNAS])


def abrir(ruta=None):
    """La base de la semana, solo para leer."""
    ruta = Path(ruta or TRABAJO / "semana.db")
    if not ruta.exists():
        raise Problema(f"no encuentro {ruta.name}: falta correr bash preparar.sh")
    con = sqlite3.connect(ruta.resolve().as_uri() + "?mode=ro", uri=True)
    con.execute("PRAGMA query_only = ON")
    return con


def filas(con, sql):
    """Los nombres de las columnas y las filas. No deja cambiar la base."""
    con.commit()
    con.execute("PRAGMA query_only = ON")
    try:
        cursor = con.execute(sql)
        if cursor.description is None:
            raise Problema("la consulta no devuelve filas: tiene que ser un SELECT")
        return [c[0] for c in cursor.description], cursor.fetchall()
    except (sqlite3.Error, sqlite3.Warning, ValueError) as error:
        raise Problema(f"SQLite no pudo correr la consulta: {error}") from None
    finally:
        con.execute("PRAGMA query_only = OFF")


def leer(nombre):
    try:
        return (TRABAJO / nombre).read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        raise Problema(f"no encuentro trabajo/{nombre}") from None
    except UnicodeDecodeError:
        raise Problema(f"trabajo/{nombre} no está guardado en UTF-8") from None


def leer_csv(nombre, columnas):
    """Los renglones como diccionarios. Acepta comas o punto y coma, y saltea los vacíos."""
    renglones = [r for r in leer(nombre).splitlines() if r.strip(" ,;\t") and not r.lstrip().startswith("#")]
    if not renglones:
        raise Problema(f"{nombre} está vacío")
    separador = ";" if renglones[0].count(";") > renglones[0].count(",") else ","
    tabla = [[c.strip() for c in r] for r in csv.reader(renglones, delimiter=separador, skipinitialspace=True)]
    if tabla[0] != list(columnas):
        raise Problema(f"el primer renglón de {nombre} tiene que ser: {','.join(columnas)}")
    for n, celdas in enumerate(tabla[1:], 1):
        if len(celdas) != len(columnas):
            raise Problema(f"{nombre}, renglón {n}: tiene {len(celdas)} datos y van {len(columnas)}. Contá las comas; "
                           "si un texto lleva comas, va entre comillas dobles")
    return [dict(zip(columnas, celdas)) for celdas in tabla[1:]]


def salidas(con, sql):
    """Lo que devuelve una regla: una lista de (id, salida)."""
    nombres, resultado = filas(con, sql)
    nombres = [n.lower().split(".")[-1] for n in nombres]
    if "id" not in nombres or "salida" not in nombres:
        raise Problema("la regla tiene que devolver las columnas id y salida")
    a, b = nombres.index("id"), nombres.index("salida")
    for fila in resultado:
        if fila[b] not in ("avisa", "dudoso"):
            raise Problema(f"en salida va avisa o dudoso, y salió {fila[b]!r}")
    return [(fila[a], fila[b]) for fila in resultado]


def base_de_prueba(renglones):
    """Una base con los eventos de un caso de pruebas.csv."""
    con = base_vacia()
    con.executemany("INSERT INTO destinos VALUES (?, ?, ?)", [
        ("habitual.example", "2026-01-01T00:00:00Z", None),
        ("vencido.example", "2026-01-01T00:00:00Z", "2026-12-01T00:00:00Z")])
    numero, vistos = 0, {}
    for r in renglones:
        caso = r["caso"]
        if r["accion"] not in FUENTE_DE:
            raise Problema(f"«{caso}»: en accion va ingreso, exportar, leer o conexión")
        if r["resultado"] not in ("éxito", "fallo", "desconocido", ""):
            raise Problema(f"«{caso}»: en resultado va éxito, fallo, desconocido o nada")
        try:
            hora = a_fecha(f"{DIA}T{r['hora']}Z")
            veces, cada = int(r["veces"] or 1), int(r["cada"] or 0)
        except ValueError:
            raise Problema(f"«{caso}»: la hora va como 14:05:00, y veces y cada son números") from None
        if not 1 <= veces <= 500 or cada < 0:
            raise Problema(f"«{caso}»: veces va de 1 a 500 y cada no puede ser negativo")
        fuente, equipo = FUENTE_DE[r["accion"]]
        for n in range(veces):
            numero += 1
            evento = dict(id=f"prueba:{numero}", hora=a_texto(hora + timedelta(seconds=n * cada)), fuente=fuente,
                          equipo=r["equipo"] or equipo, actor=r["actor"] or None, en_nombre_de=r["permiso"] or None,
                          accion=r["accion"], objeto=r["objeto"].replace("{n}", f"{n + 1:04}") or None,
                          resultado=r["resultado"] or None, origen=r["origen"] or None, original="evento de prueba")
            evento["hora_llegada"] = evento["hora"]
            huella = tuple(evento[c] for c in COLUMNAS[1:-2])
            if r["repite"].lower() in ("sí", "si", "yes"):
                if huella not in vistos:
                    raise Problema(f"«{caso}»: un renglón con repite tiene que ser igual a otro de más arriba")
                evento["repite"] = vistos[huella]
            vistos.setdefault(huella, evento["id"])
            agregar(con, evento)
    return con


def por_caso(renglones):
    casos = {}
    for r in renglones:
        casos.setdefault((r["regla"], r["caso"]), []).append(r)
    return casos


def leer_pruebas():
    renglones = leer_csv("pruebas.csv", reglas.COLUMNAS)
    for (regla, caso), grupo in por_caso(renglones).items():
        if regla not in reglas.BUENAS:
            raise Problema(f"«{caso}»: en regla va R1, R2 o R3")
        for r in grupo:
            r["espera"] = {"alert": "avisa", "doubtful": "dudoso"}.get(r["espera"].lower(), r["espera"].lower())
        if len({r["espera"] for r in grupo}) != 1 or grupo[0]["espera"] not in ("avisa", "dudoso", "no"):
            raise Problema(f"«{caso}»: en espera va avisa, dudoso o no, igual en todos sus renglones")
    return renglones


def probar(sqls, renglones):
    """Corre cada caso con su regla: una lista de (regla, caso, espera, salió)."""
    resultado = []
    for (regla, caso), grupo in por_caso(renglones).items():
        salio = {s for _, s in salidas(base_de_prueba(grupo), sqls[regla])}
        resultado.append((regla, caso, grupo[0]["espera"], "avisa" if "avisa" in salio else "dudoso" if salio else "no"))
    return resultado


def mis_reglas():
    return {regla: leer(f"reglas/{regla}.sql") for regla in reglas.BUENAS}


def guardar_respuesta(datos, ruta):
    crudo = zlib.compress(json.dumps(datos, ensure_ascii=False).encode("utf-8"))
    ruta.write_bytes(base64.encodebytes(crudo))


def la_respuesta():
    try:
        return json.loads(zlib.decompress(base64.decodebytes((TRABAJO / "respuesta.guardada").read_bytes())))
    except (OSError, ValueError, zlib.error):
        raise Problema("no puedo leer trabajo/respuesta.guardada: volvé a armar la semana con el mismo número") from None
