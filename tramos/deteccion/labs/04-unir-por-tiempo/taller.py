#!/usr/bin/env python3
"""Laboratorio de la clase 4 de Detección: unir por tiempo.

Uso:
  python3 taller.py preparar                    crea trabajo/ con las bases y los archivos
  python3 taller.py mostrar [opciones]          muestra los ingresos, en orden de hora
  python3 taller.py correr <archivo> [opciones] corre una consulta y muestra las filas
  python3 taller.py comprobar [parte]           a-mano, por-hora, regla o a-tal-hora

Opciones:
  --base veinte|bordes|otra    qué registros usar; si no se dice, veinte
  --corte 2026-11-18T15:10:00Z el valor de :corte dentro de la consulta

Sale con 0 si todo está bien, con 1 si algo no da lo esperado y con 2 si no
pudo leer algo. Las consultas abren la base en modo de solo lectura.
"""
import csv
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
BASES = ("veinte", "bordes", "otra")
COLUMNAS = ("id", "hora", "hora_llegada", "fuente", "equipo", "actor", "en_nombre_de", "accion",
            "objeto", "resultado", "origen", "original", "repite")

# La vista une cada ingreso con su identidad: «desde» entra, «hasta» no, y un
# «hasta» vacío quiere decir que sigue vigente.
TABLAS = """
CREATE TABLE eventos (
  id TEXT PRIMARY KEY, hora TEXT NOT NULL, hora_llegada TEXT NOT NULL, fuente TEXT NOT NULL,
  equipo TEXT, actor TEXT, en_nombre_de TEXT, accion TEXT, objeto TEXT, resultado TEXT,
  origen TEXT, original TEXT NOT NULL, repite TEXT
);
CREATE TABLE identidades (
  identidad TEXT NOT NULL, fuente TEXT NOT NULL, nombre TEXT NOT NULL, desde TEXT NOT NULL, hasta TEXT
);
CREATE VIEW ingresos AS
SELECT e.id, e.hora, e.hora_llegada, e.fuente, e.equipo, e.actor, i.identidad, e.resultado, e.repite
FROM eventos AS e
JOIN identidades AS i
  ON i.fuente = e.fuente AND i.nombre = e.actor
 AND e.hora >= i.desde AND (i.hasta IS NULL OR e.hora < i.hasta)
WHERE e.accion = 'ingreso';
"""

ARCHIVOS = {
    "a-mano.txt": """\
# Tu lista hecha a mano. Un renglón por cada ingreso correcto de los veinte
# eventos: su id y tu veredicto, que puede ser avisa, dudoso o no.
# Los renglones que empiezan con # no cuentan. Así se escribe, con un id que no existe:
#   ingresos.log:9999 dudoso
""",
    "por-hora.sql": """\
-- Pedido: las identidades que, en una misma hora de reloj, tienen cinco ingresos
-- fallidos o más y al menos uno correcto. No cuentes las filas con repite.
-- Columnas, con estos nombres: identidad y hora_de_reloj (por ejemplo 2026-11-17 14).
-- Podés sumar otras columnas.

""",
    "regla.sql": """\
-- Pedido: la regla de la clase, con una ventana de diez minutos que se mueve.
-- Una fila por cada ingreso correcto que avisa o queda dudoso.
-- Columnas, con estos nombres: id (el del ingreso correcto) y veredicto, que
-- dice avisa o dudoso. Podés sumar otras columnas.

""",
    "a-tal-hora.sql": """\
-- Pedido: la misma regla, solo con los registros que ya habían llegado a la
-- hora :corte, incluidos los que llegaron justo entonces.
-- Copiá tu regla.sql y agregale esa condición. :corte se escribe así, con los
-- dos puntos y sin comillas; el valor se lo pasa el programa.

""",
}


class NoSeLee(Exception):
    """El archivo, la base o la consulta no se pudieron leer."""


def crear_base(filas, destino=":memory:"):
    """Carga eventos e identidades. Un campo vacío del CSV se guarda como NULL."""
    base = sqlite3.connect(str(destino))
    base.executescript(TABLAS)
    marcas = ", ".join("?" * len(COLUMNAS))
    base.executemany(f"INSERT INTO eventos VALUES ({marcas})",
                     [[fila[c] or None for c in COLUMNAS] for fila in filas])
    with open(AQUI / "datos" / "identidades.csv", encoding="utf-8", newline="") as archivo:
        base.executemany("INSERT INTO identidades VALUES (?, ?, ?, ?, ?)",
                         [[dato or None for dato in fila.values()] for fila in csv.DictReader(archivo)])
    base.commit()
    return base


def leer_filas(nombre):
    with open(AQUI / "datos" / f"{nombre}.csv", encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))


def abrir(nombre):
    archivo = TRABAJO / f"{nombre}.db"
    if not archivo.is_file():
        if nombre == "otra":
            raise NoSeLee("Todavía no hay trabajo/otra.db: se guarda solo cuando una consulta falla con otros datos.")
        raise NoSeLee("Falta la base. Empezá con: python3 taller.py preparar")
    return sqlite3.connect(archivo.as_uri() + "?mode=ro", uri=True)


def leer_consulta(ruta):
    try:
        texto = Path(ruta).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        raise NoSeLee(f"No puedo leer {ruta}: {error}")
    if not "".join(r for r in texto.splitlines() if not r.strip().startswith("--")).strip():
        raise NoSeLee(f"{ruta} todavía no tiene una consulta.")
    return texto


def correr(base, texto, corte=None):
    """Devuelve los nombres de las columnas y las filas."""
    try:
        cursor = base.execute(texto, {} if corte is None else {"corte": corte})
        if cursor.description is None:
            raise NoSeLee("La consulta no devuelve filas: tiene que ser un SELECT.")
        return [d[0] for d in cursor.description], cursor.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as error:
        if ":corte" in str(error) or "binding" in str(error):
            raise NoSeLee("La consulta usa :corte y falta decirle una hora: agregá --corte 2026-11-18T15:10:00Z")
        raise NoSeLee(f"SQLite no pudo correr la consulta: {error}")


def tabla(nombres, filas):
    celdas = [list(nombres)] + [["NULL" if d is None else str(d) for d in fila] for fila in filas]
    anchos = [max(len(fila[n]) for fila in celdas) for n in range(len(nombres))]
    for fila in celdas:
        print("  ".join(dato.ljust(ancho) for dato, ancho in zip(fila, anchos)).rstrip())
    print(f"({len(filas)} {'fila' if len(filas) == 1 else 'filas'})")


def preparar():
    if TRABAJO.exists():
        raise NoSeLee("Ya hay una carpeta trabajo/. Para empezar de nuevo, cambiale el nombre.")
    TRABAJO.mkdir()
    for nombre in ("veinte", "bordes"):
        crear_base(leer_filas(nombre), TRABAJO / f"{nombre}.db").close()
    for nombre, texto in ARCHIVOS.items():
        (TRABAJO / nombre).write_text(texto, encoding="utf-8")
    print(f"Listo. En trabajo/ están las bases y los archivos para completar. SQLite {sqlite3.sqlite_version}.")


def opciones(argumentos):
    base, corte, resto = "veinte", None, []
    pendientes = iter(argumentos)
    for dato in pendientes:
        if dato in ("--base", "--corte"):
            valor = next(pendientes, None)
            if valor is None:
                raise NoSeLee(f"Falta el valor de {dato}.")
            if dato == "--base":
                base = valor
            else:
                corte = valor
        else:
            resto.append(dato)
    if corte is not None:
        try:
            datetime.strptime(corte, "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            raise NoSeLee(f"No entiendo la hora «{corte}». Va así, en UTC: 2026-11-18T15:10:00Z")
    if base not in BASES:
        raise NoSeLee(f"No hay una base «{base}». Están: {', '.join(BASES)}.")
    return base, corte, resto


def main(argumentos):
    base, corte, resto = opciones(argumentos)
    orden, resto = (resto[0], resto[1:]) if resto else ("", [])
    if orden == "preparar" and not resto:
        preparar()
    elif orden == "mostrar" and not resto:
        tabla(*correr(abrir(base), "SELECT id, hora, equipo, actor, identidad, resultado, repite "
                                   "FROM ingresos ORDER BY hora, id"))
    elif orden == "correr" and len(resto) == 1:
        tabla(*correr(abrir(base), leer_consulta(resto[0]), corte))
    elif orden == "comprobar" and len(resto) <= 1:
        import revisar
        return revisar.comprobar(resto)
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except NoSeLee as problema:
        print(problema, file=sys.stderr)
        sys.exit(2)
