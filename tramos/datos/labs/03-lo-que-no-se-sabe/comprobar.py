"""Prepara trabajo/ y revisa las consultas de quien estudia.

Uso: python3 comprobar.py preparar | tres | revisar | sin-aprobar | todo

Cada consulta se corre sobre la base de la práctica y sobre otras bases armadas al azar
con la misma forma. Lo que tiene que salir se calcula en Python, fila por fila, sin SQL.
"""
import random
import sqlite3
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"

PEDIDOS = {
    "vera": "los accesos que aprobó Vera",
    "otra": "los accesos que aprobó otra persona",
    "no-se-sabe": "los accesos donde no se sabe quién aprobó",
    "revisar": "los accesos a la incubadora donde no consta que los aprobó Vera",
    "sin-aprobar": "las personas de equipo que no figuran como quien aprobó",
}
PARTES = {
    "tres": ["vera", "otra", "no-se-sabe"],
    "revisar": ["revisar"],
    "sin-aprobar": ["sin-aprobar"],
    "todo": list(PEDIDOS),
}
DADA = """SELECT nombre
FROM equipo
WHERE nombre NOT IN (SELECT aprobo FROM accesos);
"""


class Falla(Exception):
    pass


def en_filas(cuantas):
    return "1 fila" if cuantas == 1 else f"{cuantas} filas"


def preparar():
    if TRABAJO.exists():
        raise Falla("Ya hay una carpeta trabajo/: ahí están tus consultas. Cambiale el nombre y volvé a correrlo.")
    TRABAJO.mkdir()
    for nombre in ("ejemplo", "accesos", "taller"):
        base = sqlite3.connect(TRABAJO / f"{nombre}.db")
        base.executescript((AQUI / f"{nombre}.sql").read_text(encoding="utf-8"))
        base.close()
    for nombre, pedido in PEDIDOS.items():
        texto = f"-- Tiene que traer {pedido}.\n"
        if nombre == "sin-aprobar":
            texto += DADA
        (TRABAJO / f"{nombre}.sql").write_text(texto, encoding="utf-8")
    print("Listo: trabajo/ tiene tres bases (.db) y cinco archivos para tus consultas (.sql).")


def esperado(nombre, accesos, equipo):
    """Lo que tiene que salir, contado: cada valor de la primera clave con sus repeticiones."""
    if nombre == "sin-aprobar":
        figuran = {aprobo for *_, aprobo in accesos if aprobo is not None}
        return Counter(persona for persona in equipo if persona not in figuran)
    regla = {
        "vera": lambda lugar, aprobo: aprobo == "Vera",
        "otra": lambda lugar, aprobo: aprobo is not None and aprobo != "Vera",
        "no-se-sabe": lambda lugar, aprobo: aprobo is None,
        "revisar": lambda lugar, aprobo: lugar == "incubadora" and aprobo != "Vera",
    }[nombre]
    return Counter(id_ for id_, _, lugar, aprobo in accesos if regla(lugar, aprobo))


def leer(nombre):
    archivo = TRABAJO / f"{nombre}.sql"
    if not archivo.is_file():
        raise Falla(f"no encuentro trabajo/{nombre}.sql. ¿Corriste «bash preparar.sh»?")
    texto = archivo.read_text(encoding="utf-8")
    if any(linea.lstrip().startswith(".") for linea in texto.splitlines()):
        raise Falla("el archivo lleva solo la consulta. Las órdenes que empiezan con punto van en la consola.")
    return texto


def correr(base, nombre, consulta):
    """Las filas que devuelve la consulta, contadas por su id o por el nombre."""
    columna = "nombre" if nombre == "sin-aprobar" else "id"
    try:
        cursor = base.execute(consulta)
    except (sqlite3.Error, sqlite3.Warning) as error:
        raise Falla(f"SQLite no pudo correr la consulta: {error}") from None
    if cursor.description is None:
        raise Falla("todavía no tiene una consulta que devuelva filas.")
    columnas = [d[0].lower() for d in cursor.description]
    if columna not in columnas:
        raise Falla(f"mostrá la columna {columna}: sin ella no se sabe qué fila es cada una.")
    donde = columnas.index(columna)
    try:
        return Counter(fila[donde] for fila in cursor)
    except sqlite3.Error as error:
        raise Falla(f"SQLite no pudo terminar la consulta: {error}") from None


def armar(accesos, equipo):
    base = sqlite3.connect(":memory:")
    base.execute("CREATE TABLE accesos (id INTEGER PRIMARY KEY, persona TEXT NOT NULL, lugar TEXT NOT NULL, aprobo TEXT)")
    base.execute("CREATE TABLE equipo (nombre TEXT NOT NULL PRIMARY KEY)")
    base.executemany("INSERT INTO accesos VALUES (?, ?, ?, ?)", accesos)
    base.executemany("INSERT INTO equipo VALUES (?)", [(n,) for n in equipo])
    base.commit()
    base.execute("PRAGMA query_only = ON")
    return base


def al_azar():
    """Bases con la misma forma: sin datos que falten, con todos los datos faltantes y mezcladas."""
    azar = random.Random()
    equipo = ["Vera", "Nico", "Olga", "Ramiro", "Delfina"]
    lugares = ["incubadora", "depósito", "jardín", "oficina"]
    for vuelta in range(60):
        falta = {0: 0.0, 1: 1.0}.get(vuelta, azar.uniform(0.1, 0.6))
        aprueban = azar.sample(equipo, azar.randint(1, 4))
        accesos = [
            (id_, azar.choice(["Bruno", "Carla", "Dante"]), azar.choice(lugares),
             None if azar.random() < falta else azar.choice(aprueban))
            for id_ in azar.sample(range(20, 200), 16)
        ]
        yield accesos, equipo


def original():
    base = sqlite3.connect(":memory:")
    base.executescript((AQUI / "accesos.sql").read_text(encoding="utf-8"))
    accesos = base.execute("SELECT id, persona, lugar, aprobo FROM accesos").fetchall()
    equipo = [n for (n,) in base.execute("SELECT nombre FROM equipo")]
    base.close()
    return accesos, equipo


def revisar_una(nombre):
    consulta = leer(nombre)
    accesos, equipo = original()
    salio = correr(armar(accesos, equipo), nombre, consulta)
    tenia = esperado(nombre, accesos, equipo)
    faltan, sobran = sum((tenia - salio).values()), sum((salio - tenia).values())
    if faltan or sobran:
        raise Falla(f"devuelve {en_filas(sum(salio.values()))}; faltan {faltan} y sobran {sobran}.")
    for accesos, equipo in al_azar():
        if correr(armar(accesos, equipo), nombre, consulta) != esperado(nombre, accesos, equipo):
            raise Falla("anda con esta base y falla con otra de la misma forma. ¿Escribiste algún valor de más?")
    return sum(salio.values())


def comprobar(parte):
    mal = False
    for nombre in PARTES[parte]:
        try:
            print(f"bien  {nombre}.sql: {en_filas(revisar_una(nombre))}")
        except Falla as falla:
            mal = True
            print(f"MAL   {nombre}.sql: {falla}")
    return 1 if mal else 0


def main(argumentos):
    if argumentos == ["preparar"]:
        preparar()
        return 0
    if len(argumentos) == 1 and argumentos[0] in PARTES:
        return comprobar(argumentos[0])
    print("Uso: bash check.sh [tres | revisar | sin-aprobar]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Falla as falla:
        print(falla, file=sys.stderr)
        sys.exit(1)
