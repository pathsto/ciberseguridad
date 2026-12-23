"""Prepara trabajo/ y revisa lo que escribas ahí. Dice qué mirar, no la respuesta.

  python3 revisar.py preparar
  python3 revisar.py mano|turnos|limite|decisiones|todo
"""
import random
import re
import sys
from datetime import date, datetime, timedelta

from guardia import (COLUMNAS, LAB, TRABAJO, Aviso, base, como_dicts, datos, en_horas, leer_consulta, leer_decisiones,
                     leer_limite, pasar, por_turno, primera, renglones, simple)

HOY = date(2026, 12, 1)
MINUTOS_POR_CASO = 90
MINUTOS_POR_TURNO = 180
CUENTAS = ("interrupciones", "repetidas", "sin_accion")
HECHO = ("2026-11-12", "día")
A_MANO = (("2026-11-10", "noche"), ("2026-11-11", "día"), ("2026-11-11", "noche"))


def esperado(d):
    """(dia, turno) -> las tres cuentas. Es la referencia: no usa SQL."""
    salida = {}
    for t in d["turnos"]:
        suyas = [a for a in d["alertas"] if t["desde"] <= a["hora"] < t["hasta"]]
        salida[t["dia"], t["turno"]] = {
            "interrupciones": len(suyas),
            "repetidas": len(suyas) - len({a["caso"] for a in suyas}),
            "sin_accion": sum(a["cierre"] == "sin acción" for a in suyas)}
    return salida


def preparar():
    TRABAJO.mkdir(parents=True)
    d = como_dicts(datos())
    hecho = esperado(d)[HECHO]
    (TRABAJO / "mano.csv").write_text(
        "# Las cuentas de cuatro turnos. El primero está hecho.\n"
        f"dia,turno,{','.join(CUENTAS)}\n"
        + ",".join([*HECHO, *(str(hecho[c]) for c in CUENTAS)]) + "\n"
        + "".join(f"{dia},{turno},,,\n" for dia, turno in A_MANO), encoding="utf-8")
    (TRABAJO / "limite.txt").write_text(
        "# Cuántas interrupciones entran, como mucho, en un turno. Abajo, un solo número.\n", encoding="utf-8")
    (TRABAJO / "decisiones.csv").write_text(
        "# decision: interrumpir, horario, agrupar, corregir o retirar\n"
        "# umbral: solo si la decisión es corregir. revision: una fecha, como 2026-12-15\n"
        "# Si el motivo lleva una coma, escribilo entre comillas dobles.\n"
        "regla,decision,umbral,motivo,responsable,revision\n"
        + "".join(f"{r['regla']},,,,,\n" for r in d["reglas"]), encoding="utf-8")
    (TRABAJO / "por_turno.sql").write_text((LAB / "por_turno.sql").read_text(encoding="utf-8"), encoding="utf-8")
    print(f"Listo {TRABAJO.name}/: cuatro archivos para completar. Hay {len(d['alertas'])} alertas en {len(d['turnos'])} turnos.")


def revisar_mano():
    bien = esperado(como_dicts(datos()))
    tuyas = {(f[0], simple(f[1]).replace("dia", "día")): f[2:5] + [""] * (5 - len(f)) for f in renglones("mano.csv") if len(f) > 1}
    avisos = []
    for turno in (HECHO, *A_MANO):
        for columna, valor in zip(CUENTAS, tuyas.get(turno, [""] * 3)):
            donde = f"{' '.join(turno)}, {columna}"
            if not valor:
                avisos.append(f"{donde}: falta. Si no hubo ninguna, escribí 0.")
            elif not re.fullmatch(r"\d+", valor):
                avisos.append(f"{donde}: escribí un número entero.")
            elif int(valor) != bien[turno][columna]:
                que = {"interrupciones": "a qué hora empieza y a qué hora termina ese turno",
                       "repetidas": "la columna caso: ¿cuántos casos distintos hay en ese turno?",
                       "sin_accion": "la columna cierre"}[columna]
                avisos.append(f"{donde}: revisá {que}.")
    if avisos:
        raise Aviso("\n".join(avisos))
    print("A mano: coinciden las cuentas de los tres turnos que completaste.")


def ronda(numero):
    """Otros turnos y otras alertas inventadas, con turnos vacíos y alertas en los bordes."""
    azar = random.Random(numero)
    f = lambda h: h.strftime("%Y-%m-%dT%H:%M:%SZ")
    comienzo = datetime(2027, 1, 4, 11) + timedelta(days=azar.randrange(300))
    turnos, alertas = [], []
    for i in range(12):
        desde = comienzo + timedelta(hours=12 * i)
        turnos.append((f"{desde:%Y-%m-%d}", ("día", "noche")[i % 2], ("Irene Paz", "Tomás Luna", "Rocío Vera")[i % 3],
                       f(desde), f(desde + timedelta(hours=12))))
        cuantas = 0 if i in (3, 8) else azar.randrange(1, 7)
        segundos = [azar.randrange(43200) for _ in range(cuantas)]
        if i in (1, 4, 6):
            segundos += [0, 43199]
        for s in segundos:
            alertas.append([f(desde + timedelta(seconds=s)), azar.choice(("copia demorada", "poco espacio")), "archivos",
                            azar.randrange(100), f"C{azar.randrange(1, 6):02d}", azar.choice(("sin acción", "con acción")), 5])
    alertas.sort()
    return {"alertas": [(f"R{i:03d}", *a) for i, a in enumerate(alertas, 1)], "turnos": turnos,
            "casos": [(f"C{i:02d}", "inventado", "no", None) for i in range(1, 6)], "reglas": datos()["reglas"]}


def comparar(filas, sql):
    """Lo primero que no coincide, o None."""
    bien = esperado(como_dicts(filas))
    tuyas = por_turno(base(filas), sql)
    claves = [(f["dia"], f["turno"]) for f in tuyas]
    for t in bien:
        if claves.count(t) == 0:
            return f"{' '.join(t)}: falta ese turno. Un turno sin alertas también cuenta, con 0."
        if claves.count(t) > 1:
            return f"{' '.join(t)}: sale {claves.count(t)} veces."
    if len(claves) > len(bien):
        return "Hay renglones que no son de ningún turno."
    for f in tuyas:
        t = f["dia"], f["turno"]
        for c in CUENTAS:
            if f[c] is None:
                return f"{' '.join(t)}: {c} quedó vacío. Tiene que decir 0."
            if f[c] != bien[t][c]:
                return f"{' '.join(t)}: revisá {c}."
    for f, t in zip(tuyas, filas["turnos"]):
        persona = next(x[2] for x in filas["turnos"] if x[:2] == (f["dia"], f["turno"]))
        if f["persona"] != persona:
            return f"{f['dia']} {f['turno']}: revisá persona."
    return None


def revisar_turnos():
    sql = leer_consulta()
    if mal := comparar(datos(), sql):
        raise Aviso(mal)
    for n in range(1, 31):
        if mal := comparar(ronda(n), sql):
            raise Aviso("Con Amancay da bien, pero con otros turnos inventados no: mirá los bordes y los turnos vacíos.\n"
                        f"Prueba {n}. {mal}")
    print("Consulta: coincide en los 56 turnos de Amancay y en otras 30 pruebas inventadas.")


def revisar_limite():
    limite = leer_limite()
    if limite < 1:
        raise Aviso("limite.txt: con 0 no se puede interrumpir a nadie, tampoco por un problema real.")
    if limite * MINUTOS_POR_CASO > MINUTOS_POR_TURNO:
        raise Aviso(f"limite.txt: {limite} casos de {MINUTOS_POR_CASO} minutos no entran en las 3 horas acordadas.")
    if (limite + 1) * MINUTOS_POR_CASO <= MINUTOS_POR_TURNO:
        raise Aviso(f"limite.txt: con {limite} todavía sobra tiempo para otro caso. Se pide cuántas entran como mucho.")
    print(f"Límite: {limite} por turno entra en las 3 horas acordadas.")


def fecha(texto):
    for forma in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(texto, forma).date()
        except ValueError:
            pass
    return None


def revisar_decisiones():
    revisar_limite()
    limite, d = leer_limite(), como_dicts(datos())
    decisiones = leer_decisiones(d["reglas"])
    personas = {simple(t["persona"]) for t in d["turnos"]}
    avisos = []
    for regla, (_, _, motivo, responsable, revision) in decisiones.items():
        if not motivo:
            avisos.append(f"{regla}: falta el motivo.")
        if not responsable:
            avisos.append(f"{regla}: falta el responsable.")
        elif not any(simple(responsable) in (p, p.split()[0]) for p in personas):
            avisos.append(f"{regla}: el responsable tiene que ser Irene Paz, Tomás Luna o Rocío Vera.")
        cuando = fecha(revision)
        if cuando is None:
            avisos.append(f"{regla}: escribí la fecha de revisión así: 2026-12-15.")
        elif cuando <= HOY:
            avisos.append(f"{regla}: la revisión tiene que ser después de hoy, 1 de diciembre de 2026.")
    turnos, _, visto = pasar(d, decisiones)
    avisos += [f"{dia} {turno}: quedan {n} interrupciones y el límite es {limite}."
               for (dia, turno), n in turnos.items() if n > limite]
    desde = primera(d)
    for c in d["casos"]:
        if c["real"] != "sí":
            continue
        if c["caso"] not in visto:
            avisos.append(f"{c['caso']} era real y se queda sin ningún aviso.")
        elif visto[c["caso"]] - desde[c["caso"]] > timedelta(hours=c["espera_horas"]):
            tarde = en_horas(visto[c["caso"]] - desde[c["caso"]])
            avisos.append(f"{c['caso']} era real, podía esperar {c['espera_horas']} h y se ve {tarde} más tarde.")
    if avisos:
        raise Aviso("\n".join(avisos))
    print(f"Decisiones: ningún turno pasa de {limite}, y los casos reales conservan un aviso a tiempo.")


PARTES = {"mano": revisar_mano, "turnos": revisar_turnos, "limite": revisar_limite, "decisiones": revisar_decisiones}


def main(que):
    if que == "preparar":
        return preparar()
    mal = 0
    for parte in PARTES if que == "todo" else [que]:
        if que == "todo" and parte == "limite":
            continue  # decisiones ya lo revisa
        try:
            PARTES[parte]()
        except Aviso as aviso:
            mal += 1
            print(f"Todavía no ({parte}):\n{aviso}")
    sys.exit(bool(mal))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "todo")
