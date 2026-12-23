#!/usr/bin/env python3
"""Revisa cómo quedó partida una planilla. Trabaja en memoria: no cambia tus bases.

    revisar.py preparar             crea trabajo/ con los dos archivos para completar
    revisar.py comprobar club       revisa trabajo/partir-club.sql
    revisar.py comprobar ventas     revisa trabajo/partir-ventas.sql

Hace tres preguntas: si al unir las tablas salen las mismas filas, si también
salen con otras planillas que cumplen las mismas reglas, y si cada dato quedó
en un solo lugar.
"""
import collections
import itertools
import pathlib
import random
import sqlite3
import sys

TRABAJO = pathlib.Path("trabajo")
RONDAS = 30

PLANTILLA_CLUB = """\
-- Corre sobre una base nueva que ya tiene la tabla planilla (club.sql).
-- La primera tabla está resuelta. Las demás son tuyas.
-- Conservá los nombres de las columnas de la planilla.

CREATE TABLE socios (
  socio    INTEGER PRIMARY KEY,
  nombre   TEXT NOT NULL,
  telefono TEXT NOT NULL
);
INSERT INTO socios
SELECT DISTINCT socio, nombre, telefono FROM planilla;

-- Acá van tus otras tablas, cada una con su clave y su INSERT.


-- Y acá, la unión. Tiene que dar las nueve columnas y salir de tus tablas:
-- CREATE VIEW unida AS
-- SELECT ...
"""

PLANTILLA_VENTAS = """\
-- Corre sobre una base nueva que ya tiene la tabla planilla (ventas.sql).
-- Todo es tuyo: las tablas, sus claves, los INSERT y la vista unida.
-- Conservá los nombres de las columnas de la planilla.

"""


def clubes(azar):
    """Una planilla inventada que cumple las reglas del club."""
    contactos = ["Irma", "Raúl", "Delia"]
    sitios = {s: azar.choice(contactos) for s in ("Loma", "Laguna", "Cantera", "Molino")}
    nombres, telefonos = ["Nadia", "Omar", "Sofía"], ["555-0140", "555-0141", "555-0142"]
    socios = {n: (azar.choice(nombres), azar.choice(telefonos)) for n in range(11, 17)}
    recorridas = {f"R{i}": (azar.choice(["2027-05-08", "2027-05-22"]), azar.choice(list(sitios)))
              for i in range(1, 6)}
    filas = []
    for recorrida, (fecha, sitio) in recorridas.items():
        for socio in azar.sample(list(socios), 3):
            tarea = azar.choice(["mapa", "registro", "recepción"])
            for trae in azar.sample(["telescopio", "trípode", "manta", "cuaderno"], azar.randint(1, 3)):
                filas.append((recorrida, fecha, sitio, sitios[sitio], socio, *socios[socio], tarea, trae))
    return filas


def ventas(azar):
    """Una planilla inventada que cumple las reglas de las ventas."""
    socios = {n: azar.choice(["Nadia", "Omar"]) for n in range(11, 15)}
    articulos = {"A1": "guía de aves", "A2": "gorra", "A3": "póster del humedal", "A4": "guía de aves"}
    filas = []
    for i in range(1, 8):
        socio = None if i in (2, 5) else azar.choice(list(socios))
        fecha = azar.choice(["2027-05-08", "2027-05-22"])
        for articulo in azar.sample(list(articulos), azar.randint(1, 3)):
            filas.append((f"V{i}", fecha, socio, socios.get(socio), articulo, articulos[articulo],
                          azar.choice([3000, 3500, 4000]), azar.randint(1, 3)))
    return filas


# De cada caso: quién determina a quién según sus reglas, y quién inventa planillas.
CASOS = {
    "club": ({("recorrida",): ("fecha", "sitio"), ("sitio",): ("contacto",),
              ("socio",): ("nombre", "telefono"), ("recorrida", "socio"): ("tarea",)}, clubes),
    "ventas": ({("venta",): ("fecha", "socio"), ("socio",): ("nombre",), ("articulo",): ("detalle",),
                ("venta", "articulo"): ("precio", "cantidad")}, ventas),
}
PLANTILLAS = {"club": PLANTILLA_CLUB, "ventas": PLANTILLA_VENTAS}


class Error(Exception):
    pass


def determina(reglas, columnas):
    """Todo lo que se conoce a partir de esas columnas, siguiendo las reglas."""
    conocidas = set(columnas)
    crecio = True
    while crecio:
        crecio = False
        for izquierda, derecha in reglas.items():
            if conocidas.issuperset(izquierda) and not conocidas.issuperset(derecha):
                conocidas.update(derecha)
                crecio = True
    return conocidas


def mostrar(columnas, fila):
    return ", ".join(f"{c}={'(vacío)' if v is None else v}" for c, v in zip(columnas, fila))


def partir(crear, filas, script):
    """Arma la planilla en memoria, corre el archivo y borra la planilla.

    Se borra para que la unión salga de las tablas nuevas.
    """
    base = sqlite3.connect(":memory:")
    base.executescript(crear)
    columnas = [c[1] for c in base.execute("PRAGMA table_info(planilla)")]
    if filas is None:
        filas = base.execute("SELECT * FROM planilla").fetchall()
    else:
        base.execute("DELETE FROM planilla")
        base.executemany(f"INSERT INTO planilla VALUES ({','.join('?' * len(columnas))})", filas)
        base.commit()
    base.executescript(script)
    if base.execute("SELECT count(*) FROM sqlite_master WHERE type = 'view' AND name = 'unida'").fetchone()[0] == 0:
        raise Error("falta la vista unida: CREATE VIEW unida AS SELECT ...")
    base.execute("DROP TABLE planilla")
    try:
        cursor = base.execute("SELECT * FROM unida")
    except sqlite3.OperationalError as error:
        if "planilla" in str(error):
            raise Error("la vista unida lee la planilla: tiene que salir de tus tablas") from None
        raise
    salida = [c[0] for c in cursor.description]
    if sorted(salida) != sorted(columnas):
        raise Error(f"unida tiene que dar estas columnas, una vez cada una: {', '.join(columnas)}")
    orden = [salida.index(c) for c in columnas]
    unidas = [tuple(fila[i] for i in orden) for fila in cursor]
    return base, columnas, filas, unidas


def diferencias(columnas, filas, unidas):
    antes, ahora = collections.Counter(filas), collections.Counter(unidas)
    faltan, sobran = list((antes - ahora).elements()), list((ahora - antes).elements())
    avisos = [f"  falta: {mostrar(columnas, f)}" for f in faltan[:2]]
    avisos += [f"  sobra: {mostrar(columnas, f)}" for f in sobran[:2]]
    return len(faltan), len(sobran), avisos


def estructura(base, reglas, columnas, filas):
    """Busca datos guardados más de una vez y claves que no corresponden."""
    problemas = []
    lugares = collections.defaultdict(list)
    tablas = [t for (t,) in base.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite\\_%' ESCAPE '\\' ORDER BY name")]
    for tabla in tablas:
        info = base.execute("SELECT name, pk FROM pragma_table_info(?)", (tabla,)).fetchall()
        propias = [c for c, _ in info]
        clave = [c for c, pk in info if pk]
        ajenas = [c for c in propias if c not in columnas]
        if ajenas:
            raise Error(f"{tabla} tiene columnas que no están en la planilla: {', '.join(ajenas)}. "
                        "Puede ser un buen diseño, pero este verificador no lo sabe leer")
        for c in propias:
            lugares[c].append(tabla)
        sueltas = [c for c in propias if clave and c not in determina(reglas, clave)]
        if not clave:
            problemas.append(f"{tabla} no tiene PRIMARY KEY")
        elif sueltas:
            problemas.append(f"en {tabla}, según las reglas, {', '.join(clave)} no alcanza "
                             f"para decir {', '.join(sueltas)}")
        for n in range(1, len(clave)):
            for parte in itertools.combinations(clave, n):
                if determina(reglas, parte).issuperset(clave):
                    problemas.append(f"la clave de {tabla} tiene columnas de más: alcanza con {', '.join(parte)}")
        for n in () if sueltas else (1, 2):
            for izquierda in itertools.combinations(propias, n):
                sabe = determina(reglas, izquierda)
                menores = [determina(reglas, (c,)) for c in izquierda] if n == 2 else []
                nuevas = [c for c in propias if c in sabe and c not in izquierda and not any(c in m for m in menores)]
                if nuevas and not sabe.issuperset(propias):
                    problemas.append(f"en {tabla} se repite {', '.join(nuevas)}: "
                                     f"depende solo de {', '.join(izquierda)}")
        indices = [columnas.index(c) for c in propias]
        posibles = {tuple(f[i] for i in indices) for f in filas}
        nombres = ", ".join(f'"{c}"' for c in propias)
        for fila in base.execute(f'SELECT {nombres} FROM "{tabla}"'):
            if any(v is None for c, v in zip(propias, fila) if c in clave):
                problemas.append(f"{tabla} tiene una fila con la clave vacía")
            elif fila not in posibles:
                problemas.append(f"{tabla} tiene una fila que la planilla no dice: {mostrar(propias, fila)}")
            else:
                continue
            break
    for izquierda, derecha in reglas.items():
        for c in derecha:
            if not lugares[c]:
                problemas.append(f"ninguna tabla guarda {c}")
            elif c not in {i for reg in reglas for i in reg} and len(lugares[c]) > 1:
                problemas.append(f"{c} está en más de una tabla: {', '.join(lugares[c])}")
            elif not any(set(izquierda) <= {x for x in lugares if t in lugares[x]} for t in lugares[c]):
                problemas.append(f"ninguna tabla dice {c} según {', '.join(izquierda)}")
    return problemas


def comprobar(caso):
    reglas, inventar = CASOS[caso]
    archivo = TRABAJO / f"partir-{caso}.sql"
    if not archivo.exists():
        raise Error(f"no está {archivo}: corré primero preparar")
    script = archivo.read_text("utf-8")
    crear = pathlib.Path(f"{caso}.sql").read_text("utf-8")
    try:
        base, columnas, filas, unidas = partir(crear, None, script)
    except sqlite3.Error as error:
        pista = " (acá van solo instrucciones de SQL, no comandos con punto)" if 'near "."' in str(error) else ""
        raise Error(f"SQLite no pudo correr {archivo}: {error}{pista}") from None
    bien = True

    faltan, sobran, avisos = diferencias(columnas, filas, unidas)
    print(f"1. Con la planilla de la clase: {len(filas)} filas; al unir, {len(unidas)}. "
          f"Faltan {faltan} y sobran {sobran}.")
    print(*avisos, sep="\n", end="\n" if avisos else "")
    bien &= not avisos

    azar = random.Random()
    for ronda in range(1, RONDAS + 1):
        try:
            _, _, otras, unidas = partir(crear, inventar(azar), script)
            faltan, sobran, avisos = diferencias(columnas, otras, unidas)
        except sqlite3.Error as error:
            faltan, sobran, avisos = None, None, [f"  SQLite se detuvo: {error}"]
        if avisos:
            cuenta = "" if faltan is None else f" Faltan {faltan} y sobran {sobran}."
            print(f"2. Con otra planilla que cumple las mismas reglas: no.{cuenta}")
            print(*avisos, sep="\n")
            bien = False
            break
    else:
        print(f"2. Con otras {RONDAS} planillas que cumplen las mismas reglas: salen las mismas filas.")

    problemas = estructura(base, reglas, columnas, filas)
    print("3. Cada dato en un solo lugar:", "no." if problemas else "sí.")
    for problema in problemas:
        print(f"  {problema}")
    bien &= not problemas
    print("Está bien." if bien else "Todavía no: revisá lo que marca cada punto.")
    return 0 if bien else 1


def preparar():
    if TRABAJO.exists():
        raise Error("ya existe trabajo/: cambiale el nombre si querés empezar de nuevo")
    TRABAJO.mkdir()
    for caso, texto in PLANTILLAS.items():
        (TRABAJO / f"partir-{caso}.sql").write_text(texto, "utf-8")
    print("Listo: completá trabajo/partir-club.sql y, en la parte 5, trabajo/partir-ventas.sql.")
    return 0


def main(argumentos):
    if argumentos == ["preparar"]:
        return preparar()
    if len(argumentos) == 2 and argumentos[0] == "comprobar" and argumentos[1] in CASOS:
        return comprobar(argumentos[1])
    print(__doc__.strip())
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Error as error:
        print(f"No se pudo revisar: {error}.", file=sys.stderr)
        sys.exit(1)
