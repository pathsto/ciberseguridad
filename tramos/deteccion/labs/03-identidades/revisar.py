"""Prepara trabajo/ y revisa lo que escribas ahí. Dice qué mirar, no la respuesta.

  python3 revisar.py preparar
  python3 revisar.py tabla|prediccion|union|todo
"""
import csv
import random
import sqlite3
import sys
from datetime import datetime, timedelta

from amancay import (ARCHIVOS, EVENTOS, FORMATO, LAB, TRABAJO, Aviso, correr, filas_de_eventos,
                     leer_identidad, leer_identidades, llenar)

COMPARTIDA = "mostrador (compartida)"
BUENA = [
    ("irene-paz", "ingresos", "ipaz", "2026-03-02T12:00:00Z", None),
    ("tomas-luna", "ingresos", "tluna", "2026-03-02T12:00:00Z", None),
    (COMPARTIDA, "ingresos", "mostrador", "2026-03-02T12:00:00Z", None),
    ("copias", "ingresos", "copias", "2026-03-02T12:00:00Z", None),
    ("rocio-vera", "ingresos", "fichas", "2026-08-03T12:00:00Z", "2026-12-02T13:00:00Z"),
    ("tomas-luna", "ingresos", "fichas", "2026-12-02T13:00:00Z", None),
    ("irene-paz", "base", "irene", "2026-03-02T12:00:00Z", None),
    ("rocio-vera", "base", "rocio", "2026-03-02T12:00:00Z", "2026-12-02T21:00:00Z"),
    ("asistente-catalogo", "base", "fichas", "2026-10-01T12:00:00Z", None),
    ("puesto-1", "flujos", "10.6.1.20", "2026-11-30T11:00:00Z", "2026-12-01T21:00:00Z"),
    ("bibliobus", "flujos", "10.6.1.20", "2026-12-01T22:30:00Z", "2026-12-03T15:00:00Z"),
    ("puesto-1", "flujos", "10.6.1.21", "2026-12-01T22:40:00Z", None),
    ("bibliobus", "flujos", "10.6.1.22", "2026-12-03T15:05:00Z", None),
    ("asistente-catalogo", "agente", "asistente-catalogo", "2026-10-01T12:00:00Z", None),
    ("irene-paz", "agente", "P-21", "2026-12-01T13:00:00Z", "2026-12-01T15:00:00Z"),
    ("tomas-luna", "agente", "P-22", "2026-12-03T13:00:00Z", "2026-12-03T14:00:00Z"),
    (COMPARTIDA, "agente", "P-23", "2026-12-02T17:00:00Z", "2026-12-02T18:00:00Z"),
]
# Las tres filas que ya vienen escritas: una por cada papel.
HECHAS = (0, 9, 14)
# Los doce eventos que se predicen, por hora y fuente.
DOCE = (("2026-12-01T12:05:10Z", "ingresos"), ("2026-12-01T13:40:00Z", "base"),
        ("2026-12-01T14:20:00Z", "ingresos"), ("2026-12-01T14:30:00Z", "agente"),
        ("2026-12-01T14:30:05Z", "base"), ("2026-12-01T20:50:00Z", "flujos"),
        ("2026-12-01T21:40:00Z", "flujos"), ("2026-12-02T12:41:07Z", "ingresos"),
        ("2026-12-02T13:00:00Z", "ingresos"), ("2026-12-02T14:10:00Z", "flujos"),
        ("2026-12-02T17:30:00Z", "agente"), ("2026-12-03T11:15:00Z", "base"))
TABLA = """\
# Identidades: irene-paz, tomas-luna, rocio-vera, copias, asistente-catalogo, puesto-1, bibliobus
# y mostrador (compartida). Las horas van en UTC. «hasta» vacío quiere decir que sigue vigente.
identidad,fuente,nombre,desde,hasta
"""
NADIE = {"", "ninguna", "ninguno", "nadie", "none", "nobody", "null", "no", "sin-identidad"}


def quienes(nombre, fuente, hora, tabla):
    """Las identidades que tenían ese nombre en esa fuente a esa hora. Es la referencia: no usa SQL."""
    return [i for i, f, n, desde, hasta in tabla
            if nombre is not None and (f, n) == (fuente, nombre) and desde <= hora and (hasta is None or hora < hasta)]


def esperado(eventos, tabla):
    """id -> (quien, a_pedido_de, grupo), para una tabla sin períodos pisados."""
    salida = {}
    for fila in eventos:
        e = dict(zip(EVENTOS, fila))
        if e["accion"] == "señal":
            continue
        quien = (quienes(e["actor"] or e["origen"], e["fuente"], e["hora"], tabla) or [None])[0]
        pide = (quienes(e["en_nombre_de"], e["fuente"], e["hora"], tabla) or [None])[0]
        grupo = "sin identidad" if quien is None else "dudoso" if quien.endswith("(compartida)") else "una identidad"
        salida[e["id"]] = (quien, pide, grupo)
    return salida


def preparar():
    TRABAJO.mkdir(parents=True)
    con = sqlite3.connect(TRABAJO / "amancay.db")
    eventos = filas_de_eventos()
    llenar(con, eventos, [])
    con.close()
    with open(TRABAJO / "identidades.csv", "w", encoding="utf-8") as f:
        f.write(TABLA)
        for n in HECHAS:
            f.write(",".join(v or "" for v in BUENA[n]) + "\n")
    with open(TRABAJO / "prediccion.csv", "w", encoding="utf-8") as f:
        f.write("id,quien,a_pedido_de\n")
        f.writelines(f"{i},,\n" for i in los_doce(eventos))
    (TRABAJO / "union.sql").write_text((LAB / "union.sql").read_text(encoding="utf-8"), encoding="utf-8")
    print(f"Listo {TRABAJO.name}/: la base, con {len(eventos)} filas en eventos, y tres archivos para completar.")


def los_doce(eventos):
    por_clave = {}
    for fila in eventos:
        e = dict(zip(EVENTOS, fila))
        if e["accion"] != "señal":
            por_clave[e["hora"], e["fuente"]] = e["id"]
    return [por_clave[c] for c in DOCE]


# --- La tabla


def periodos(tabla):
    """(fuente, nombre) -> períodos en orden. Dos seguidos de la misma identidad cuentan como uno."""
    por_nombre = {}
    for identidad, fuente, nombre, desde, hasta in sorted(tabla, key=lambda f: (f[3], f[4] or "9999")):
        lista = por_nombre.setdefault((fuente, nombre), [])
        if lista and lista[-1][0] == identidad and lista[-1][2] == desde:
            lista[-1] = (identidad, lista[-1][1], hasta)
        else:
            lista.append((identidad, desde, hasta))
    return por_nombre


def revisar_tabla():
    tuya, buena = periodos(leer_identidades(TRABAJO / "identidades.csv")), periodos(BUENA)
    avisos = []
    for clave in buena:
        que, bien, mal = " ".join(clave), buena[clave], tuya.get(clave)
        if mal is None:
            avisos.append(f"{que}: falta. ¿En qué papel aparece ese nombre?")
        elif mal == bien:
            continue
        elif any(a[2] is None or b[1] < a[2] for a, b in zip(mal, mal[1:])):
            avisos.append(f"{que}: hay períodos que se pisan. Una cuenta compartida va en una sola fila.")
        elif len(mal) != len(bien):
            avisos.append(f"{que}: revisá cuántos dueños tuvo ese nombre en esa fuente.")
        else:
            for (i, d, h), (bi, bd, bh) in zip(mal, bien):
                for campo, distinto in (("la identidad", i != bi), ("«desde»", d != bd), ("«hasta»", h != bh)):
                    if distinto:
                        avisos.append(f"{que}: revisá {campo}.")
    avisos += [f"{f} {n}: ese nombre no está en los papeles de esa fuente." for f, n in tuya if (f, n) not in buena]
    if avisos:
        raise Aviso("\n".join(avisos))
    print("Tabla: todos los nombres y los períodos coinciden con los papeles.")


# --- La predicción


def revisar_prediccion():
    eventos = filas_de_eventos()
    bien, pedidos = esperado(eventos, BUENA), los_doce(eventos)
    try:
        filas = list(csv.reader((TRABAJO / "prediccion.csv").read_text(encoding="utf-8-sig").splitlines()))
    except OSError:
        raise Aviso("No encuentro prediccion.csv.") from None
    tuyas = {}
    for f in filas:
        f = [c.strip() for c in f] + ["", ""]
        if f[0].lower() in pedidos:
            tuyas[f[0].lower()] = f[1:3]

    def igual(texto, identidad):
        leida = leer_identidad(texto)
        if identidad is None:
            return leida in NADIE
        return leida == identidad or (identidad == COMPARTIDA and leida in ("dudoso", "dudosa", "doubtful"))

    avisos = []
    for i in pedidos:
        quien, pide = tuyas.get(i, ("", ""))
        if not quien:
            avisos.append(f"{i}: falta quién actuó. Si no se puede unir con nadie, escribí «ninguna».")
            continue
        if not igual(quien, bien[i][0]):
            avisos.append(f"{i}: revisá quién actuó.")
        if not igual(pide, bien[i][1]):
            avisos.append(f"{i}: revisá a pedido de quién.")
    if avisos:
        raise Aviso("\n".join(avisos))
    print("Predicción: los doce eventos coinciden.")


# --- La unión


def ronda(numero):
    """Otra base inventada: eventos, identidades y qué prueba cada evento."""
    azar = random.Random(numero)
    base = datetime(2027, 3, 1) + timedelta(days=azar.randrange(200))
    hora = lambda minutos: (base + timedelta(minutes=minutos)).strftime(FORMATO)
    gente = [f"persona-{n}" for n in azar.sample(range(10, 99), 4)]
    nombre = f"cuenta{azar.randrange(100)}"
    a, b, c = sorted(azar.sample(range(100, 900), 3))
    tabla = [
        (gente[0], "ingresos", nombre, hora(0), hora(a)), (gente[1], "ingresos", nombre, hora(a), None),
        (gente[2], "base", nombre, hora(0), None),
        (gente[0], "flujos", "10.9.9.9", hora(0), hora(b)), (gente[1], "flujos", "10.9.9.9", hora(c), None),
        ("puesto (compartida)", "ingresos", "puesto", hora(0), None),
        ("ayudante", "agente", "ayudante", hora(0), None), (gente[3], "agente", "P-1", hora(a), hora(b)),
        ("puesto (compartida)", "agente", "P-2", hora(0), None),
        (gente[2], "base", "P-1", hora(0), None),
    ]
    azar.shuffle(tabla)
    casos = [
        ("ingresos", nombre, None, a, "la hora es justo el «desde» de una fila y el «hasta» de otra"),
        ("ingresos", nombre, None, a - 1, "un nombre que tuvo otro dueño antes"),
        ("ingresos", nombre, None, 0, "la hora es justo el primer «desde»"),
        ("ingresos", nombre, None, 950, "un período vigente, con «hasta» vacío"),
        ("base", nombre, None, a + 1, "el mismo nombre existe en otra fuente"),
        ("flujos", "10.9.9.9", None, b, "la hora es justo el «hasta», y no sigue nadie"),
        ("flujos", "10.9.9.9", None, c, "la hora es justo el «desde»"),
        ("flujos", "10.9.9.7", None, 50, "un nombre que no está en la tabla"),
        ("base", None, None, 60, "la fuente no anotó quién fue"),
        ("ingresos", "puesto", None, 70, "una cuenta compartida"),
        ("agente", "ayudante", "P-1", a, "un permiso que empieza justo a esa hora"),
        ("agente", "ayudante", "P-1", b, "un permiso que termina justo a esa hora"),
        ("agente", "ayudante", "P-1", a - 1, "un permiso que todavía no había empezado"),
        ("agente", "ayudante", "P-2", 80, "un permiso pedido desde una cuenta compartida"),
        ("agente", "P-1", "ayudante", a, "quién actuó y quién lo pidió no son lo mismo"),
        ("ingresos", None, None, 90, "una señal, que no es un acto de nadie"),
    ]
    azar.shuffle(casos)
    eventos, que = [], {}
    for n, (fuente, actor, pide, minuto, caso) in enumerate(casos, 1):
        i = f"{ARCHIVOS[fuente]}:{n}"
        actor, origen = (None, actor) if fuente == "flujos" else (actor, "10.9.9.9" if n % 2 else None)
        e = dict.fromkeys(EVENTOS)
        e.update(id=i, hora=hora(minuto), hora_llegada=hora(minuto + 1), fuente=fuente, equipo="equipo", actor=actor,
                 en_nombre_de=pide, accion="señal" if caso.startswith("una señal") else "leer", origen=origen, original=i)
        eventos.append(tuple(e.values()))
        que[i] = caso
    return eventos, tabla, que


def comparar_union(sql, eventos, tabla, que=None):
    con = sqlite3.connect(":memory:")
    llenar(con, eventos, tabla)
    con.execute("PRAGMA query_only = ON")
    columnas, filas = correr(con, sql)
    con.close()
    columnas = [c.lower() for c in columnas]
    for c in ("id", "quien", "a_pedido_de", "grupo"):
        if columnas.count(c) != 1:
            raise Aviso(f"Tiene que haber una columna que se llame {c}, y una sola.")
    lugar = [columnas.index(c) for c in ("id", "quien", "a_pedido_de", "grupo")]
    bien, tuyas = esperado(eventos, tabla), {}
    for f in filas:
        tuyas.setdefault(f[lugar[0]], []).append(tuple(f[n] for n in lugar[1:]))
    avisos = []
    for i in sorted(bien.keys() | tuyas.keys(), key=str):
        pista = f" Caso: {que[i]}." if que and i in que else ""
        if i not in bien:
            avisos.append(f"{i}: no tendría que salir.{pista}")
        elif i not in tuyas:
            avisos.append(f"{i}: se perdió.{pista}")
        elif len(tuyas[i]) > 1:
            avisos.append(f"{i}: sale {len(tuyas[i])} veces.{pista}")
        else:
            for campo, tuyo, va in zip(("quien", "a_pedido_de", "grupo"), tuyas[i][0], bien[i]):
                if tuyo != va:
                    avisos.append(f"{i}: revisá {campo}.{pista}")
                    break
    return avisos


def revisar_union():
    try:
        sql = (TRABAJO / "union.sql").read_text(encoding="utf-8")
    except OSError:
        raise Aviso("No encuentro union.sql.") from None
    avisos = comparar_union(sql, filas_de_eventos(), BUENA)
    if avisos:
        raise Aviso("\n".join(["Con los eventos de Amancay:"] + avisos))
    for numero in range(1, 41):
        eventos, tabla, que = ronda(numero)
        avisos = comparar_union(sql, eventos, tabla, que)
        if avisos:
            raise Aviso("\n".join(["Con Amancay da bien, pero con otros datos inventados no:"] + avisos))
    print("Unión: cada evento sale una vez y con quien corresponde, en Amancay y en 40 bases más.")


def main(args):
    partes = {"tabla": revisar_tabla, "prediccion": revisar_prediccion, "union": revisar_union}
    if args == ["preparar"]:
        preparar()
        return 0
    if len(args) != 1 or args[0] not in (*partes, "todo"):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    mal = 0
    for parte in partes if args[0] == "todo" else args:
        try:
            partes[parte]()
        except Aviso as e:
            mal = 1
            print(f"Todavía no ({parte}).\n{e}")
    return mal


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
