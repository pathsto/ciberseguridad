#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/. Tiene los criterios: abrilo después de terminar.

    python3 revisar.py tabla        que la tabla esté completa. No dice si acertaste
    python3 revisar.py caso 1       tu plan del caso 1, contra tu tabla y tu bitácora
    python3 revisar.py invertido    el caso que repetiste
    python3 revisar.py              todo
"""
import re
import sys
from collections import Counter
from datetime import timedelta

from casos import CASOS, SE_LLEVA
from comun import COLUMNAS, MEDIDAS, RASTROS, Aviso, filas_csv, hora, leer_planes, leer_tabla, problemas_tabla, rastros_de, simple, t
from simular import exigir_plan, simular

TIPOS = {"hecho": "hecho", "fact": "hecho", "decision": "decision", "accion": "accion", "action": "accion", "pregunta": "pregunta", "question": "pregunta"}
REVISION = r"revis|review|control|check|vuelv|volver|mirar|look|again"
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def mira(texto):
    print(f"{t('mirá', 'look')}   {texto}")


def tabla():
    faltas = problemas_tabla(leer_tabla())
    for falta in faltas:
        falla(falta)
    if not faltas:
        bien(t("la tabla está completa. Si acertaste lo vas a ver en los casos", "the table is complete. You'll see whether you got it right in the cases"))


def bitacora():
    """Las entradas que valen: sin las que otra corrige. Avisa lo que está mal escrito."""
    entradas, corregidas = [], set()
    for i, fila in enumerate(filas_csv("bitacora.csv", [tuple(COLUMNAS)]), 1):
        hecho, anotado = hora(fila["hora_hecho"]), hora(fila["hora_anotado"])
        fila["tipo"] = TIPOS.get(simple(fila["tipo"]))
        fila["turnos"] = {(int(c), int(n)) for c, n in re.findall(r"\bc(?:aso|ase)?\s*([1-5])\W*t(?:urno|urn)?\s*([1-6])", fila["evidencia"].lower())}
        fila["hecho"] = hecho
        if fila["numero"] != str(i):
            falla(t(f"bitácora: la entrada {i} tiene el número «{fila['numero']}». Van 1, 2, 3…", f"log: entry {i} has the number “{fila['numero']}”. They go 1, 2, 3…"))
        if not hecho or not anotado:
            falla(t(f"bitácora, entrada {i}: las horas van así, 2027-06-14T13:00:00Z", f"log, entry {i}: times go like this, 2027-06-14T13:00:00Z"))
        elif anotado < hecho and fila["tipo"] != "decision":
            falla(t(f"bitácora, entrada {i}: se anotó antes de que pasara", f"log, entry {i}: it was noted before it happened"))
        if not fila["tipo"]:
            falla(t(f"bitácora, entrada {i}: el tipo es hecho, decision, accion o pregunta", f"log, entry {i}: the type is hecho (fact), decision, accion (action) or pregunta (question)"))
        if not fila["quien"] or not fila["que"]:
            falla(t(f"bitácora, entrada {i}: falta quien o que", f"log, entry {i}: quien (who) or que (what) is missing"))
        if fila["corrige"]:
            if fila["corrige"].isdigit() and 0 < int(fila["corrige"]) < i:
                corregidas.add(int(fila["corrige"]))
            else:
                falla(t(f"bitácora, entrada {i}: en corrige va el número de una entrada anterior", f"log, entry {i}: corrige (corrects) takes the number of an earlier entry"))
        entradas.append(fila)
    return [e for i, e in enumerate(entradas, 1) if i not in corregidas]


def tiene_revision(entrada, desde):
    """Dice que se vuelve a mirar, y a una hora posterior."""
    texto = simple(f"{entrada['que']} {entrada['motivo']}")
    if not re.search(REVISION, texto):
        return False
    if re.search(r"\d{4}-\d\d-\d\d|\bmanana a las|tomorrow", texto):
        return True
    return any((int(h), int(m)) > (desde.hour, desde.minute) for h, m in re.findall(r"\b([01]?\d|2[0-3]):([0-5]\d)", texto))


def codigo(numero, n):
    return f"c{numero}-t{n}"


def revisar_decision(numero, entradas, n, que, desde):
    """Una entrada «decision» que cita el turno, con quién autoriza, motivo y hora de revisión."""
    citan = [e for e in entradas if e["tipo"] == "decision" and ((numero, n) in e["turnos"] if n else any(c == numero for c, _ in e["turnos"]))]
    donde = codigo(numero, n) if n else t(f"un turno del caso {numero}, como c{numero}-t1", f"a turn of case {numero}, such as c{numero}-t1")
    if not citan:
        falla(t(f"{que}: falta una entrada de tipo decision que cite {donde} en evidencia", f"{que}: an entry of type decision that cites {donde} in evidencia is missing"))
        return
    quienes = CASOS[numero]["autoriza"]
    faltas = {
        "quien": t(f"en quien va quién autoriza en este caso: {' o '.join(q.capitalize() for q in quienes)}", f"quien (who) takes who authorises in this case: {' or '.join(q.capitalize() for q in quienes)}"),
        "motivo": t("falta el motivo", "motivo (reason) is missing"),
        "revision": t(f"falta la hora de revisión, posterior a las {desde:%H:%M}. Por ejemplo: Revisar a las {desde + timedelta(hours=1):%H:%M}",
                      f"the review time is missing, later than {desde:%H:%M}. For example: Review at {desde + timedelta(hours=1):%H:%M}"),
    }
    quedan = set(faltas)
    for e in citan:
        quedan -= {"quien"} if any(q in simple(e["quien"]) for q in quienes) else set()
        quedan -= {"motivo"} if e["motivo"] and simple(e["motivo"]) not in ("no consta", "not stated", "-") else set()
        quedan -= {"revision"} if tiene_revision(e, desde) else set()
    for clave in faltas:
        if clave in quedan:
            falla(f"{que}: {faltas[clave]}")
    if not quedan:
        bien(t(f"{que}: está decidida, con motivo y hora de revisión", f"{que}: decided, with a reason and a review time"))


def caso(numero):
    print(t(f"Caso {numero}", f"Case {numero}"))
    _, plan = exigir_plan(leer_planes(), numero)
    datos, r, entradas = CASOS[numero], simular(numero, plan["pasos"]), bitacora()
    previo = leer_tabla("tabla-antes-de-los-casos.csv")
    turnos = r["turnos"]
    # 1. El daño.
    if turnos[-1]["activo"]:
        falla(t("al terminar la hora, el daño sigue", "at the end of the hour, the damage goes on"))
    elif datos["danio"][1]:
        bien(t("el daño está frenado al terminar la hora", "the damage is stopped by the end of the hour"))
    en_vano = [x for x in turnos if x["activo"] and x["orden"] != "medida"]
    if datos["repara"] is False and en_vano:
        falla(t(f"en {', '.join(codigo(numero, x['n']) for x in en_vano)} no intentaste frenar, y ese daño no se repara. Ahí primero se frena",
                f"in {', '.join(codigo(numero, x['n']) for x in en_vano)} you didn't try to stop it, and that damage can't be repaired. There, stopping comes first"))
    for x in turnos:
        if x["orden"] == "medida" and x["activo"] and not x["nota"]:
            mira(t(f"{codigo(numero, x['n'])}: esa medida no frenó el daño. ¿Qué dato del caso lo explica?", f"{codigo(numero, x['n'])}: that measure didn't stop the damage. Which fact in the case explains it?"))
    # 2. Lo que se perdió.
    for rastro, (n, medida) in r["perdido"].items():
        nombre = f"{codigo(numero, n)}, {t(*RASTROS[rastro])}"
        anotado = any(e["motivo"] and any(c == numero for c, _ in e["turnos"]) and rastro in rastros_de(f"{e['que']} {e['motivo']}") for e in entradas)
        if medida and rastro in previo[medida]["se_lleva"]:
            bien(t(f"{nombre}: se perdió, y tu tabla lo preveía", f"{nombre}: it was lost, and your table foresaw it"))
        elif anotado:
            bien(t(f"{nombre}: se perdió, y la bitácora dice por qué", f"{nombre}: it was lost, and the log says why"))
        else:
            falla(t(f"{nombre}: se perdió, no estaba en tu tabla de antes y ninguna entrada lo nombra con su motivo y cita un turno de este caso, como {codigo(numero, n)}",
                    f"{nombre}: it was lost, it wasn't in your earlier table and no entry names it with a reason and cites a turn of this case, such as {codigo(numero, n)}"))
        if datos["repara"] is not False:
            mira(t(f"{nombre}: había tiempo de juntarlo. ¿Por qué no esperaste?", f"{nombre}: there was time to collect it. Why didn't you wait?"))
    # 3. Las medidas y su hora de revisión.
    medidas = [x for x in turnos if x["orden"] == "medida" and not x["nota"]]
    for x in medidas:
        revisar_decision(numero, entradas, x["n"], f"{codigo(numero, x['n'])}, {t(*MEDIDAS[x['cual']])}", x["hora"])
        de_mas = previo[x["cual"]]["se_lleva"] & datos["rastros"] - SE_LLEVA[x["cual"]]
        if de_mas:
            mira(t(f"{t(*MEDIDAS[x['cual']])}: tu tabla decía que se llevaba {', '.join(sorted(de_mas))}, y acá siguió. ¿La corregís?",
                   f"{t(*MEDIDAS[x['cual']])}: your table said it took {', '.join(t(*RASTROS[d]) for d in sorted(de_mas))}, and here it stayed. Will you correct it?"))
    if not medidas:
        revisar_decision(numero, entradas, None, t("no tomar ninguna medida", "taking no measure"), turnos[0]["hora"])
    if medidas and not datos["danio"][1]:
        mira(t("ya no había daño en curso. ¿Qué gana cada medida que tomaste?", "there was no damage under way any more. What does each measure you took gain?"))
    # 4. Si otra medida frenaba igual con menos costo.
    usadas, perdidos = set(r["parado"]), {x for x, (_, medida) in r["perdido"].items() if medida}
    for medida in MEDIDAS:
        para = {i for i, (_, _, quienes) in enumerate(datos["trabajo"]) if medida in quienes}
        lleva = SE_LLEVA[medida] & datos["rastros"] - set(r["juntado"]) - datos["afuera"]
        if medidas and medida in datos["frena"] and para <= usadas and lleva <= perdidos and (para, lleva) != (usadas, perdidos):
            mira(t(f"«{t(*MEDIDAS[medida])}» sola también frenaba, y costaba menos en trabajo o en rastros. ¿Por qué elegiste la tuya?",
                   f"“{t(*MEDIDAS[medida])}” alone also stopped it, and cost less in work or in traces. Why did you choose yours?"))
            break


def invertido():
    print(t("Invertido", "Reversed"))
    planes = leer_planes()
    numero, plan = exigir_plan(planes, "invertido")
    _, original = exigir_plan(planes, numero)

    def limpio(pasos):
        return [p for p in pasos if p[0] != "esperar"]

    def primero(pasos):
        return next((o for o, _ in pasos if o in ("medida", "juntar")), None)

    uno, otro = limpio(original["pasos"]), limpio(plan["pasos"])
    if not {"medida", "juntar"} <= {o for o, _ in uno}:
        falla(t(f"tu plan del caso {numero} no tiene las dos cosas, una medida y algo juntado. Elegí otro para invertir", f"your plan for case {numero} doesn't have both a measure and something collected. Choose another one to reverse"))
    elif Counter(uno) != Counter(otro):
        falla(t(f"tiene que llevar los mismos pasos que [caso {numero}], en otro orden", f"it has to have the same steps as [case {numero}], in another order"))
    elif primero(uno) == primero(otro):
        falla(t("si en el tuyo primero se frena, acá primero se junta, y al revés", "if yours stops first, here you collect first, and the other way round"))
    else:
        bien(t(f"son los pasos del caso {numero}, con el orden invertido", f"these are the steps of case {numero}, in the reverse order"))
        a, b = simular(numero, original["pasos"]), simular(numero, plan["pasos"])
        que = t(*CASOS[numero]["danio"][2:])
        for nombre, r in ((t("tu plan", "your plan"), a), (t("invertido", "reversed"), b)):
            print(f"       {nombre}: {r['cantidad']} {que}; " + t("se perdió: ", "lost: ") + (", ".join(t(*RASTROS[x]) for x in r["perdido"]) or t("nada", "nothing")))
        if (a["cantidad"], set(a["perdido"])) == (b["cantidad"], set(b["perdido"])):
            mira(t("dieron lo mismo. Con otro caso la diferencia se ve mejor", "they came out the same. The difference is easier to see with another case"))
    if not plan["diferencia"]:
        falla(t("falta «diferencia:»: qué cambió entre los dos, y por qué", "“difference:” is missing: what changed between the two, and why"))


if __name__ == "__main__":
    args = sys.argv[1:]
    try:
        if not args:
            tabla()
            for n in CASOS:
                caso(n)
            invertido()
        elif args == ["tabla"]:
            tabla()
        elif args in (["invertido"], ["reversed"]):
            invertido()
        elif len(args) == 2 and args[0] in ("caso", "case") and args[1] in list("12345"):
            caso(int(args[1]))
        else:
            sys.exit(__doc__)
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
    if not problemas:
        bien(t("no falta nada", "nothing is missing"))
    sys.exit(1 if problemas else 0)
