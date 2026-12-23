#!/usr/bin/env python3
"""Laboratorio de índices: una base ficticia de pasadas por los molinetes de un teleférico.

Uso:
  python3 pasadas.py preparar             arma trabajo/ (la base y la plantilla de respuestas)
  python3 pasadas.py sql BASE SQL         corre una consulta y la muestra como la consola de SQLite
  python3 pasadas.py pasos BASE SQL       cuenta los pasos que hizo SQLite y el tiempo, sin mostrar las filas
  python3 pasadas.py costo                mide qué cuesta el índice en espacio y al insertar
  python3 pasadas.py semillas             arma trabajo/semillas.db, la base de la parte 5
  python3 pasadas.py comprobar            revisa trabajo/

BASE es el archivo de una base, o :memory: para una que se borra al terminar.
SQL es una consulta entre comillas o el nombre de un archivo que termina en .sql.
No usa la red. Solo escribe en trabajo/ y, para «costo», en una carpeta temporal que borra.
"""
import re
import sqlite3
import statistics
import sys
import tempfile
import time
from datetime import datetime, timedelta
from pathlib import Path
from random import Random

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
SEMILLA = 11
DIAS, POR_DIA, PASES = 120, 2500, 20000
FILAS = DIAS * POR_DIA
LETRAS = "ABCDE"

TABLA = """CREATE TABLE pasadas (
  id INTEGER PRIMARY KEY,
  momento TEXT NOT NULL,
  molinete TEXT NOT NULL,
  pase TEXT NOT NULL,
  resultado TEXT NOT NULL
)"""
INDICE = "CREATE INDEX pasadas_pase_momento ON pasadas (pase, momento)"
INSERTAR = "INSERT INTO pasadas (momento, molinete, pase, resultado) VALUES (?, ?, ?, ?)"

PLANTILLA = """# Para cada consulta: SCAN o SEARCH, antes y después de crear el índice.
# Completá las dos predicciones antes de mirar ningún plan.
A antes =
A despues =
B antes =
B despues =
C antes =
C despues =
D antes =
D despues =
E antes =
E despues =
"""


class Aviso(Exception):
    """Algo que quien usa el programa puede arreglar."""


def filas_de_pasadas():
    """Siempre las mismas filas. Solo usa random(), que da lo mismo en cualquier versión de Python."""
    azar = Random(SEMILLA)
    apertura = datetime(2026, 6, 1, 9)
    for dia in range(DIAS):
        en_hora, tarde = [], []
        for _ in range(POR_DIA):
            momento = apertura + timedelta(days=dia, seconds=int(azar.random() * 9 * 3600))
            molinete = f"M{1 + int(azar.random() * 12):02d}"
            pase = f"P{1 + int(azar.random() * PASES):05d}"
            resultado = "rechazado" if azar.random() < 0.03 else "paso"
            fila = (momento.strftime("%Y-%m-%d %H:%M:%S"), molinete, pase, resultado)
            # Al M12 se le corta la red: guarda sus pasadas y las manda al cierre.
            (tarde if molinete == "M12" else en_hora).append(fila)
        yield from sorted(en_hora)
        yield from sorted(tarde)


def filas_de_semillas():
    azar = Random(SEMILLA + 1)
    momento = datetime(2026, 1, 1, 8)
    for _ in range(60000):
        momento += timedelta(seconds=30 + int(azar.random() * 300))
        yield (momento.strftime("%Y-%m-%d %H:%M:%S"), f"C{1 + int(azar.random() * 12):02d}",
               f"T{1 + int(azar.random() * 40):02d}")


def cargar(ruta, tabla, insertar, filas, indice=None):
    con = sqlite3.connect(ruta)
    try:
        with con:
            con.execute(tabla)
            if indice:
                con.execute(indice)
        inicio = time.perf_counter()
        with con:
            con.executemany(insertar, filas)
        return time.perf_counter() - inicio
    finally:
        con.close()


def abrir(ruta):
    """Abre una base que ya existe. Un nombre mal escrito tiene que avisar, no crear una base vacía."""
    if ruta != ":memory:" and not Path(ruta).is_file():
        raise Aviso(f"no encuentro la base {ruta}")
    return sqlite3.connect(ruta, isolation_level=None)


def separar(sql):
    """Las consultas de un texto o de un archivo .sql, sin comentarios."""
    if sql.endswith(".sql"):
        if not Path(sql).is_file():
            raise Aviso(f"no encuentro el archivo {sql}")
        sql = Path(sql).read_text(encoding="utf-8")
    sql = "\n".join(l for l in sql.splitlines() if not l.lstrip().startswith("--"))
    consultas, actual = [], ""
    for pedazo in re.split(r"(?<=;)", sql):
        actual += pedazo
        if sqlite3.complete_statement(actual):
            consultas.append(actual.strip())
            actual = ""
    if actual.strip():
        consultas.append(actual.strip())
    return consultas


def plan(con, consulta):
    return con.execute("EXPLAIN QUERY PLAN " + consulta).fetchall()


def dibujar_plan(filas):
    """El mismo árbol que dibuja la consola de SQLite."""
    print("QUERY PLAN")

    def hijas(padre, margen):
        propias = [f for f in filas if f[1] == padre]
        for i, (nodo, _, _, detalle) in enumerate(propias):
            ultima = i == len(propias) - 1
            print(f"{margen}{'`' if ultima else '|'}--{detalle}")
            hijas(nodo, margen + ("   " if ultima else "|  "))

    hijas(0, "")


def verbo(con, consulta):
    """SCAN o SEARCH: la primera palabra del plan de una consulta sobre una sola tabla."""
    return plan(con, consulta)[0][3].split()[0]


def orden_sql(base, sql):
    con = abrir(base)
    for consulta in separar(sql):
        cursor = con.execute(consulta)
        if re.match(r"explain\s+query\s+plan\b", consulta, re.I):
            dibujar_plan(cursor.fetchall())
        else:
            for fila in cursor:
                print("|".join("" if v is None else str(v) for v in fila))
    con.close()


def contar(con, consulta):
    pasos = 0

    def uno():
        nonlocal pasos
        pasos += 1
        return 0

    con.set_progress_handler(uno, 1)
    try:
        filas = len(con.execute(consulta).fetchall())
    finally:
        con.set_progress_handler(None, 0)
    tiempos = []
    for _ in range(5):
        inicio = time.perf_counter()
        con.execute(consulta).fetchall()
        tiempos.append(time.perf_counter() - inicio)
    return filas, pasos, statistics.median(tiempos) * 1000


def orden_pasos(base, sql):
    con = abrir(base)
    print(f"{'consulta':<10}{'filas':>8}{'pasos':>12}{'ms':>10}")
    for i, consulta in enumerate(separar(sql)):
        if not re.match(r"select\b", consulta, re.I):
            raise Aviso("«pasos» acepta solo consultas que empiezan con SELECT")
        filas, pasos, ms = contar(con, consulta)
        print(f"{LETRAS[i] if i < len(LETRAS) else i + 1:<10}{filas:>8}{pasos:>12}{ms:>10.2f}")
    con.close()


def orden_costo():
    filas = list(filas_de_pasadas())
    tiempos, bytes_ = {"sin": [], "con": []}, {}
    with tempfile.TemporaryDirectory() as carpeta:
        for vuelta in range(3):
            # Se alterna cuál va primero, para que no gane siempre la misma.
            for cual in ("sin", "con") if vuelta % 2 == 0 else ("con", "sin"):
                ruta = Path(carpeta) / f"{cual}{vuelta}.db"
                tiempos[cual].append(cargar(ruta, TABLA, INSERTAR, filas, INDICE if cual == "con" else None))
                bytes_[cual] = ruta.stat().st_size
                ruta.unlink()
    print(f"{len(filas)} filas, en una sola transacción, tres veces cada una")
    print(f"{'':<14}{'espacio':>12}{'insertar (s): las tres':>28}{'la del medio':>16}")
    for cual in ("sin", "con"):
        tres = "  ".join(f"{t:.2f}" for t in tiempos[cual])
        print(f"{cual + ' índice':<14}{bytes_[cual] / 1e6:>9.1f} MB{tres:>28}{statistics.median(tiempos[cual]):>16.2f}")


def orden_preparar():
    if TRABAJO.exists():
        raise Aviso("ya hay una carpeta trabajo/. Si querés empezar de nuevo, cambiale el nombre: ahí están tus respuestas")
    TRABAJO.mkdir()
    cargar(TRABAJO / "pasadas.db", TABLA, INSERTAR, filas_de_pasadas())
    (TRABAJO / "respuestas.txt").write_text(PLANTILLA, encoding="utf-8")
    print(f"Listo: trabajo/pasadas.db, con {FILAS} filas, y trabajo/respuestas.txt.")
    print(f"SQLite {sqlite3.sqlite_version}")


def orden_semillas():
    ruta = TRABAJO / "semillas.db"
    TRABAJO.mkdir(exist_ok=True)
    if ruta.exists():
        raise Aviso("ya existe trabajo/semillas.db. Si querés empezar de nuevo, cambiale el nombre")
    cargar(ruta, "CREATE TABLE aperturas (\n  id INTEGER PRIMARY KEY,\n  momento TEXT NOT NULL,\n"
                 "  camara TEXT NOT NULL,\n  tarjeta TEXT NOT NULL\n)",
           "INSERT INTO aperturas (momento, camara, tarjeta) VALUES (?, ?, ?)", filas_de_semillas())
    print("Listo: trabajo/semillas.db, con 60000 filas.")


def leer_respuestas():
    ruta = TRABAJO / "respuestas.txt"
    if not ruta.is_file():
        raise Aviso("no está trabajo/respuestas.txt. Corré primero preparar.sh")
    dadas = {}
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*([A-E])\s+(antes|despu[eé]s|before|after)\s*=\s*(\w*)", linea, re.I)
        if m:
            cuando = "antes" if m[2].lower() in ("antes", "before") else "despues"
            dadas[m[1].upper(), cuando] = m[3].upper()
    return dadas


def orden_comprobar():
    dadas = leer_respuestas()
    con = abrir(TRABAJO / "pasadas.db")
    consultas = separar(str(AQUI / "consultas.sql"))
    fallas = []

    # Los planes de referencia salen de SQLite, sobre una tabla igual y vacía.
    limpia = sqlite3.connect(":memory:")
    limpia.execute(TABLA)
    esperado = {(l, "antes"): verbo(limpia, c) for l, c in zip(LETRAS, consultas)}
    limpia.execute(INDICE)
    esperado.update({(l, "despues"): verbo(limpia, c) for l, c in zip(LETRAS, consultas)})
    for (letra, cuando), valor in sorted(esperado.items()):
        dada = dadas.get((letra, cuando), "")
        if dada not in ("SCAN", "SEARCH"):
            fallas.append(f"{letra} {cuando}: falta SCAN o SEARCH")
        elif dada != valor:
            fallas.append(f"{letra} {cuando}: el plan dice otra cosa")

    if con.execute("SELECT 1 FROM sqlite_master WHERE name = 'sqlite_stat1'").fetchone():
        fallas.append("la base tiene estadísticas de ANALYZE, y los planes pueden cambiar: armala de nuevo")
    indices = [r[1] for r in con.execute("PRAGMA index_list(pasadas)")]
    columnas = [[c[2] for c in con.execute("SELECT * FROM pragma_index_info(?)", (i,))] for i in indices]
    if columnas != [["pase", "momento"]]:
        fallas.append("pasadas.db tiene que tener un solo índice, el de la consigna: revisá cuáles hay y sus columnas")
    if con.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
        fallas.append("pasadas.db está dañada: armala de nuevo")
    else:
        # NOT INDEXED obliga a leer la tabla: es la respuesta sin el índice.
        for letra, consulta in zip(LETRAS, consultas):
            sin = consulta.replace("FROM pasadas", "FROM pasadas NOT INDEXED")
            if sorted(con.execute(consulta)) != sorted(con.execute(sin)):
                fallas.append(f"{letra}: con el índice y sin él no salen las mismas filas")
        if con.execute("SELECT count(*) FROM pasadas").fetchone()[0] != FILAS:
            fallas.append(f"pasadas.db no tiene {FILAS} filas: algo se cargó o se borró")
    con.close()
    if fallas:
        print("Todavía no:")
        for f in fallas:
            print("  " + f)
        return 1
    print("Bien: los diez planes coinciden y, con el índice y sin él, salen las mismas filas.")
    print("Esto no revisa tus explicaciones: comparalas con la solución.")
    return 0


def principal(args):
    ordenes = {"preparar": (orden_preparar, 0), "sql": (orden_sql, 2), "pasos": (orden_pasos, 2),
               "costo": (orden_costo, 0), "semillas": (orden_semillas, 0), "comprobar": (orden_comprobar, 0)}
    if not args or args[0] not in ordenes or len(args) - 1 != ordenes[args[0]][1]:
        print(__doc__)
        return 0 if not args else 2
    return ordenes[args[0]][0](*args[1:]) or 0


if __name__ == "__main__":
    # En Windows la consola puede no usar UTF-8.
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        sys.exit(principal(sys.argv[1:]))
    except (Aviso, sqlite3.Error) as error:
        print(f"pasadas.py: {error}", file=sys.stderr)
        sys.exit(1)
