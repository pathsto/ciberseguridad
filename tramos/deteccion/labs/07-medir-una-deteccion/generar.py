"""Inventa las cuatro semanas de registros de la Biblioteca Rodante Amancay.

Sabe qué cambios no estaban autorizados: abrilo recién después de la parte 6.
"""
import json
import random
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

INICIO = datetime(2026, 11, 2)
NOCHES = 28
PERSONAS = ["irene", "tomas", "rocio"]
AGENTE = "asistente-catalogo"
EQUIPOS = ["catalogo", "puesto-1", "puesto-2"]
DIRECCION = {"catalogo": "10.4.1.10", "puesto-1": "10.4.1.21", "puesto-2": "10.4.1.22"}
QUE = ["cerrar préstamos vencidos", "cargar una donación", "pasar socios a la planilla nueva", "ordenar el depósito"]
H = timedelta(hours=1)
M = timedelta(minutes=1)
S = timedelta(seconds=1)
COLUMNAS = "id hora hora_llegada fuente equipo actor en_nombre_de accion objeto resultado origen original repite".split()


def texto(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def cerrada(t):
    return t.hour < 11 or t.hour >= 23


def cubre(tarea, e):
    return (tarea["cuenta"] == e["actor"] and tarea["equipo"] == e["equipo"]
            and tarea["desde"] <= e["hora"] < tarea["hasta"] and tarea["anotada"] < e["hora"])


def motivo(e, tareas):
    """Devuelve (es útil, por qué) para un cambio hecho con la biblioteca cerrada."""
    for t in tareas:
        if cubre(t, e):
            return False, f"la cubre {t['id']}"
    a_la_hora = [t for t in tareas if t["desde"] <= e["hora"] < t["hasta"]]
    for t in a_la_hora:
        if t["cuenta"] == e["actor"] and t["equipo"] == e["equipo"]:
            return True, f"{t['id']} se anotó después del cambio"
    for t in a_la_hora:
        if t["cuenta"] == e["actor"]:
            return True, f"{t['id']} es para otro equipo"
    for t in a_la_hora:
        if e["en_nombre_de"] == t["cuenta"] and t["equipo"] == e["equipo"]:
            return True, f"{t['id']} es de {t['cuenta']}, no del agente"
    for t in tareas:
        if t["cuenta"] == e["actor"] and t["equipo"] == e["equipo"] and abs(t["desde"] - e["hora"]) < 6 * H:
            return True, f"está fuera del horario de {t['id']}"
    return True, "ninguna tarea la cubre"


def armar_tareas(r):
    tareas = []

    def sumar(cuenta, equipo, desde, horas, anotada, que):
        tareas.append(dict(cuenta=cuenta, equipo=equipo, desde=desde, hasta=desde + horas * H, anotada=anotada, que=que))

    for n in range(NOCHES):
        tarde = INICIO + n * 24 * H  # el día en que empieza la noche
        aviso = tarde + r.randrange(13 * 60, 21 * 60) * M
        sumar("copias", "catalogo", tarde + 29 * H, 1, INICIO - 60 * H, "copia de la noche")
        if r.random() < 0.7:
            sumar(AGENTE, "catalogo", tarde + r.choice([24, 24.5, 25]) * H, 2, aviso, "corregir fichas de libros")
        for cuenta in r.sample(PERSONAS + ["mostrador"], r.choice([1, 1, 2])):
            desde = tarde + r.choice([23, 23.5, 24, 32, 33]) * H
            tardia = r.random() < 0.3
            sumar(cuenta, r.choice(EQUIPOS), desde, r.choice([1, 2]),
                  tarde + 36 * H + r.randrange(300) * M if tardia else aviso - r.randrange(60) * M, r.choice(QUE))
    tareas.sort(key=lambda t: (t["desde"], t["cuenta"]))
    for n, t in enumerate(tareas, 1):
        t["id"] = f"T{n:02d}"
    return tareas


def un_objeto(r, actor):
    if actor == AGENTE:
        return f"libros/{r.randrange(1, 4000):04d}"
    if actor == "copias":
        return f"copias/{r.randrange(1, 60):04d}"
    return f"{r.choice(['prestamos', 'socios', 'libros'])}/{r.randrange(1, 4000):04d}"


def evento(r, actor, equipo, hora, objeto=None, por=None, tarde=False):
    if actor == AGENTE and por is None:
        por = r.choice(PERSONAS)
    demora = r.randrange(3700, 20000) if tarde else r.choice([r.randrange(2, 40), r.randrange(2, 40), r.randrange(40, 3000)])
    return dict(hora=hora, llegada=hora + demora * S, actor=actor, equipo=equipo, en_nombre_de=por,
                objeto=objeto or un_objeto(r, actor), accion="cambiar", repite=None)


def en_tarea(r, t):
    return t["desde"] + r.randrange(int((t["hasta"] - t["desde"]) / S)) * S


def permitido(r, tareas):
    t = r.choice([t for t in tareas if t["anotada"] < t["desde"]])
    hora = t["desde"] if r.random() < 0.06 else en_tarea(r, t)
    return evento(r, t["cuenta"], t["equipo"], hora)


def sin_permiso(r, tareas, tarde=False):
    """Un cambio de noche que ninguna tarea cubre, de alguna de cinco formas."""
    while True:
        forma = r.choice(["nada", "nada", "equipo", "hora", "hora", "despues", "agente"])
        t = r.choice(tareas)
        cuenta, equipo, hora, por = t["cuenta"], t["equipo"], en_tarea(r, t), None
        if forma == "nada":
            cuenta, equipo = r.choice(PERSONAS + [AGENTE, "mostrador", "copias"]), r.choice(EQUIPOS)
            hora = INICIO + r.randrange(NOCHES) * 24 * H + r.randrange(23 * 3600, 35 * 3600) * S
        elif forma == "equipo":
            equipo = r.choice([q for q in EQUIPOS if q != equipo])
        elif forma == "hora":
            hora = t["hasta"] + r.choice([0, r.randrange(20, 5000), r.randrange(20, 5000), -r.randrange(20, 3000)]) * S
            if hora < t["hasta"]:
                hora = t["desde"] - (t["hasta"] - hora)
        elif forma == "agente":
            cuenta, por = AGENTE, cuenta
            if por not in PERSONAS:
                continue
        e = evento(r, cuenta, equipo, hora, por=por, tarde=tarde)
        if cerrada(hora) and motivo(e, tareas)[0] and hora < INICIO + (NOCHES * 24 + 11) * H:
            return e


def de_dia(r):
    actor = r.choice(PERSONAS * 3 + ["mostrador"] * 3 + [AGENTE] * 2)
    hora = INICIO + r.randrange(NOCHES) * 24 * H + r.randrange(11 * 3600, 23 * 3600) * S
    return evento(r, actor, "catalogo" if actor == AGENTE else r.choice(EQUIPOS), hora, tarde=r.random() < 0.02)


def problema_de_dia(r):
    """De día no hacen falta tareas, pero el agente solo puede tocar los libros y «copias» no trabaja."""
    e = de_dia(r)
    if r.random() < 0.7:
        e["actor"], e["equipo"], e["en_nombre_de"] = AGENTE, "catalogo", r.choice(PERSONAS)
        e["objeto"] = f"socios/{r.randrange(1, 4000):04d}"
    else:
        e["actor"], e["en_nombre_de"], e["objeto"] = "copias", None, f"prestamos/{r.randrange(1, 4000):04d}"
    return e


def fila(e, n, archivo="base"):
    senal = e["accion"] == "señal"
    original = dict(t=texto(e["hora"]), u=e["actor"], op=e["accion"], obj=e["objeto"])
    if e["en_nombre_de"]:
        original["por"] = e["en_nombre_de"]
    return (f"{archivo}.log:{n}", texto(e["hora"]), texto(e["llegada"]), "base", e["equipo"], e["actor"], e["en_nombre_de"],
            e["accion"], e["objeto"], None if senal else "éxito", None if senal else DIRECCION[e["equipo"]], json.dumps(original, ensure_ascii=False), e["repite"])


def generar(numero):
    r = random.Random(numero)
    tareas = armar_tareas(r)
    utiles = r.randrange(48, 109)
    escapan = r.randrange(1, utiles // 20 + 1)
    eventos = [dict(sin_permiso(r, tareas), problema="noche") for _ in range(utiles)]
    eventos += [dict(sin_permiso(r, tareas, tarde=True), problema="noche") for _ in range(escapan)]
    eventos += [dict(permitido(r, tareas), problema=None) for _ in range(400 - utiles)]
    eventos += [dict(problema_de_dia(r), problema="dia") for _ in range(r.randrange(14, 31))]
    eventos += [dict(de_dia(r), problema=None) for _ in range(r.randrange(4900, 5300))]
    for n in range(NOCHES * 24 + 11):
        for equipo in EQUIPOS:
            hora = INICIO + n * H
            eventos.append(dict(hora=hora, llegada=hora + 5 * S, actor=None, equipo=equipo, en_nombre_de=None,
                                objeto=None, accion="señal", repite=None, problema=None))
    eventos.sort(key=lambda e: (e["hora"], e["equipo"], e["accion"], str(e["actor"]), str(e["objeto"])))
    for n, e in enumerate(eventos, 1):
        e["id"] = f"base.log:{n}"
    # Un lote que llegó dos veces: las copias apuntan a la primera y no cuentan.
    cambios = [e for e in eventos if e["accion"] == "cambiar"]
    desde = r.randrange(len(cambios) - 60)
    for n, e in enumerate(cambios[desde:desde + 40], len(eventos) + 1):
        eventos.append(dict(e, id=f"base.log:{n}", repite=e["id"], llegada=e["llegada"] + 90 * S, problema=None))
    # Treinta casos puestos a propósito: de noche, sin tarea, y ninguno llegó tarde.
    puestos = sorted((sin_permiso(r, tareas) for _ in range(30)), key=lambda e: e["hora"])
    return tareas, eventos, puestos


def guardar(ruta, tareas, filas):
    con = sqlite3.connect(ruta)
    con.execute(f"CREATE TABLE eventos ({', '.join(c + ' TEXT' for c in COLUMNAS)}, PRIMARY KEY (id))")
    con.execute("CREATE TABLE tareas (id TEXT PRIMARY KEY, cuenta TEXT, equipo TEXT, desde TEXT, hasta TEXT, anotada TEXT, que TEXT)")
    con.executemany(f"INSERT INTO eventos VALUES ({', '.join('?' * len(COLUMNAS))})", filas)
    con.executemany("INSERT INTO tareas VALUES (?, ?, ?, ?, ?, ?, ?)",
                    [(t["id"], t["cuenta"], t["equipo"], texto(t["desde"]), texto(t["hasta"]), texto(t["anotada"]), t["que"]) for t in tareas])
    regla = (Path(__file__).parent / "regla.sql").read_text(encoding="utf-8")
    ids = [f[0] for f in con.execute(regla)]
    con.execute("CREATE TABLE alertas (id TEXT PRIMARY KEY, evento TEXT)")
    con.executemany("INSERT INTO alertas VALUES (?, ?)", [(f"A{n:03d}", i) for n, i in enumerate(ids, 1)])
    con.commit()
    con.close()
    return {f"A{n:03d}": i for n, i in enumerate(ids, 1)}


def armar(numero, carpeta):
    tareas, eventos, puestos = generar(numero)
    guardar(carpeta / "registros.db", tareas, [fila(e, n) for n, e in enumerate(eventos, 1)])
    guardar(carpeta / "ensayo.db", tareas, [fila(e, n, "puestos") for n, e in enumerate(puestos, 1)])


def verdad(numero):
    """Lo que se abre al final: alertas con su decisión y problemas del mes."""
    tareas, eventos, _ = generar(numero)
    alertas = [e for e in eventos if e["accion"] == "cambiar" and not e["repite"] and cerrada(e["hora"])
               and e["llegada"] - e["hora"] <= H]
    alertas.sort(key=lambda e: (e["hora"], e["id"]))  # como ORDER BY hora, id
    lista = {f"A{n:03d}": (e, *motivo(e, tareas)) for n, e in enumerate(alertas, 1)}
    con_aviso = {e["id"] for e in alertas}
    problemas = [(e, e["id"] in con_aviso) for e in eventos if e["problema"]]
    return lista, problemas
