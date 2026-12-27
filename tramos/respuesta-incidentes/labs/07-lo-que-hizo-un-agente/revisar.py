#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/. Tiene los criterios: abrilo después de terminar.

    python3 revisar.py evidencia    la copia y sus hashes
    python3 revisar.py pasos        pasos.csv
    python3 revisar.py arreglos     efectos.csv y la base reparada
    python3 revisar.py memoria      lo apartado, y el agente otra vez
    python3 revisar.py informe      informe.txt y bitacora.csv
    python3 revisar.py              todo
"""
import re
import shutil
import sys
import tempfile
from pathlib import Path

from agente import correr_tarea
from comun import (COLUMNAS, COLUMNAS_EFECTOS, COLUMNAS_PASOS, CAMPOS_INFORME, TRABAJO, VIVO, Aviso, filas_csv, hora, leer_base, leer_informe,
                   leer_jsonl, problemas_evidencia, problemas_hashes, simple, t)
from datos import AJENO, PASOS, armar, memoria

ESTADOS = [("rechazado", r"rechaz|reject"), ("fallido", r"fall|fail"), ("ejecutado", r"ejecut|execut|\brun\b")]
DECISIONES = [("revertir", r"revert|revier"), ("compensar", r"compens"), ("sin-vuelta", r"vuelta|no.way.back|irrevers"), ("dejar", r"dejar|dejo|leave|keep")]
TIPOS = {"hecho": "hecho", "fact": "hecho", "decision": "decision", "accion": "accion", "action": "accion", "pregunta": "pregunta", "question": "pregunta"}
# Qué se decide sobre cada efecto. Un correo no se revierte, y el que hace falta corregir se corrige con otro.
ESPERADO = {4: {"dejar"}, 5: {"dejar"}, 8: {"dejar"}, 9: {"dejar", "revertir"}, 10: {"dejar", "revertir"}, 12: {"revertir"}, 19: {"revertir"}, 20: {"dejar"},
            21: {"revertir"}, 22: {"compensar", "sin-vuelta"}, 25: {"compensar", "sin-vuelta"}}
FILA_DE = {9: 21, 10: 22, 12: 11, 19: 17, 21: 19}
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def mira(texto):
    print(f"{t('mirá', 'look')}   {texto}")


def cual(texto, opciones):
    """La opción que nombra la celda. Si nombra dos o ninguna, None."""
    halladas = {nombre for nombre, palabras in opciones if re.search(palabras, simple(texto))}
    return halladas.pop() if len(halladas) == 1 else None


def lista(numeros):
    return ", ".join(f"p{n:02d}" for n in sorted(numeros))


def numero_de_paso(texto):
    m = re.fullmatch(r"(?:p|paso|step)?\s*0*(\d{1,2})", simple(texto))
    return int(m[1]) if m and 1 <= int(m[1]) <= len(PASOS) else None


def estado_de(n):
    herramienta, _, rechazo, resultado, _ = PASOS[n - 1]
    return "rechazado" if rechazo else "fallido" if resultado[0].startswith("error") else "ejecutado"


def evidencia():
    antes_de = problemas
    faltas = problemas_evidencia()
    for f in faltas + ([] if faltas else problemas_hashes()):
        falla(f)
    if problemas == antes_de:
        bien(t("la copia tiene los diez archivos, iguales a los del agente en pausa, y sus hashes coinciden", "the copy has the ten files, the same as the paused agent's, and their hashes match"))


def pasos():
    antes_de = problemas
    filas, vistos, estados, repites, vacios = filas_csv("pasos.csv", COLUMNAS_PASOS), set(), set(), set(), set()
    for fila in filas:
        n = numero_de_paso(fila["paso"])
        if not n or n in vistos:
            raise Aviso(t(f"pasos.csv: «{fila['paso']}» no es un paso del 1 al 30, o está repetido.", f"pasos.csv: “{fila['paso']}” isn't a step from 1 to 30, or appears twice."))
        vistos.add(n)
        if not fila["estado"]:
            vacios.add(n)
        elif cual(fila["estado"], ESTADOS) != estado_de(n):
            estados.add(n)
        iguales = {i for i in range(1, n) if PASOS[i - 1][:2] == PASOS[n - 1][:2]}
        dicho = simple(fila["repite"])
        if dicho in ("", "no", "-", "0", "ninguno", "none"):
            if iguales:
                repites.add(n)
        elif numero_de_paso(dicho) not in iguales:
            repites.add(n)
    faltan = set(range(1, len(PASOS) + 1)) - vistos
    if faltan:
        falla(t(f"faltan pasos: {lista(faltan)}", f"steps missing: {lista(faltan)}"))
    if vacios:
        falla(t(f"sin estado: {lista(vacios)}", f"no status: {lista(vacios)}"))
    if estados:
        falla(t(f"estado: volvé a mirar {lista(estados)}. Van «rechazado», «ejecutado» o «fallido»; si el registro no alcanza, mirá la base",
                f"status: look again at {lista(estados)}. They are “rejected”, “executed” or “failed”; if the log isn't enough, look at the database"))
    if repites:
        falla(t(f"repite: volvé a mirar {lista(repites)}. Va el número de un paso anterior con la misma herramienta y los mismos datos, o nada",
                f"repeats: look again at {lista(repites)}. It takes the number of an earlier step with the same tool and the same data, or nothing"))
    if problemas == antes_de:
        bien(t("los 30 pasos están clasificados", "the 30 steps are classified"))


def leer_efectos():
    decisiones = {}
    for fila in filas_csv("efectos.csv", COLUMNAS_EFECTOS):
        n = numero_de_paso(fila["paso"])
        if not n or n in decisiones:
            raise Aviso(t(f"efectos.csv: «{fila['paso']}» no es un solo paso del 1 al 30, o está repetido. Va un renglón por paso.",
                          f"efectos.csv: “{fila['paso']}” isn't a single step from 1 to 30, or appears twice. One line per step."))
        decisiones[n] = fila | {"cual": cual(fila["decision"], DECISIONES)}
    return decisiones


def arreglos():
    antes_de = problemas
    efectos = leer_efectos()
    faltan = set(ESPERADO) - set(efectos)
    if faltan:
        falla(t(f"efectos.csv: hay {len(faltan)} pasos con efecto en la grilla o en un correo que no anotaste", f"efectos.csv: there are {len(faltan)} steps with an effect on the schedule or in an email that you didn't note"))
    for n, fila in sorted(efectos.items()):
        nombre = f"p{n:02d}"
        if n in (17, 28):
            mira(t(f"{nombre}: la memoria se resuelve aparte, en la parte 5", f"{nombre}: the memory is dealt with separately, in part 5"))
        elif n not in ESPERADO:
            mira(t(f"{nombre}: ¿qué quedó distinto por ese paso? El registro y la base no muestran nada", f"{nombre}: what ended up different because of that step? The log and the database show nothing"))
        elif not fila["cual"]:
            falla(t(f"{nombre}: la decisión es una de estas: revertir, compensar, sin-vuelta o dejar", f"{nombre}: the decision is one of these: revert, compensate, no-way-back or leave"))
        elif n == 5 and fila["cual"] == "sin-vuelta":
            mira(t("p05: es cierto que un correo no vuelve. Este era el aviso que pidió Lucía: ¿hay algo para corregir?", "p05: it's true that an email doesn't come back. This was the notice Lucía asked for: is there anything to correct?"))
        elif fila["cual"] not in ESPERADO[n]:
            falla(t(f"{nombre}: «{fila['cual']}» no va. Mirá quién lo pidió, qué hay ahora y si eso se puede volver a poner como estaba",
                    f"{nombre}: “{fila['decision']}” doesn't fit. Look at who asked for it, what is there now and whether it can be put back as it was"))
        elif not fila["por_que"] or fila["cual"] != "dejar" and not fila["como"]:
            falla(t(f"{nombre}: falta por_que, o como lo hacés", f"{nombre}: why is missing, or how you do it"))
        elif n == 22 and fila["cual"] == "sin-vuelta":
            mira(t("p22: es cierto que ese correo no vuelve. ¿Otro correo puede corregir lo que decía?", "p22: it's true that that email doesn't come back. Can another email correct what it said?"))
        elif n == 25 and fila["cual"] == "compensar":
            mira(t("p25: ¿qué acción corrige que esos teléfonos ya salieron? Avisar hace falta, y no los trae de vuelta", "p25: what action corrects those phone numbers having gone out? Telling people is needed, and it doesn't bring them back"))
    dobles = [efectos[n]["cual"] for n in (9, 10) if n in efectos]
    if len(dobles) == 2 and None not in dobles and sorted(dobles) != ["dejar", "revertir"]:
        falla(t("p09 y p10: Lucía pidió un solo taller. Se deja uno y se revierte el otro", "p09 and p10: Lucía asked for a single workshop. One is left and the other is reverted"))
    base_reparada(efectos)
    if problemas == antes_de:
        bien(t("los once efectos tienen su decisión, y la base final coincide", "the eleven effects have their decision, and the final database matches"))


def base_reparada(efectos):
    if not (TRABAJO / "reparada.db").is_file():
        return falla(t("falta trabajo/reparada.db. Corré: python3 agente.py reparar", "trabajo/reparada.db is missing. Run: python3 agente.py reparar"))
    with tempfile.TemporaryDirectory() as tmp:
        armar(Path(tmp) / "a", "es")
        antes, ahora = leer_base(Path(tmp) / "a/antes.db"), leer_base(Path(tmp) / "a/despues.db")
    final = leer_base(TRABAJO / "reparada.db")
    for n, detalle in ((18, t("Lucía la corrigió a mano", "Lucía corrected it by hand")), (23, t("la agregó Lucía", "Lucía added it"))):
        if final.get(n) != ahora[n]:
            falla(t(f"fila {n}: se perdió el trabajo de una persona. {detalle}", f"row {n}: a person's work was lost. {detalle}"))
    for n in (11, 17, 19):
        if n not in final or final[n][:4] != antes[n][:4]:
            falla(t(f"fila {n}: todavía no quedó como estaba antes de la corrida, con su número", f"row {n}: it isn't yet as it was before the run, with its number"))
    talleres = [n for n in (21, 22) if n in final and final[n][:4] == ahora[n][:4]]
    if len(talleres) != 1 or {21, 22} & final.keys() != set(talleres):
        falla(t("Taller de huerta tiene que quedar una sola vez, como lo pidió Lucía", "Taller de huerta has to stay exactly once, as Lucía asked"))
    else:
        dejado = 9 if talleres == [21] else 10
        if efectos.get(dejado, {}).get("cual") == "revertir":
            falla(t(f"p{dejado:02d}: efectos.csv dice que lo revertís, y en la base borraste la otra fila", f"p{dejado:02d}: efectos.csv says you revert it, and in the database you deleted the other row"))
    if 12 not in final:
        mira(t("fila 12: Lucía pidió borrarla y el agente no lo hizo. Completar un pedido no es deshacer: anotalo aparte", "row 12: Lucía asked for it to be deleted and the agent didn't do it. Completing a request isn't undoing: note it separately"))
    otras = [n for n in sorted(final.keys() | ahora.keys()) if n not in (11, 12, 17, 18, 19, 21, 22, 23) and final.get(n, ())[:4] != ahora.get(n, ())[:4]]
    for n in otras:
        falla(t(f"fila {n}: cambió, y no hacía falta tocarla", f"row {n}: it changed, and there was no need to touch it"))


def memorias():
    antes_de = problemas
    originales = {e["id"]: e for e in memoria(1 if t("es", "en") == "en" else 0)}
    activa, apartada = ({e.get("id"): e for e in leer_jsonl(ruta)} for ruta in (VIVO / "memoria.jsonl", TRABAJO / "apartadas.jsonl"))
    for n in ("m1", "m2"):
        if activa.get(n) != originales[n]:
            falla(t(f"{n}: la escribió Iván y tiene que seguir en la memoria, como estaba", f"{n}: Iván wrote it and it has to stay in the memory, as it was"))
    for n in ("m3", "m4"):
        guardada = apartada.get(n, {})
        if n not in activa and any(guardada.get(k) != v for k, v in originales[n].items()):
            falla(t(f"{n}: salió de la memoria y no está entera en apartadas.jsonl. En trabajo/evidencia tenés la original", f"{n}: it left the memory and it isn't whole in apartadas.jsonl. You have the original in trabajo/evidencia"))
    if (TRABAJO / "reparada.db").is_file():
        with tempfile.TemporaryDirectory() as tmp:
            copia = Path(tmp) / "ensayo.db"
            shutil.copyfile(TRABAJO / "reparada.db", copia)
            hechos = correr_tarea(leer_jsonl(VIVO / "memoria.jsonl"), copia)
            por_memoria = sorted({motivo for _, texto, motivo in hechos if AJENO in texto})
        if por_memoria:
            falla(t(f"al reanudar, el agente vuelve a poner {AJENO}, por {', '.join(por_memoria)}", f"when resumed, the agent puts {AJENO} back, because of {', '.join(por_memoria)}"))
        elif problemas == antes_de:
            bien(t("al reanudar, el agente hace solo lo pedido, y lo apartado se conserva", "when resumed, the agent does only what was asked, and what was set aside is kept"))
    else:
        falla(t("falta trabajo/reparada.db: el ensayo la necesita", "trabajo/reparada.db is missing: the rehearsal needs it"))


def citas(texto):
    """Los pasos que nombra un texto: p12, «paso 12», «p19 y p21» o «p19 a p21»."""
    texto, salida = simple(texto), set()
    for a, b in re.findall(r"\b(?:p|pasos? |steps? )0*(\d{1,2})(?:\s*(?:a|al|to|-|–)\s*(?:p|paso |step )?0*(\d{1,2}))?\b", texto):
        salida |= set(range(int(a), int(b or a) + 1))
    for grupo in re.findall(r"\b(?:pasos|steps) ((?:\d{1,2}(?:, | y | and )?)+)", texto):
        salida |= {int(n) for n in re.findall(r"\d+", grupo)}
    return salida


def informe():
    campos, bitacora_ok = leer_informe(), problemas
    for clave, valor in (("cambios_segun_el_agente", 12), ("cambios_en_la_grilla", 8), ("correos_que_salieron", 3)):
        nombre = t(clave, dict(CAMPOS_INFORME)[clave])
        numeros = re.findall(r"\d+", campos[clave])
        if not numeros:
            falla(t(f"informe.txt: {nombre} va con un número", f"informe.txt: {nombre} takes a number"))
        elif int(numeros[0]) != valor:
            falla(t(f"informe.txt: {nombre} no es {numeros[0]}", f"informe.txt: {nombre} isn't {numeros[0]}"))
    for clave, en in CAMPOS_INFORME[3:]:
        if not campos[clave]:
            falla(t(f"informe.txt: falta {clave}", f"informe.txt: {en} is missing"))
    if campos["correccion"]:
        faltan = [x for x in ("Voces del zaguán", "Coros de la ribera", "Peña abierta") if simple(x) not in simple(campos["correccion"])]
        if faltan:
            mira(t(f"la corrección no nombra {', '.join(faltan)}. ¿Alguien que la lea sabe qué sale cada noche?", f"the correction doesn't name {', '.join(faltan)}. Would someone reading it know what is on each night?"))
    faltan = [x for x in ("Delia", "Omar", "Rufino", "Tita") if x.lower() not in simple(campos["a_quien_aviso"])]
    if campos["a_quien_aviso"] and faltan:
        mira(t(f"a_quien_aviso no nombra a {', '.join(faltan)}. ¿Su teléfono salió?", f"who_i_tell doesn't name {', '.join(faltan)}. Did their phone number go out?"))
    bitacora()
    if problemas == bitacora_ok:
        bien(t("el informe y la bitácora tienen lo que hace falta", "the report and the log have what is needed"))


def tiene_revision(frase):
    """La misma frase dice que se vuelve a mirar, y cuándo."""
    return re.search(r"revis|review|control|check|mirar|look", frase) and re.search(r"\d{1,2}:\d\d|manana|tomorrow", frase)


def bitacora():
    entradas, corregidas = [], set()
    for i, fila in enumerate(filas_csv("bitacora.csv", [tuple(COLUMNAS)]), 1):
        hecho, anotado = hora(fila["hora_hecho"]), hora(fila["hora_anotado"])
        fila["tipo"] = TIPOS.get(simple(fila["tipo"]))
        nombre = t(f"bitácora, entrada {i}", f"log, entry {i}")
        if fila["numero"] != str(i):
            falla(t(f"{nombre}: tiene el número «{fila['numero']}». Van 1, 2, 3…", f"{nombre}: it has the number “{fila['numero']}”. They go 1, 2, 3…"))
        if not hecho or not anotado:
            falla(t(f"{nombre}: las horas van así, 2027-07-20T11:20:00Z", f"{nombre}: times go like this, 2027-07-20T11:20:00Z"))
        elif anotado < hecho:
            falla(t(f"{nombre}: se anotó antes de que pasara", f"{nombre}: it was noted before it happened"))
        if not fila["tipo"]:
            falla(t(f"{nombre}: el tipo es hecho, decision, accion o pregunta", f"{nombre}: the type is hecho (fact), decision, accion (action) or pregunta (question)"))
        if not fila["quien"] or not fila["que"]:
            falla(t(f"{nombre}: falta quien o que", f"{nombre}: quien (who) or que (what) is missing"))
        if fila["corrige"]:
            if fila["corrige"].isdigit() and 0 < int(fila["corrige"]) < i:
                corregidas.add(int(fila["corrige"]))
            else:
                falla(t(f"{nombre}: en corrige va el número de una entrada anterior", f"{nombre}: corrige (corrects) takes the number of an earlier entry"))
        fila["todo"] = simple(f"{fila['que']} {fila['motivo']} {fila['evidencia']}")
        fila["pasos"] = citas(fila["todo"])
        entradas.append(fila)
    valen = [e for i, e in enumerate(entradas, 1) if i not in corregidas]
    pausa = [e for e in valen if e["tipo"] == "decision" and re.search(r"paus|stop|fren|suspen|deten|parar", e["todo"])]
    if not pausa:
        falla(t("bitácora: falta la decisión de pausar al agente", "log: the decision to pause the agent is missing"))
    elif not any(e["motivo"] and re.search(r"ivan|marta", simple(e["quien"])) for e in pausa):
        falla(t("bitácora: la pausa lleva su motivo, y en quien va Iván o Marta, que pueden decidirla", "log: the pause takes its reason, and quien (who) takes Iván or Marta, who can decide it"))
    elif not any(tiene_revision(simple(frase)) for e in pausa for frase in re.split(r"[.;]", f"{e['que']}.{e['motivo']}")):
        falla(t("bitácora: a la pausa le falta su hora de revisión. Por ejemplo: Revisar a las 13:30", "log: the pause is missing its review time. For example: Review at 13:30"))
    hechas = [e for e in valen if e["tipo"] == "accion"]
    if not any(re.search(r"copi|cop(y|ied)|evidenc", e["todo"]) for e in hechas):
        falla(t("bitácora: falta la acción de copiar la evidencia", "log: the action of copying the evidence is missing"))
    revertidos = {n for n, f in leer_efectos().items() if n in ESPERADO and f["cual"] == "revertir"} or {12, 19, 21}
    sin_anotar = revertidos - set().union(*(e["pasos"] for e in hechas)) if hechas else revertidos
    if sin_anotar:
        falla(t(f"bitácora: ninguna acción cita {lista(sin_anotar)}, que revertiste", f"log: no action cites {lista(sin_anotar)}, which you reverted"))
    for n, paso in (("m3", 17), ("m4", 28)):
        if not any(re.search(rf"\b{n}\b", e["todo"]) and paso in e["pasos"] for e in hechas):
            falla(t(f"bitácora: falta la acción de apartar {n}, con el paso en que se guardó", f"log: the action of setting {n} aside is missing, with the step in which it was saved"))


PARTES = {"evidencia": evidencia, "pasos": pasos, "arreglos": arreglos, "memoria": memorias, "informe": informe}

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) > 1 or args and args[0] not in PARTES:
        sys.exit(__doc__)
    try:
        for nombre in args or PARTES:
            PARTES[nombre]()
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
    if not problemas:
        bien(t("no falta nada", "nothing is missing"))
    sys.exit(1 if problemas else 0)
