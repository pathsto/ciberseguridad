#!/usr/bin/env python3
"""Prepara la práctica, muestra los casos y simula una hora, de a diez minutos.

    python3 simular.py preparar        crea trabajo/ (con «en» al final, en inglés)
    python3 simular.py caso 1          muestra un caso. La primera vez guarda una copia de tu tabla
    python3 simular.py correr 1        corre tu plan de trabajo/planes.txt
    python3 simular.py correr invertido
"""
import sys
from datetime import datetime, timedelta

from casos import CASOS, SE_LLEVA
from comun import COLUMNAS, COLUMNAS_TABLA, MEDIDAS, RASTROS, TRABAJO, Aviso, leer_planes, leer_tabla, problemas_tabla, t

TURNOS = 6


def simular(numero, pasos):
    """Lo que pasa en una hora. «turnos» tiene un renglón por turno; lo demás es la cuenta final."""
    caso = CASOS[numero]
    puestas, juntado, perdido, parado = [], {}, {}, {}
    cantidad, por_turno = caso["danio"][:2]
    inicio, turnos = datetime.strptime(caso["inicio"], "%Y-%m-%dT%H:%M"), []
    for n in range(1, TURNOS + 1):
        orden, cual = pasos[n - 1] if n <= len(pasos) else ("esperar", None)
        turno = {"n": n, "hora": inicio + timedelta(minutes=10 * (n - 1)), "orden": orden, "cual": cual, "nota": "", "pierde": [], "se_fue": []}
        apagado = {"apagar", "quitar"} & set(puestas)
        if orden == "medida":
            if cual in puestas:
                turno["nota"] = t("ya estaba puesta", "it was already in place")
            elif apagado:
                turno["nota"] = t("el equipo ya está apagado: no cambia nada", "the machine is already off: it changes nothing")
            else:
                puestas.append(cual)
                turno["pierde"] = [r for r in RASTROS if r in caso["rastros"] & SE_LLEVA[cual] and r not in juntado and r not in perdido and r not in caso["afuera"]]
                perdido.update({r: (n, cual) for r in turno["pierde"]})
        elif orden == "volver":
            if cual in ("apagar", "quitar"):
                raise Aviso(t("En esta hora no se vuelve a encender: antes hay que copiar el disco.", "The machine isn't switched back on during this hour: the disk has to be copied first."))
            if cual in puestas:
                puestas.remove(cual)
            else:
                turno["nota"] = t("no estaba puesta", "it wasn't in place")
        elif orden == "juntar":
            if cual in juntado:
                turno["nota"] = t("ya lo tenías", "you already had it")
            elif cual not in caso["rastros"]:
                turno["nota"] = t("no había nada de eso que sirva para este caso", "there was nothing of that kind that helps in this case")
            elif cual in perdido:
                turno["nota"] = t(f"ya no estaba: se perdió en c{numero}-t{perdido[cual][0]}", f"it was gone: it was lost in c{numero}-t{perdido[cual][0]}")
            elif apagado and cual not in caso["afuera"]:
                turno["nota"] = t("el equipo está apagado. Lo que quedó en el disco se lee después, con una copia", "the machine is off. What stayed on the disk is read later, from a copy")
            else:
                juntado[cual] = n
        turno["activo"] = por_turno > 0 and not caso["frena"] & set(puestas)
        cantidad += por_turno if turno["activo"] else 0
        turno["cantidad"] = cantidad
        turno["parado"] = [i for i, (_, _, medidas) in enumerate(caso["trabajo"]) if medidas & set(puestas)]
        for i in turno["parado"]:
            parado[i] = parado.get(i, 0) + 10
        for rastro, ultimo in caso["solos"].items():
            if n == ultimo and rastro not in juntado and rastro not in perdido:
                turno["se_fue"].append(rastro)
                perdido[rastro] = (n, None)
        turnos.append(turno)
    return {"turnos": turnos, "puestas": puestas, "juntado": juntado, "perdido": perdido, "parado": parado, "cantidad": cantidad}


def nombre_paso(orden, cual):
    if orden == "medida":
        return t(*MEDIDAS[cual])
    if orden == "juntar":
        return t("juntar ", "collect ") + t(*RASTROS[cual])
    if orden == "volver":
        return t("volver atrás: ", "undo: ") + t(*MEDIDAS[cual])
    return t("esperar", "wait")


def contestar(numero, r):
    """[(pregunta, respuesta)] según lo que se juntó, se perdió o quedó."""
    salida = []
    for rastro, es, en in CASOS[numero]["preguntas"]:
        if rastro in r["juntado"]:
            que = t(f"se puede contestar: lo juntaste en c{numero}-t{r['juntado'][rastro]}", f"it can be answered: you collected it in c{numero}-t{r['juntado'][rastro]}")
        elif rastro in r["perdido"]:
            que = t(f"YA NO SE PUEDE CONTESTAR: se perdió en c{numero}-t{r['perdido'][rastro][0]}", f"IT CAN NO LONGER BE ANSWERED: it was lost in c{numero}-t{r['perdido'][rastro][0]}")
        elif rastro in CASOS[numero]["afuera"]:
            que = t("se puede contestar: hay otra copia, en el router", "it can be answered: there is another copy, on the router")
        elif rastro in ("disco", "registro"):
            que = t("se puede contestar: quedó guardado en un disco", "it can be answered: it stayed saved on a disk")
        else:
            que = t("todavía se puede contestar: sigue en el equipo, sin juntar", "it can still be answered: it is still on the machine, not collected")
        salida.append((t(es, en), que))
    return salida


def mostrar(numero, plan, extra=""):
    caso, r = CASOS[numero], simular(numero, plan["pasos"])
    que = t(*caso["danio"][2:])
    lineas = [t(f"Caso {numero}{extra}. ", f"Case {numero}{extra}. ") + t(*caso["titulo"]),
              t(f"{caso['inicio'][:10]}, horas en UTC. Al empezar: {caso['danio'][0]} {que}", f"{caso['inicio'][:10]}, times in UTC. At the start: {caso['danio'][0]} {que}"),
              t("Esperabas: ", "You expected: ") + plan["espero"], ""]
    # Los turnos de espera del final en los que ya no cambia nada van en un solo renglón.
    corte = TURNOS
    while corte > 1 and r["turnos"][corte - 1]["orden"] == "esperar" and not r["turnos"][corte - 1]["activo"] and not r["turnos"][corte - 1]["se_fue"]:
        corte -= 1
    for turno in r["turnos"][:corte]:
        nota = f" ({turno['nota']})" if turno["nota"] else ""
        lineas.append(f"c{numero}-t{turno['n']}  {turno['hora']:%H:%M}  {nombre_paso(turno['orden'], turno['cual'])}{nota}")
        if caso["danio"][1]:
            estado = t("sigue", "goes on") if turno["activo"] else t("frenado", "stopped")
            lineas.append(t("    daño: ", "    damage: ") + f"{estado}. {turno['cantidad']} {que}")
        if turno["pierde"]:
            lineas.append(t("    se pierde: ", "    lost: ") + ", ".join(t(*RASTROS[x]) for x in turno["pierde"]))
        if turno["se_fue"]:
            lineas.append(t("    se fue solo: ", "    gone on its own: ") + ", ".join(t(*RASTROS[x]) for x in turno["se_fue"]))
        for i in turno["parado"]:
            lineas.append(t("    parado: ", "    halted: ") + t(*caso["trabajo"][i][:2]))
    if corte < TURNOS:
        desde, hasta = r["turnos"][corte], r["turnos"][-1]
        tramo = f"c{numero}-t{desde['n']}  {desde['hora']:%H:%M}" + (t(" a ", " to ") + f"{hasta['hora']:%H:%M}" if hasta is not desde else "")
        lineas.append(tramo + t("  esperar: todo sigue igual", "  wait: everything stays the same"))
    lineas += ["", t("Al terminar la hora", "At the end of the hour")]
    lineas.append(t("  daño: ", "  damage: ") + f"{r['cantidad']} {que}, " + (t("y sigue", "and it goes on") if r["turnos"][-1]["activo"] else t("y no sigue", "and it doesn't go on")))
    lineas += [t("  parado: ", "  halted: ") + f"{t(*caso['trabajo'][i][:2])}, {m} min" for i, m in r["parado"].items()] or [t("  parado: nadie", "  halted: nobody")]
    lineas.append(t("  siguen puestas: ", "  still in place: ") + (", ".join(t(*MEDIDAS[m]) for m in r["puestas"]) or t("ninguna", "none")))
    lineas += [f"  {pregunta}\n    {respuesta}" for pregunta, respuesta in contestar(numero, r)]
    return "\n".join(lineas)


def exigir_plan(planes, cual):
    plan = planes.get(cual)
    titulo = t("invertido", "reversed") if cual == "invertido" else t(f"caso {cual}", f"case {cual}")
    if not plan or not plan["pasos"]:
        raise Aviso(t(f"En planes.txt, [{titulo}] no tiene ningún paso. Si decidís no hacer nada, escribí: esperar", f"In planes.txt, [{titulo}] has no steps. If you decide to do nothing, write: wait"))
    if len(plan["pasos"]) > TURNOS:
        raise Aviso(t(f"[{titulo}] tiene {len(plan['pasos'])} pasos y en una hora entran {TURNOS}.", f"[{titulo}] has {len(plan['pasos'])} steps and an hour holds {TURNOS}."))
    if not plan["espero"]:
        raise Aviso(t(f"[{titulo}]: antes de correrlo, completá «espero:» con lo que creés que va a pasar.", f"[{titulo}]: before running it, complete “expect:” with what you think will happen."))
    numero = cual
    if cual == "invertido":
        numero = int(plan["caso"]) if plan["caso"] in list("12345") else 0
        if not numero:
            raise Aviso(t("[invertido]: en «caso:» va el número del caso que repetís, de 1 a 5.", "[reversed]: “case:” takes the number of the case you repeat, from 1 to 5."))
    if numero == 4 and any(m == "pausar" for _, m in plan["pasos"]):
        raise Aviso(t("En el caso 4 no hay ningún agente que pausar.", "In case 4 there is no agent to pause."))
    return numero, plan


def preparar(lengua="es"):
    if lengua not in ("es", "en"):
        raise Aviso("preparar | preparar en")
    if TRABAJO.exists():
        raise Aviso(t("Ya existe trabajo/. Para empezar de nuevo, cambiale el nombre.", "trabajo/ already exists. To start again, rename it."))
    TRABAJO.mkdir()
    (TRABAJO / "idioma.txt").write_text(lengua + "\n", encoding="utf-8")
    columnas = COLUMNAS_TABLA[lengua == "en"]
    planes = t("# Un renglón por turno de diez minutos, seis como máximo. Los que falten son de espera.\n"
               "# Una medida, «juntar» y un rastro, «volver» y una medida, o «esperar». Por ejemplo: juntar procesos\n"
               "# «espero:» va en un solo renglón y antes de correr el plan.\n",
               "# One line per ten-minute turn, six at most. Any that are missing are spent waiting.\n"
               "# A measure, “collect” and a trace, “undo” and a measure, or “wait”. For example: collect processes\n"
               "# “expect:” goes on a single line, and before running the plan.\n")
    planes += "".join(t(f"\n[caso {n}]\nespero:\n", f"\n[case {n}]\nexpect:\n") for n in CASOS)
    planes += t("\n[invertido]\ncaso:\nespero:\ndiferencia:\n", "\n[reversed]\ncase:\nexpect:\ndifference:\n")
    for nombre, contenido in {
        "tabla.csv": ",".join(columnas) + "\n" + "".join(t(*m) + "," * (len(columnas) - 1) + "\n" for m in MEDIDAS.values()),
        "planes.txt": planes,
        "bitacora.csv": ",".join(COLUMNAS) + "\n",
    }.items():
        (TRABAJO / nombre).write_text(contenido, encoding="utf-8")
    print(t("Listo: trabajo/ tiene tabla.csv, planes.txt y bitacora.csv.", "Done: trabajo/ has tabla.csv, planes.txt and bitacora.csv."))


def ver_caso(pedido=""):
    if pedido not in list("12345"):
        raise Aviso(t("Los casos van del 1 al 5: python3 simular.py caso 1", "The cases go from 1 to 5: python3 simular.py caso 1"))
    problemas = problemas_tabla(leer_tabla())
    if problemas:
        raise Aviso(t("Primero completá tu tabla en trabajo/tabla.csv:\n", "First complete your table in trabajo/tabla.csv:\n") + "\n".join(f"  - {p}" for p in problemas))
    copia = TRABAJO / "tabla-antes-de-los-casos.csv"
    if not copia.exists():
        copia.write_text((TRABAJO / "tabla.csv").read_text(encoding="utf-8-sig"), encoding="utf-8")
    caso = CASOS[int(pedido)]
    print(t(f"Caso {pedido}, inventado. ", f"Case {pedido}, invented. ") + t(*caso["titulo"]))
    print(t(f"{caso['inicio'][:10]}, {caso['inicio'][11:]} UTC\n", f"{caso['inicio'][:10]}, {caso['inicio'][11:]} UTC\n"))
    print(t(*caso["texto"]))


def correr(pedido=""):
    cual = int(pedido) if pedido in list("12345") else "invertido" if pedido in ("invertido", "reversed") else None
    if cual is None:
        raise Aviso(t("Se corre un caso por vez: python3 simular.py correr 1", "You run one case at a time: python3 simular.py correr 1"))
    if not (TRABAJO / "tabla-antes-de-los-casos.csv").exists():
        raise Aviso(t("Antes leé el caso: python3 simular.py caso 1", "Read the case first: python3 simular.py caso 1"))
    numero, plan = exigir_plan(leer_planes(), cual)
    texto = mostrar(numero, plan, t(", invertido", ", reversed") if cual == "invertido" else "")
    print(texto)
    with (TRABAJO / "corridas.txt").open("a", encoding="utf-8") as archivo:
        archivo.write(texto + "\n\n" + "-" * 40 + "\n\n")


if __name__ == "__main__":
    ordenes = {"preparar": preparar, "caso": ver_caso, "correr": correr}
    if len(sys.argv) not in (2, 3) or sys.argv[1] not in ordenes:
        sys.exit(__doc__)
    try:
        ordenes[sys.argv[1]](*sys.argv[2:])
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
