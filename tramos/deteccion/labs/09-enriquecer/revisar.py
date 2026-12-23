"""Prepara trabajo/ y revisa lo que escribas ahí. Dice qué mirar, no la respuesta.

  python3 revisar.py preparar
  python3 revisar.py filas|contexto|afuera|todo
"""
import csv
import random
import sqlite3
import sys
import unicodedata
from datetime import datetime, timedelta

from amancay import DATOS, LAB, TABLAS, TRABAJO, Aviso, correr, leer, leer_contexto, llenar, pedir

PAPELES = ("inventario", "cuentas", "cambios", "sospechosas")
HECHA = "AL-02"
A_MANO = ("AL-01", "AL-05", "AL-06", "AL-07", "AL-09", "AL-10")
FILAS = """\
# Para cada alerta, el id de la fila que valía a la hora de la alerta: I…, K…, C… o S…
# Si no valía ninguna, escribí: ninguna
alerta,inventario,cuentas,cambios,sospechosas
"""
NINGUNA = {"ninguna", "ninguno", "nada", "none", "no", "-", "sin dato", "no data"}
# De cada pedido: si se puede hacer así.
AFUERA = {"Q1": "no", "Q2": "no", "Q3": "si", "Q4": "no", "Q5": "si", "Q6": "no", "Q7": "si", "Q8": "no"}


def base_amancay():
    return {t: leer(t) for t in TABLAS}


def como_dicts(filas):
    return {t: [dict(zip(TABLAS[t], f)) for f in filas[t]] for t in TABLAS}


def vale(papel, filas, clave, hora):
    """La fila de ese papel que valía a esa hora, o None. Es la referencia: no usa SQL."""
    campo = {"inventario": "equipo", "cuentas": "cuenta", "cambios": "equipo", "sospechosas": "direccion"}[papel]
    fin = "vence" if papel == "sospechosas" else "hasta"
    buenas = [f for f in filas if clave is not None and f[campo] == clave
              and f["desde"] <= hora and (f[fin] is None or hora < f[fin])]
    assert len(buenas) < 2, (papel, clave, hora)
    return buenas[0] if buenas else None


def las_filas(alerta, d):
    """papel -> la fila que valía para esa alerta."""
    clave = {"inventario": alerta["equipo"], "cuentas": alerta["actor"],
             "cambios": alerta["equipo"], "sospechosas": alerta["direccion"]}
    return {p: vale(p, d[p], clave[p], alerta["hora"]) for p in PAPELES}


def esperado(d):
    """alerta -> {dato: (valor, fuente, fecha)}. Si no hubo nada que buscar, fuente y fecha son None."""
    al_dia = {f["fuente"]: f["al_dia"] for f in d["fuentes"]}
    salida = {}
    for a in d["alertas"]:
        f = las_filas(a, d)
        de = {p: (f[p]["id"], f[p]["anotado"]) if f[p] else (p, al_dia[p]) for p in PAPELES}
        i, k, c, s = (f[p] for p in PAPELES)
        cuenta = f"{k['identidad']}: {k['rol']}" if k else "sin dato"
        direccion = "nada vigente" if s is None else "señalada" if s["uso"] == "propia" else "señalada, pero compartida"
        salida[a["id"]] = {
            "dueno": (i and i["dueno"] or "sin dato", *de["inventario"]),
            "importancia": (i and i["importancia"] or "sin dato", *de["inventario"]),
            "cuenta": (cuenta, *de["cuentas"]) if a["actor"] else ("no trae cuenta", None, None),
            "cambio": (f"{c['que']} ({c['cuenta']})" if c else "ninguno anotado", *de["cambios"]),
            "direccion": (direccion, *de["sospechosas"]) if a["direccion"] else ("no trae dirección", None, None),
        }
    return salida


def preparar():
    TRABAJO.mkdir(parents=True)
    con = sqlite3.connect(TRABAJO / "amancay.db")
    filas = base_amancay()
    llenar(con, filas)
    con.close()
    d = como_dicts(filas)
    hecha = las_filas(next(a for a in d["alertas"] if a["id"] == HECHA), d)
    with open(TRABAJO / "filas.csv", "w", encoding="utf-8") as f:
        f.write(FILAS)
        f.write(",".join([HECHA] + [hecha[p]["id"] if hecha[p] else "ninguna" for p in PAPELES]) + "\n")
        f.writelines(f"{a},,,,\n" for a in A_MANO)
    with open(TRABAJO / "afuera.csv", "w", encoding="utf-8") as f:
        f.write("# si: se puede hacer así. no: así no. Después de la segunda coma, el motivo.\npedido,se_puede,motivo\n")
        f.writelines(f"{q},,\n" for q in AFUERA)
    (TRABAJO / "contexto.sql").write_text((LAB / "contexto.sql").read_text(encoding="utf-8"), encoding="utf-8")
    print(f"Listo {TRABAJO.name}/: la base, con {len(filas['alertas'])} alertas, y tres archivos para completar.")


def renglones(nombre):
    """Las celdas de un CSV de trabajo/, sin comentarios. Acepta «;» y fin de línea de Windows."""
    try:
        texto = (TRABAJO / nombre).read_text(encoding="utf-8-sig")
    except OSError:
        raise Aviso(f"No encuentro {nombre}.") from None
    lineas = [r for r in texto.splitlines() if r.strip() and not r.startswith("#")]
    separador = ";" if lineas and lineas[0].count(";") > lineas[0].count(",") else ","
    return [[c.strip() for c in f] for f in csv.reader(lineas, delimiter=separador)]


# --- Las filas a mano


def revisar_filas():
    d = como_dicts(base_amancay())
    alertas = {a["id"]: a for a in d["alertas"]}
    ids = {p: {f["id"] for f in d[p]} for p in PAPELES}
    tuyas = {f[0].upper(): f[1:5] + [""] * (5 - len(f)) for f in renglones("filas.csv")}
    avisos = []
    for i in (HECHA, *A_MANO):
        bien = las_filas(alertas[i], d)
        if not any(tuyas.get(i, "")):
            avisos.append(f"{i}: falta completarla.")
            continue
        for papel, tuyo in zip(PAPELES, tuyas[i]):
            va = bien[papel]["id"] if bien[papel] else None
            if not tuyo:
                avisos.append(f"{i}, {papel}: falta. Si no valía ninguna fila, escribí «ninguna».")
            elif (tuyo.lower() in NINGUNA and va is None) or tuyo.upper() == va:
                continue
            elif tuyo.lower() not in NINGUNA and tuyo.upper() not in ids[papel]:
                avisos.append(f"{i}, {papel}: «{tuyo}» no es una fila de ese papel.")
            else:
                que = {"inventario": "el equipo", "cuentas": "la cuenta", "cambios": "el equipo", "sospechosas": "la dirección"}
                avisos.append(f"{i}, {papel}: revisá {que[papel]}, desde cuándo y hasta cuándo.")
    if avisos:
        raise Aviso("\n".join(avisos))
    print("Filas: coinciden las de las seis alertas que completaste.")


# --- La consulta


def ronda(numero):
    """Otra base inventada, sin períodos pisados, y qué prueba cada alerta."""
    azar = random.Random(numero)
    base = datetime(2027, 3, 1) + timedelta(days=azar.randrange(200))
    hora = lambda minutos: (base + timedelta(minutes=minutos)).strftime("%Y-%m-%dT%H:%M:%SZ")
    dia = lambda n: (base - timedelta(days=n)).strftime("%Y-%m-%d")
    a, b, c = sorted(azar.sample(range(100, 900), 3))
    d1, d2, d3 = (f"192.0.2.{n}" for n in azar.sample(range(1, 250), 3))
    gente = azar.sample(["Ana", "Beto", "Caro", "Dina", "Eva"], 3)
    filas = {
        "inventario": [
            ("I1", "caja", gente[0], "baja", hora(0), hora(a), dia(9)), ("I2", "caja", gente[1], "alta", hora(a), None, dia(8)),
            ("I3", "horno", gente[2], None, hora(0), None, dia(7)), ("I4", "torno", gente[0], "media", hora(0), hora(b), dia(6)),
            ("I5", "prensa", None, "alta", hora(0), None, dia(5))],
        "cuentas": [
            ("K1", "ana", "ana", "ventas", hora(0), hora(b), dia(9)), ("K2", "ana", "ana", "compras", hora(b), None, dia(8)),
            ("K3", "taller", "taller (compartida)", "horno", hora(0), None, dia(7))],
        "cambios": [
            ("C1", "horno", "limpieza", "taller", hora(a), hora(b), dia(6)),
            ("C2", "caja", "versión nueva", "ana", hora(b), hora(c), dia(5))],
        "sospechosas": [
            ("S1", d1, "propia", "x", hora(0), hora(a), dia(4)), ("S2", d1, "compartida", "x", hora(b), hora(c), dia(3)),
            ("S3", d2, "propia", "x", hora(a), hora(950), dia(2))],
        "fuentes": [("inventario", "x", dia(1)), ("cuentas", "x", dia(2)), ("cambios", "x", dia(3)), ("sospechosas", "x", dia(4))],
    }
    casos = [
        ("caja", "ana", None, a, "la hora es justo el «desde» de una fila y el «hasta» de otra"),
        ("caja", "ana", d1, a - 1, "un equipo que después cambió de dueño"),
        ("caja", "ana", d1, a, "un indicador que vence justo a esa hora"),
        ("caja", "taller", d1, b, "un cambio y un indicador que empiezan justo a esa hora"),
        ("horno", "ana", d2, b, "un cambio que termina justo a esa hora"),
        ("horno", None, None, a, "una importancia que nadie anotó, y ninguna cuenta"),
        ("torno", "taller", d2, a, "un cambio previsto para otro equipo"),
        ("torno", "ana", d3, b, "un equipo que ya salió del inventario"),
        ("prensa", "nadie", d1, c, "un dueño que nadie anotó, y una cuenta que no está en la lista"),
        ("fresa", "taller", d3, a + 1, "un equipo que no está en el inventario"),
        ("caja", None, d2, 960, "un indicador vencido"),
        ("caja", "ana", d1, 970, "una dirección con dos indicadores vencidos"),
        ("horno", "ana", None, 960, "una cuenta que cambió de rol"),
    ]
    azar.shuffle(casos)
    for t in PAPELES:
        azar.shuffle(filas[t])
    filas["alertas"] = [(f"AL-{n:02}", hora(m), "x", eq, ac, di, f"x:{n}") for n, (eq, ac, di, m, _) in enumerate(casos, 1)]
    return filas, {f"AL-{n:02}": caso[-1] for n, caso in enumerate(casos, 1)}


def comparar(sql, filas, que=None):
    con = sqlite3.connect(":memory:")
    llenar(con, filas)
    con.execute("PRAGMA query_only = ON")
    columnas, salieron = correr(con, sql)
    con.close()
    lugar = {n: pedir(columnas, [n])[0] for n in {"id"} | {c for d in DATOS for c in d}}
    bien, tuyas = esperado(como_dicts(filas)), {}
    for f in salieron:
        tuyas.setdefault(f[lugar["id"]], []).append(f)
    avisos = []
    for i in sorted(bien.keys() | tuyas.keys(), key=str):
        pista = f" Caso: {que[i]}." if que and i in que else ""
        if i not in bien:
            avisos.append(f"{i}: no es una alerta.{pista}")
        elif i not in tuyas:
            avisos.append(f"{i}: se perdió.{pista}")
        elif len(tuyas[i]) > 1:
            avisos.append(f"{i}: sale {len(tuyas[i])} veces.{pista}")
        else:
            for dato in DATOS:
                valor, fuente, fecha = (tuyas[i][0][lugar[c]] for c in dato)
                va = bien[i][dato[0]]
                if valor is None or str(valor).strip() == "":
                    avisos.append(f"{i}: {dato[0]} quedó vacío. Un vacío no dice si se buscó.{pista}")
                elif str(valor).strip().lower() != va[0].lower():
                    avisos.append(f"{i}: revisá {dato[0]}.{pista}")
                elif not fuente or not fecha:
                    avisos.append(f"{i}: a {dato[0]} le falta la fuente o la fecha.{pista}")
                elif va[1] and (fuente, fecha) != va[1:]:
                    avisos.append(f"{i}: revisá la fuente y la fecha de {dato[0]}.{pista}")
    return avisos


def revisar_contexto():
    sql = leer_contexto()
    filas = base_amancay()
    avisos = comparar(sql, filas)
    if avisos:
        raise Aviso("\n".join(["Con las alertas de Amancay:"] + avisos))
    for numero in range(1, 41):
        otra, que = ronda(numero)
        avisos = comparar(sql, otra, que)
        if avisos:
            raise Aviso("\n".join(["Con Amancay da bien, pero con otros datos inventados no:"] + avisos))
    n = len(filas["alertas"])
    print(f"Contexto: entraron {n} alertas y salen {n}. Los {n * len(DATOS)} datos agregados tienen fuente y fecha.")
    print("Ninguna trampa cambió una respuesta, ni en Amancay ni en 40 bases más.")


# --- Lo que no se pregunta afuera


def revisar_afuera():
    tuyas = {f[0].upper(): (f + ["", ""])[1:3] for f in renglones("afuera.csv")}
    avisos = []
    for q, va in AFUERA.items():
        puede, motivo = tuyas.get(q, ("", ""))
        puede = "".join(c for c in unicodedata.normalize("NFD", puede.lower()) if c.isalpha())
        puede = {"yes": "si", "s": "si", "y": "si", "n": "no"}.get(puede, puede)
        if puede not in ("si", "no"):
            avisos.append(f"{q}: escribí si o no.")
        elif puede != va:
            avisos.append(f"{q}: revisalo. ¿Qué se entera quien recibe el pedido, y quién es?")
        elif not motivo:
            avisos.append(f"{q}: falta el motivo.")
    if avisos:
        raise Aviso("\n".join(avisos))
    print("Afuera: los ocho pedidos coinciden. Los motivos los comparás vos con la solución.")


def main(args):
    partes = {"filas": revisar_filas, "contexto": revisar_contexto, "afuera": revisar_afuera}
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
