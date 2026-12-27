#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/. Tiene los criterios: abrilo después de terminar.

    python3 revisar.py alcance      tu tabla de credenciales expuestas
    python3 revisar.py fallas       los tres planes que fallan
    python3 revisar.py plan         tu plan: lo corre y mira cómo quedó todo
    python3 revisar.py informe      tu bitácora y tu informe, contra tu plan
    python3 revisar.py              todo
"""
import re
import sys

from comun import (AGENTE, CAMPOS_FALLAS, CAMPOS_INFORME, COLUMNAS, COLUMNAS_ALCANCE, INVENTARIO, SERVICIO, TOCADO, TRABAJO, Aviso,
                   credenciales_de, filas_csv,
                   hora, hora_paso, leer_campos, leer_plan, simple, t)
from simular import EXPUESTAS, QUIENES, simular

SI, NO = {"si", "s", "x", "yes", "y", "true", "expuesta", "exposed"}, {"no", "n", "false"}
TIPOS = {"hecho": "hecho", "fact": "hecho", "decision": "decision", "accion": "accion", "action": "accion", "pregunta": "pregunta", "question": "pregunta"}
VACIOS = {"", "-", "...", "…", "no consta", "not stated"}
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def mira(texto):
    print(f"{t('mirá', 'look')}   {texto}")


def titulo(es, en):
    print(t(es, en))
    return problemas


def alcance():
    antes = titulo("Alcance", "Reach")
    vistas = {}
    for fila in filas_csv("alcance.csv", COLUMNAS_ALCANCE):
        creds = credenciales_de(fila["credencial"])
        if len(creds) != 1 or creds[0] in vistas:
            raise Aviso(t(f"alcance.csv: «{fila['credencial']}» no está en el inventario, o está repetida.", f"alcance.csv: “{fila['credencial']}” is not in the inventory, or appears twice."))
        vistas[creds[0]] = fila
    for cred in INVENTARIO:
        fila = vistas.get(cred)
        if not fila:
            falla(t(f"falta el renglón de {cred}", f"the line for {cred} is missing"))
            continue
        dicha, camino = simple(fila["expuesta"]).strip("."), simple(fila["camino"])
        if dicha not in SI | NO:
            falla(t(f"{cred}: en expuesta va si o no", f"{cred}: exposed takes yes or no"))
        elif (dicha in SI) != (cred in EXPUESTAS):
            falla(t(f"{cred}: volvé a mirar desde dónde se lee, y si con lo que había en {TOCADO} se llega hasta ahí", f"{cred}: look again at where it can be read from, and whether what was on {TOCADO} gets that far"))
        elif camino in VACIOS:
            falla(t(f"{cred}: falta el camino, o por qué no se llega", f"{cred}: the route is missing, or why it can't be reached"))
        elif cred in EXPUESTAS and not re.search("ssh[- ]ivan|servidor" if len(EXPUESTAS[cred]) > 1 else TOCADO, camino):
            falla(t(f"{cred}: el camino tiene que nombrar por dónde se llega, con los nombres del inventario", f"{cred}: the route has to say how it is reached, with the names from the inventory"))
    if problemas == antes:
        bien(t("las doce están clasificadas, con su camino o su motivo", "all twelve are classified, with their route or their reason"))


def fallas():
    antes = titulo("Tres planes que fallan", "Three plans that fail")
    campos = leer_campos("fallas.txt", CAMPOS_FALLAS)
    for es, en in CAMPOS_FALLAS:
        if campos[es] in VACIOS:
            falla(t(f"falta «{es}:»", f"“{en}:” is missing"))
    if problemas == antes:
        bien(t("están las nueve respuestas. Compará lo que esperabas con cada corrida", "the nine answers are there. Compare what you expected with each run"))


def plan():
    antes = titulo("Plan", "Plan")
    p = leer_plan(TRABAJO / "plan.txt")
    r = simular(p)
    a = r["accesos"]
    if not p["aislado"] or p["desde"] == TOCADO:
        falla(t(f"en tu plan {TOCADO} ya está aislado, y los cambios salen de otro equipo", f"in your plan {TOCADO} is already isolated, and the changes come from another machine"))
    for cred, abre in a.prueba().items():
        if abre:
            falla(t(f"{cred}: quien entró todavía abre {abre} con ella", f"{cred}: the intruder can still open {abre} with it"))
    if not any(a.prueba().values()):
        bien(t("ninguna de las seis le abre nada a quien entró", "none of the six opens anything for the intruder"))
        ultimo = max((x["n"] for x in r["pasos"] if x["cerradas"]), default=1)
        print(t(f"       La última dejó de servirle a las {hora_paso(ultimo):%H:%M}", f"       The last one stopped working for them at {hora_paso(ultimo):%H:%M}"))
    otras = [c for c in INVENTARIO if c in r["tocadas"] - set(EXPUESTAS)]
    if otras:
        falla(t(f"no hacía falta tocar: {', '.join(otras)}", f"there was no need to touch: {', '.join(otras)}"))
    else:
        bien(t("las otras seis siguen iguales", "the other six stay the same"))
    for cred, quien in QUIENES.items():
        if not a.trabaja(cred):
            falla(t(f"{quien[0]}: no tiene una que sirva", f"{quien[1]}: has none that works"))
        elif not a.usa[cred]:
            falla(t(f"{quien[0]}: sigue con la vieja", f"{quien[1]}: still on the old one"))
    for x in r["pasos"]:
        for hecho, cred in x["hechos"]:
            mira(t(f"p{x['n']:02d}: quien entró {'leyó la nueva' if hecho == 'lee' else 'abrió otra sesión'}, {cred}. ¿Qué tenía que ir antes?",
                   f"p{x['n']:02d}: the intruder {'read the new one' if hecho == 'lee' else 'opened another session'}, {cred}. What had to come first?"))
    for cred in (SERVICIO, AGENTE):
        if r["cortado"][cred]:
            mira(t(f"{QUIENES[cred][0]}: {r['cortado'][cred]} min cortado. ¿Hacía falta? La respuesta va en la bitácora", f"{QUIENES[cred][1]}: down for {r['cortado'][cred]} min. Was it needed? The answer goes in the log"))
    if problemas == antes:
        bien(t("el servicio, el agente, la copia, Iván y Lucía trabajan con las nuevas", "the service, the agent, the backup, Iván and Lucía work with the new ones"))
    return r


def bitacora():
    """Las entradas que valen: sin las que otra corrige. Avisa lo que está mal escrito."""
    entradas, corregidas = [], set()
    for i, fila in enumerate(filas_csv("bitacora.csv", [tuple(COLUMNAS)]), 1):
        hecho, anotado = hora(fila["hora_hecho"]), hora(fila["hora_anotado"])
        fila["tipo"], fila["hecho"], fila["n"] = TIPOS.get(simple(fila["tipo"])), hecho, i
        fila["pasos"] = {int(x) for x in re.findall(r"\bp\s*(\d+)", fila["evidencia"].lower())}
        for desde, hasta in re.findall(r"\bp\s*(\d+)\s*(?:-|–|a|al|hasta|to|through)\s*p?\s*(\d+)", fila["evidencia"].lower()):
            fila["pasos"] |= set(range(int(desde), min(int(hasta), 99) + 1))
        if fila["numero"] != str(i):
            falla(t(f"bitácora: la entrada {i} tiene el número «{fila['numero']}». Van 1, 2, 3…", f"log: entry {i} has the number “{fila['numero']}”. They go 1, 2, 3…"))
        if not hecho or not anotado:
            falla(t(f"bitácora, entrada {i}: las horas van así, 2027-07-08T14:00:00Z", f"log, entry {i}: times go like this, 2027-07-08T14:00:00Z"))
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


NOMBRAN = {SERVICIO: r"servicio|service|publicar-grilla|token-servicio", AGENTE: r"agente|\bagent\b|asistente|token-agente"}


def informe():
    r = simular(leer_plan(TRABAJO / "plan.txt"))
    antes = titulo("Bitácora", "Log")
    entradas = bitacora()
    decisiones = [e for e in entradas if e["tipo"] == "decision" and simple(e["motivo"]) not in VACIOS]
    if not any("marta" in simple(e["quien"]) for e in decisiones):
        falla(t("falta una entrada decision con el orden elegido, su motivo y Marta en quien: es quien lo autoriza",
                "a decision entry with the chosen order, its reason and Marta in quien (who) is missing: Marta authorises it"))
    for cred in EXPUESTAS:
        cierre = max((x["n"] for x in r["pasos"] if x["cred"] == cred and x["verbo"] in ("anular", "cambiar", "cerrar") and not x["nota"]), default=None)
        if cierre is None:
            falla(t(f"{cred}: en tu plan la vieja nunca deja de servir", f"{cred}: in your plan the old one never stops working"))
            continue
        citan = [e for e in entradas if e["tipo"] == "accion" and cred in credenciales_de(e["que"]) and cierre in e["pasos"]]
        if not citan:
            falla(t(f"{cred}: falta una entrada accion que la nombre en que y cite p{cierre:02d} en evidencia", f"{cred}: an accion (action) entry that names it in que (what) and cites p{cierre:02d} in evidencia is missing"))
        elif citan[0]["hecho"] and not any(hora_paso(n) <= e["hecho"] <= hora_paso(n + 1) for e in citan if e["hecho"] for n in e["pasos"]):
            mira(t(f"{cred}: la hora de la entrada {citan[0]['n']} no es la de los pasos que cita", f"{cred}: the time of entry {citan[0]['n']} isn't that of the steps it cites"))
    for cred in (SERVICIO, AGENTE):
        if not r["cortado"][cred]:
            continue
        corte = next(x["n"] for x in r["pasos"] if cred in x["sin"])
        quienes = ("marta", "ivan") if cred == AGENTE else ("marta",)
        if any(re.search(NOMBRAN[cred], simple(f"{e['que']} {e['motivo']}")) and corte in e["pasos"] and any(q in simple(e["quien"]) for q in quienes) for e in decisiones):
            bien(t(f"{QUIENES[cred][0]}: el corte está decidido y tiene motivo", f"{QUIENES[cred][1]}: the cut was decided and has a reason"))
        else:
            falla(t(f"{QUIENES[cred][0]} estuvo cortado {r['cortado'][cred]} min: falta una entrada decision que lo nombre, con su motivo y con p{corte:02d} en evidencia. La autoriza {' o '.join(q.capitalize() for q in quienes)}",
                    f"{QUIENES[cred][1]} was down for {r['cortado'][cred]} min: a decision entry that names it, with its reason and p{corte:02d} in evidencia, is missing. {' or '.join(q.capitalize() for q in quienes)} authorises it"))
    if problemas == antes:
        bien(t("la decisión y los seis cambios están anotados", "the decision and the six changes are noted"))
    antes = titulo("Informe", "Report")
    campos = leer_campos("informe.txt", CAMPOS_INFORME)
    for (es, en), cred in zip(CAMPOS_INFORME, (SERVICIO, AGENTE)):
        dicho = re.fullmatch(r"(\d+|cero|ninguno|zero|none)\s*(min|minutos?|minutes?)?\.?", simple(campos[es]))
        valor = None if not dicho else int(dicho[1]) if dicho[1].isdigit() else 0
        if valor is None:
            falla(t(f"«{es}:» lleva un número de minutos", f"“{en}:” takes a number of minutes"))
        elif valor != r["cortado"][cred]:
            falla(t(f"«{es}:» dice {valor}, y con este plan fueron {r['cortado'][cred]}", f"“{en}:” says {valor}, and with this plan it was {r['cortado'][cred]}"))
    for es, en in CAMPOS_INFORME[2:]:
        if campos[es] in VACIOS:
            falla(t(f"falta «{es}:»", f"“{en}:” is missing"))
    if problemas == antes:
        bien(t("los minutos coinciden con tu plan. Lo que explicás, comparalo con la solución", "the minutes match your plan. Compare what you explain with the solution"))


if __name__ == "__main__":
    partes = {"alcance": alcance, "reach": alcance, "fallas": fallas, "failures": fallas, "plan": plan, "informe": informe, "report": informe}
    args = sys.argv[1:]
    try:
        if not args:
            for parte in (alcance, fallas, plan, informe):
                parte()
        elif len(args) == 1 and args[0] in partes:
            partes[args[0]]()
        else:
            sys.exit(__doc__)
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
    if not problemas:
        bien(t("no falta nada", "nothing is missing"))
    sys.exit(1 if problemas else 0)
