"""Muestra los turnos de la Biblioteca Rodante Amancay y vuelve a pasar sus alertas. Datos inventados.

  python3 guardia.py mostrar ARCHIVO.csv [DESDE HASTA]   un archivo en columnas, entero o entre dos horas
  python3 guardia.py ver                                 lo que da trabajo/por_turno.sql
  python3 guardia.py consultar "SELECT ..."              otra consulta; por_turno es el resultado de la tuya
  python3 guardia.py pasar                               las cuatro semanas otra vez, con tus decisiones
"""
import csv
import os
import re
import sqlite3
import sys
import unicodedata
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

LAB = Path(__file__).resolve().parent
TRABAJO = Path(os.environ.get("TRABAJO") or LAB / "trabajo")
TABLAS = {
    "alertas": ("id", "hora", "regla", "equipo", "valor", "caso", "cierre", "minutos"),
    "turnos": ("dia", "turno", "persona", "desde", "hasta"),
    "casos": ("caso", "que_paso", "real", "espera_horas"),
    "reglas": ("regla", "avisa_cuando", "valor", "umbral"),
}
NUMEROS = {("alertas", "valor"), ("alertas", "minutos"), ("casos", "espera_horas"), ("reglas", "umbral")}
COLUMNAS = ("dia", "turno", "persona", "interrupciones", "repetidas", "sin_accion")
# La cola se mira de lunes a viernes a esta hora UTC: las 9 en la sede.
HORA_COLA = 12
DECISIONES = {
    "interrumpir": "interrumpir", "interrupt": "interrumpir",
    "horario": "horario", "en horario": "horario", "mirar en horario": "horario", "working hours": "horario",
    "in working hours": "horario", "look at it in working hours": "horario",
    "agrupar": "agrupar", "group": "agrupar",
    "corregir": "corregir", "fix": "corregir",
    "retirar": "retirar", "retire": "retirar",
}


class Aviso(Exception):
    """Algo para corregir, dicho sin el detalle interno de Python."""


def leer(tabla):
    """Las filas de datos/TABLA.csv. Un campo vacío es NULL."""
    with open(LAB / "datos" / f"{tabla}.csv", encoding="utf-8", newline="") as f:
        return [tuple(int(e[c]) if e[c] and (tabla, c) in NUMEROS else e[c] or None for c in TABLAS[tabla])
                for e in csv.DictReader(f)]


def datos():
    return {t: leer(t) for t in TABLAS}


def como_dicts(filas):
    return {t: [dict(zip(TABLAS[t], f)) for f in filas[t]] for t in filas}


def hora(texto):
    return datetime.strptime(texto, "%Y-%m-%dT%H:%M:%SZ")


def simple(texto):
    """Minúsculas, sin tildes y con un solo espacio: para comparar lo que alguien escribe."""
    texto = unicodedata.normalize("NFD", texto.strip().lower())
    return " ".join("".join(c for c in texto if not unicodedata.combining(c)).split())


# --- La consulta


def base(filas):
    """Una base en memoria con esas filas: lo que escribas no puede cambiar los archivos."""
    con = sqlite3.connect(":memory:")
    for tabla in filas:
        columnas = TABLAS[tabla]
        con.execute(f"CREATE TABLE {tabla} ({', '.join(columnas)})")
        con.executemany(f"INSERT INTO {tabla} VALUES ({','.join('?' * len(columnas))})", filas[tabla])
    con.commit()
    return con


def correr(con, sql):
    """(columnas, filas) de una sola consulta que lee."""
    con.execute("PRAGMA query_only = ON")
    try:
        cur = con.execute(sql)
        filas = cur.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as e:
        raise Aviso(f"SQLite no pudo correr la consulta: {e}") from None
    finally:
        con.execute("PRAGMA query_only = OFF")
    if cur.description is None:
        raise Aviso("Eso no es una consulta que devuelva filas. Tiene que empezar con SELECT o WITH.")
    return [c[0] for c in cur.description], filas


def leer_consulta():
    try:
        return (TRABAJO / "por_turno.sql").read_text(encoding="utf-8-sig")
    except OSError:
        raise Aviso("No encuentro por_turno.sql en trabajo/. Empezá con: bash preparar.sh") from None


def por_turno(con, sql):
    """Lo que da tu consulta: una lista de {columna: valor}."""
    columnas, filas = correr(con, sql)
    for c in COLUMNAS:
        if columnas.count(c) != 1:
            raise Aviso(f"La consulta tiene que dar una columna que se llame {c}, y una sola.")
    return [dict(zip(columnas, f)) for f in filas]


# --- Las decisiones


def renglones(nombre):
    """Las celdas de un CSV de trabajo/, sin comentarios. Acepta «;» y fin de línea de Windows."""
    try:
        texto = (TRABAJO / nombre).read_text(encoding="utf-8-sig")
    except OSError:
        raise Aviso(f"No encuentro {nombre} en trabajo/. Empezá con: bash preparar.sh") from None
    lineas = [r for r in texto.splitlines() if r.strip() and not r.startswith("#")]
    separador = ";" if lineas and lineas[0].count(";") > lineas[0].count(",") else ","
    return [[c.strip() for c in f] for f in csv.reader(lineas, delimiter=separador)]


def leer_limite():
    """El límite escrito en trabajo/limite.txt, o un aviso."""
    try:
        texto = (TRABAJO / "limite.txt").read_text(encoding="utf-8-sig")
    except OSError:
        raise Aviso("No encuentro limite.txt en trabajo/. Empezá con: bash preparar.sh") from None
    utiles = [r.strip() for r in texto.splitlines() if r.strip() and not r.startswith("#")]
    if not utiles:
        raise Aviso("limite.txt: falta el número.")
    if len(utiles) > 1 or not re.fullmatch(r"\d+", utiles[0]):
        raise Aviso("limite.txt: dejá un solo renglón, con un número entero y nada más.")
    return int(utiles[0])


def leer_decisiones(reglas):
    """regla -> (decisión, umbral o None, motivo, responsable, revisión), o un aviso con todo lo que falta."""
    nombres = {simple(r["regla"]): r for r in reglas}
    salida, avisos = {}, []
    for celdas in renglones("decisiones.csv")[1:]:
        celdas += [""] * (6 - len(celdas))
        regla = nombres.get(simple(celdas[0]))
        if regla is None:
            avisos.append(f"«{celdas[0]}» no es una de las ocho reglas.")
            continue
        n = regla["regla"]
        if n in salida:
            avisos.append(f"{n}: está dos veces.")
        decision, umbral = DECISIONES.get(simple(celdas[1])), None
        if not celdas[1]:
            avisos.append(f"{n}: falta la decisión.")
        elif decision is None:
            avisos.append(f"{n}: «{celdas[1]}» no es una decisión. Usá interrumpir, horario, agrupar, corregir o retirar.")
        elif decision == "corregir":
            if not re.fullmatch(r"\d+", celdas[2]):
                avisos.append(f"{n}: para corregir, escribí en umbral un número entero, sin la unidad.")
            elif int(celdas[2]) <= regla["umbral"]:
                avisos.append(f"{n}: el umbral ya es {regla['umbral']}. Con estos datos solo se puede probar uno más alto.")
            else:
                umbral = int(celdas[2])
        elif celdas[2] not in ("", "-", "—"):
            avisos.append(f"{n}: el umbral se completa solo si la decisión es corregir.")
        salida[n] = (decision, umbral, *celdas[3:6])
    avisos += [f"{r['regla']}: falta en decisiones.csv." for r in reglas if r["regla"] not in salida]
    if avisos:
        raise Aviso("\n".join(avisos))
    return salida


# --- Volver a pasar las cuatro semanas


def proxima_cola(cuando):
    """La primera vez que se mira la cola, desde esa hora."""
    cola = cuando.replace(hour=HORA_COLA, minute=0, second=0)
    while cola < cuando or cola.weekday() > 4:
        cola += timedelta(days=1)
    return cola


def turno_de(turnos, texto):
    return next((t["dia"], t["turno"]) for t in turnos if t["desde"] <= texto < t["hasta"])


def pasar(d, decisiones):
    """Qué habría pasado: interrupciones por turno, cola por día y a qué hora se vio cada caso."""
    turnos = {(t["dia"], t["turno"]): 0 for t in d["turnos"]}
    cola, visto, ya = {}, {}, set()
    for a in sorted(d["alertas"], key=lambda a: a["hora"]):
        decision, umbral = decisiones[a["regla"]][:2]
        if decision == "retirar" or (decision == "corregir" and a["valor"] < umbral):
            continue
        cuando, turno = hora(a["hora"]), turno_de(d["turnos"], a["hora"])
        if decision == "horario":
            cuando = proxima_cola(cuando)
            cola.setdefault(cuando, set()).add(a["caso"])
        elif decision == "agrupar" and (a["regla"], a["caso"], turno) in ya:
            continue
        else:
            turnos[turno] += 1
            ya.add((a["regla"], a["caso"], turno))
        visto[a["caso"]] = min(cuando, visto.get(a["caso"], cuando))
    return turnos, cola, visto


def primera(d):
    """caso -> la hora de su primera alerta, tal como sonó."""
    salida = {}
    for a in d["alertas"]:
        salida[a["caso"]] = min(hora(a["hora"]), salida.get(a["caso"], datetime.max))
    return salida


def en_horas(delta):
    minutos = int(delta.total_seconds() // 60)
    return f"{minutos // 60} h {minutos % 60:02d} min"


def tabla(columnas, filas):
    filas = [["-" if c is None else str(c) for c in f] for f in filas]
    anchos = [max(len(c), *(len(f[i]) for f in filas)) if filas else len(c) for i, c in enumerate(columnas)]
    for f in [columnas, *filas]:
        print("  ".join(c.ljust(a) for c, a in zip(f, anchos)).rstrip())


def coma(n):
    return f"{n:.2f}".replace(".", ",")


def mostrar_pasada(d, limite, decisiones):
    antes = pasar(d, {r["regla"]: ("interrumpir", None) for r in d["reglas"]})[0]
    despues, cola, visto = pasar(d, decisiones)
    noche = lambda t: sum(n for (_, turno), n in t.items() if turno == "noche")
    print(f"{len(antes)} turnos, con un límite de {limite} interrupciones por turno\n")
    tabla(["", "antes", "después"], [
        ["interrupciones", *(sum(t.values()) for t in (antes, despues))],
        ["de noche", *(noche(t) for t in (antes, despues))],
        ["promedio por turno", *(coma(sum(t.values()) / len(t)) for t in (antes, despues))],
        ["el turno más cargado", *(max(t.values()) for t in (antes, despues))],
        ["turnos sobre el límite", *(sum(n > limite for n in t.values()) for t in (antes, despues))]])
    for (dia, turno), n in despues.items():
        if n > limite:
            print(f"  se pasa: {dia} {turno}, con {n}")
    if cola:
        dia, casos = max(cola.items(), key=lambda x: (len(x[1]), -x[0].timestamp()))
        print(f"\nCola de horario: se miró {len(cola)} días. El más cargado, {dia:%Y-%m-%d}, tuvo {len(casos)} casos.")
    print("\nLos casos reales:")
    desde, filas = primera(d), []
    for c in d["casos"]:
        if c["real"] == "sí":
            tarde = "sin aviso" if c["caso"] not in visto else en_horas(visto[c["caso"]] - desde[c["caso"]])
            filas.append([c["caso"], tarde, f"{c['espera_horas']} h", c["que_paso"]])
    tabla(["caso", "se ve más tarde", "puede esperar", "qué pasó"], filas)


def main(args):
    if args[:1] == ["mostrar"] and len(args) in (2, 4):
        ruta = LAB / args[1]
        try:
            with open(ruta, encoding="utf-8", newline="") as f:
                cabeza, *filas = csv.reader(f)
        except (OSError, ValueError):
            raise Aviso(f"No puedo abrir {args[1]}. ¿Estás en la carpeta del laboratorio?") from None
        if len(args) == 4:
            if "hora" not in cabeza:
                raise Aviso("Ese archivo no tiene la columna hora: mostralo entero.")
            i = cabeza.index("hora")
            filas = [f for f in filas if args[2] <= f[i] < args[3]]
        tabla(cabeza, [[c or None for c in f] for f in filas])
    elif args == ["ver"]:
        filas = por_turno(base(datos()), leer_consulta())
        tabla(list(COLUMNAS), [[f[c] for c in COLUMNAS] for f in filas])
        suma = sum(f["interrupciones"] or 0 for f in filas)
        print(f"({len(filas)} turnos, {suma} interrupciones)")
    elif args[:1] == ["consultar"] and len(args) == 2:
        con = base(datos())
        if "por_turno" in args[1]:
            filas = por_turno(con, leer_consulta())
            con.execute(f"CREATE TABLE por_turno ({', '.join(COLUMNAS)})")
            con.executemany("INSERT INTO por_turno VALUES (?,?,?,?,?,?)", [[f[c] for c in COLUMNAS] for f in filas])
            con.commit()
        tabla(*correr(con, args[1]))
    elif args == ["pasar"]:
        d = como_dicts(datos())
        mostrar_pasada(d, leer_limite(), leer_decisiones(d["reglas"]))
    else:
        raise Aviso(__doc__.strip())


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except Aviso as aviso:
        print(aviso, file=sys.stderr)
        sys.exit(1)
    except BrokenPipeError:
        sys.stderr.close()
