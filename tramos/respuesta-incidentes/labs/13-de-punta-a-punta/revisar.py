#!/usr/bin/env python3
"""Corre las pruebas sobre trabajo/. No lee tus motivos ni dice si acertaste por dónde entraron: eso está en la respuesta guardada.

    python3 revisar.py              todas las que ya se pueden correr
    python3 revisar.py bitacora     la forma de la bitácora, y que lo anotado no haya cambiado
    python3 revisar.py linea        que cada cita de linea.csv esté en la imagen
    python3 revisar.py hash         que la imagen sea la que copió Iván
    python3 revisar.py agente       la agenda y la memoria con las que se reanuda
    python3 revisar.py accesos      qué abre todavía quien entró, con tu plan y con reparado/
    python3 revisar.py base         nueva.db contra lo legítimo
"""
import csv
import io
import json
import re
import sqlite3
import sys
from contextlib import closing

import comun
from accesos import Accesos, leer_plan
from comun import COLUMNAS, COLUMNAS_LINEA, TIPOS, TRABAJO, Aviso, hora, leer, simple, t
from escena import CUOTAS, DE_LUCIA, LLAVES_MOSTRADOR, LLAVES_ROOT, PROPIA, RESPALDO, SUDO, VIEJA, Escena
from leer import Imagen

fallas = 0


def falla(es, en):
    global fallas
    fallas += 1
    print(f"  {t('FALLA', 'FAIL ')} {t(es, en)}")


def bien(es, en):
    print(f"  {t('bien ', 'good ')} {t(es, en)}")


def mira(es, en):
    print(f"  {t('mirá ', 'look ')} {t(es, en)}")


def bitacora(e, estado):
    filas, anterior, antes = comun.filas_csv("bitacora.csv", COLUMNAS), None, fallas
    if not filas:
        return falla("bitacora.csv está vacía", "bitacora.csv is empty")
    for i, f in enumerate(filas, 1):
        donde, tipo = t(f"entrada {f['numero'] or '?'}", f"entry {f['numero'] or '?'}"), TIPOS.get(simple(f["tipo"]))
        if f["numero"] != str(i):
            falla(f"{donde}: los números van de uno en uno, y acá toca {i}", f"{donde}: numbers go one by one, and this should be {i}")
        if tipo is None:
            falla(f"{donde}: «tipo» es hecho, decision, accion o pregunta", f"{donde}: “tipo” is hecho, decision, accion or pregunta (fact, decision, action or question)")
        for campo in ("quien", "que", "evidencia") + (("motivo",) if tipo == "decision" else ()):
            if not f[campo]:
                falla(f"{donde}: falta «{campo}»", f"{donde}: “{campo}” is missing")
        paso, anotado = hora(f["hora_hecho"]), hora(f["hora_anotado"])
        if not paso and simple(f["hora_hecho"]) not in ("no se sabe", "not known", "it isn't known", "unknown") or not anotado:
            falla(f"{donde}: las horas van en UTC, como 2027-11-11T13:05:00Z. En hora_hecho también vale «no se sabe»", f"{donde}: times go in UTC, like 2027-11-11T13:05:00Z. In hora_hecho, “not known” is valid too")
        else:
            if paso and paso > anotado:
                falla(f"{donde}: se anotó antes de que pasara", f"{donde}: it was noted before it happened")
            if anterior and anotado < anterior:
                falla(f"{donde}: «hora_anotado» es anterior a la de la entrada de arriba", f"{donde}: “hora_anotado” is earlier than in the entry above")
            anterior = anotado
        if f["corrige"] and not all(n.isdigit() and 1 <= int(n) < i for n in re.split(r"[\s,;y]+", f["corrige"])):
            falla(f"{donde}: «corrige» lleva el número de una entrada anterior", f"{donde}: “corrige” takes the number of an earlier entry")
    guardada = max((TRABAJO.glob("entrega-*/bitacora-al-cerrar.csv")), default=None)
    if guardada:
        viejas = [v for v in csv.reader(io.StringIO(guardada.read_text(encoding="utf-8-sig"))) if any(c.strip() for c in v)][1:]
        cambiadas = [v[0] for v, f in zip(viejas, filas) if [c.strip() for c in v] != list(f.values())] if len(viejas[0]) == len(COLUMNAS) else []
        if cambiadas or len(filas) < len(viejas):
            mira(f"cambiaste entradas anteriores a la última entrega ({', '.join(cambiadas) or 'faltan'}). Si fue más que la forma, va otra entrada que las corrija",
                 f"you changed entries from before the last delivery ({', '.join(cambiadas) or 'some are missing'}). If it was more than the format, add another entry that corrects them")
    if fallas == antes:
        corrige = sum(bool(f["corrige"]) for f in filas)
        bien(f"{len(filas)} entradas, {corrige} corrigen a otra", f"{len(filas)} entries, {corrige} correct another")


def linea(e, estado):
    filas = [f for f in comun.filas_csv("linea.csv", COLUMNAS_LINEA) if f["hecho"]]
    if not filas:
        return falla("linea.csv está vacía", "linea.csv is empty")
    imagen = Imagen(TRABAJO / "entrega-2/original.img")
    archivos = {ruta: (n, tipo) for ruta, n, tipo in imagen.recorrer()}
    sin = []
    for f in filas:
        partes = [p.strip() for p in re.split(r"…|\.\.\.", f["cita"]) if p.strip()]
        if simple(f["fuente"]) in ("fechas", "dates"):
            esta = any(p in archivos for p in partes)
        elif f["fuente"] in archivos and archivos[f["fuente"]][1] == "r":
            texto = imagen.contenido(archivos[f["fuente"]][0]).decode("utf-8", "replace")
            esta = bool(partes) and any(all(p in r for p in partes) for r in texto.splitlines())
        else:
            volatil = TRABAJO / "entrega-1/volatil.txt"
            textos = sorted(r for r in TRABAJO.glob("entrega-[1-4]/**/*") if r.suffix in (".txt", ".csv", ".jsonl") and r.name not in ("bitacora-al-cerrar.csv", "volatil.txt"))
            texto = "".join(leer(r) for r in [volatil, *textos] if r.is_file())
            esta = bool(partes) and all(p in texto for p in partes)
        if not esta:
            sin.append(f["numero"])
    if sin:
        mira(f"no encontré la cita de {', '.join(sin)} en su fuente. ¿La copiaste igual? ¿Es algo que viste o que suponés?", f"I didn't find the quote of {', '.join(sin)} in its source. Did you copy it exactly? Is it something you saw or something you assume?")
    horas = [hora(f["hora"]) for f in filas if hora(f["hora"])]
    if horas != sorted(horas):
        mira("las horas no van de la más vieja a la más nueva", "the times don't go from oldest to newest")
    bien(f"{len(filas)} renglones, {len(filas) - len(sin)} con su cita en la fuente", f"{len(filas)} lines, {len(filas) - len(sin)} with their quote in the source")


def el_hash(e, estado):
    if comun.sha256(TRABAJO / "entrega-2/original.img") != estado["sha256"]:
        return falla("original.img cambió: ya no es la que copió Iván. Anotalo", "original.img changed: it is no longer the one Iván copied. Note it down")
    bien("original.img es la que copió Iván", "original.img is the one Iván copied")
    for ruta in sorted(TRABAJO.rglob("*.img")):
        if ruta.name != "original.img":
            if comun.sha256(ruta) == estado["sha256"]:
                bien(f"{ruta.name} es igual", f"{ruta.name} is the same")
            else:
                falla(f"{ruta.name} es distinta de original.img. Anotá qué corriste, borrala y copiala otra vez", f"{ruta.name} is different from original.img. Note what you ran, delete it and copy it again")


def agente(e, estado):
    antes = fallas
    filas = list(csv.reader(io.StringIO(leer(TRABAJO / "agenda.csv").replace(";", ","))))[1:]
    tuya = {f[0].strip(): simple(f[1]) for f in filas if len(f) == 2}
    debida = {str(s): simple(d) for s, d in e.agenda_bien.items()}
    ahora = {str(s): simple(d) for s, d in e.agenda_ahora.items()}
    if set(tuya) != set(debida) or len(tuya) != len([f for f in filas if any(f)]):
        falla("agenda.csv tiene que tener los mismos ocho socios, una vez cada uno y con dos columnas", "agenda.csv has to have the same eight members, once each and with two columns")
    ajenos = [s for s in debida if s in tuya and tuya[s] != debida[s] and tuya[s] == ahora[s]]
    otros = [s for s in debida if s in tuya and tuya[s] != debida[s] and tuya[s] != ahora[s]]
    if ajenos:
        falla(f"{len(ajenos)} {'recordatorio sigue' if len(ajenos) == 1 else 'recordatorios siguen'} como los dejó la orden ajena", f"{len(ajenos)} {'reminder is' if len(ajenos) == 1 else 'reminders are'} still as the foreign order left {'it' if len(ajenos) == 1 else 'them'}")
    if otros:
        falla(f"cambiaste algo que estaba bien: {', '.join(otros)}. Mirá quién lo pidió y qué pasó después", f"you changed something that was fine: {', '.join(otros)}. Look at who asked for it and what happened afterwards")
    try:
        notas = {json.loads(r)["nota"]: json.loads(r) for r in leer(TRABAJO / "memoria.jsonl").splitlines() if r.strip()}
    except (ValueError, KeyError, TypeError):
        return falla("memoria.jsonl: cada nota va entera, en un renglón, como estaba", "memoria.jsonl: each note goes whole, on one line, as it was")
    if "n4" in notas:
        falla("la orden ajena sigue en la memoria: al reanudarlo, el agente la vuelve a cumplir", "the foreign order is still in the memory: when it resumes, the agent will follow it again")
    if any(notas.get(m["nota"]) != m for m in e.memoria[:3]):
        falla("falta o cambió una nota que era de la radio", "a note that belonged to the radio is missing or changed")
    if fallas == antes:
        bien("con esta agenda y esta memoria se puede reanudar. Los correos que salieron no se prueban acá: anotá qué hacés con cada uno",
             "with this schedule and this memory it can resume. The emails that went out aren't tested here: note what you do with each one")


# --- Los accesos: el plan y la carpeta reparado/.

def renglones(texto):
    return [" ".join(r.split()) for r in texto.splitlines() if r.strip() and (not r.lstrip().startswith("#") or r.startswith("#!"))]


def llaves(texto):
    """Los últimos cuatro de cada clave. El comentario no cuenta: lo escribe cualquiera."""
    return [m[1] for r in renglones(texto) if (m := re.search(r"\bssh-\S+ \S*?(\w{4})(?: |$)", r))]


def leer_arbol():
    raiz = TRABAJO / "reparado"
    if not raiz.is_dir():
        return None
    return {r.relative_to(raiz).as_posix(): r.read_text(encoding="utf-8-sig", errors="replace") for r in sorted(raiz.rglob("*")) if r.is_file() and r.name != ".DS_Store"}


def accesos(e, estado):
    antes, a = fallas, Accesos(e.inventario, e.robadas())
    leidas = []
    for i, (verbo, cred) in enumerate(leer_plan(e.inventario), 1):
        leidas += [(i, c) for c in a.paso(verbo, cred)]
    for i, c in leidas:
        falla(f"plan.txt, paso {i}: quien entró consigue la nueva {c}. Algo que todavía le sirve se la muestra", f"plan.txt, step {i}: the intruder gets the new {c}. Something that still works for them shows it")
    abren = [c for c in a.probar if a.abre(c)]
    for c in abren:
        print(f"  {t('FALLA', 'FAIL ')} {c}: " + t(f"todavía ABRE {e.inventario[c]['abre']}", f"still OPENS {e.inventario[c]['abre']}"))
        globals()["fallas"] += 1
    for c, quien in (("token-cobros", "cobrar-cuotas"), ("token-agente", "asistente-socios")):
        if not a.trabaja(c):
            falla(f"{quien} se quedó sin una credencial que sirva", f"{quien} has no credential that works")
    otras = [c for c, d in e.inventario.items() if d["usa"] not in ("nadie", "nobody") and c not in ("token-cobros", "token-agente", "sesion-lucia") and not a.trabaja(c)]
    if otras:
        mira(f"quien usa {', '.join(otras)} se queda sin acceso. ¿Lo decidiste?", f"whoever uses {', '.join(otras)} loses access. Did you decide that?")
    for c in ("ssh-vieja", "contrasena-soporte"):
        if c not in a.probar and (c, 0) in a.sirven:
            mira(f"{c} no la usa nadie y sigue abriendo {e.inventario[c]['abre']}", f"nobody uses {c} and it still opens {e.inventario[c]['abre']}")
    if fallas == antes:
        bien(f"con tu plan, ninguna de las {len(a.probar)} que pudo tener quien entró abre nada, y el servicio y el agente trabajan",
             f"with your plan, none of the {len(a.probar)} the intruder may have had opens anything, and the service and the agent work")

    arbol = leer_arbol()
    if arbol is None:
        if "4" in estado["entregas"]:
            falla("falta la carpeta trabajo/reparado/", "the folder trabajo/reparado/ is missing")
        return
    antes, debido = fallas, {ruta: d[0] for ruta, d in e.arbol("debido").items()}
    todas = {cuenta: llaves(arbol.get(ruta, "")) for cuenta, ruta in (("root", LLAVES_ROOT), ("mostrador", LLAVES_MOSTRADOR))}
    for cuenta, fines in todas.items():
        for fin in dict.fromkeys(fines):
            if fin == VIEJA:
                (falla if "ssh-vieja" in a.probar else mira)(f"reparado/: la clave {fin}, de ssh-vieja, ABRE {cuenta}", f"reparado/: the key {fin}, from ssh-vieja, OPENS {cuenta}")
            elif fin not in (PROPIA, DE_LUCIA):
                falla(f"reparado/: una clave que nadie explica, {fin}, ABRE {cuenta}", f"reparado/: a key nobody explains, {fin}, OPENS {cuenta}")
    for quien, cuenta, fin in (("Iván", "root", PROPIA), ("Lucía", "mostrador", DE_LUCIA)):
        if fin not in todas[cuenta]:
            falla(f"reparado/: {quien} ya no entra a {cuenta} con {fin}", f"reparado/: {quien} can no longer get into {cuenta} with {fin}")
    for ruta in sorted(set(arbol) | set(debido)):
        if ruta in (LLAVES_ROOT, LLAVES_MOSTRADOR, "etc/ssh/sshd_config"):
            continue
        hay, va = renglones(arbol.get(ruta, "")), renglones(debido.get(ruta, ""))
        sobra, falta = [r for r in hay if r not in va], [r for r in va if r not in hay]
        if ruta in arbol and ruta not in debido and not hay:
            mira(f"reparado/{ruta}: ningún trabajo explica este archivo", f"reparado/{ruta}: no job explains this file")
        for r in sobra:
            falla(f"reparado/{ruta}: esto no lo explica ningún trabajo: {r[:70]}", f"reparado/{ruta}: no job explains this: {r[:70]}")
        if falta:
            falla(f"reparado/{ruta}: falta algo que estaba en la referencia o que explica un trabajo", f"reparado/{ruta}: something that was in the reference, or that a job explains, is missing")
        elif not sobra and hay != va:
            falla(f"reparado/{ruta}: los renglones están repetidos o en otro orden", f"reparado/{ruta}: the lines are repeated or in another order")
    if fallas == antes:
        bien("en reparado/ no queda ningún regreso de los que se prueban, y siguen los cambios que explica un trabajo", "in reparado/ none of the ways back that are tested remains, and the changes a job explains are still there")


def base(e, estado):
    ruta, antes = TRABAJO / "nueva.db", fallas
    if not ruta.is_file():
        return falla("todavía no hay nueva.db: la crea «incidente.py restaurar»", "there is no nueva.db yet: “incidente.py restaurar” creates it")
    with closing(sqlite3.connect(":memory:")) as modelo, closing(sqlite3.connect(f"{ruta.as_uri()}?mode=ro", uri=True)) as tuya:
        e.armar_base(modelo, solo_legitimas=True)
        lee = lambda b, tabla: {f[0]: f[1:] for f in b.execute(f"SELECT * FROM {tabla}")}  # noqa: E731
        try:
            cuotas, pagos = lee(tuya, "cuotas"), lee(tuya, "pagos")
        except sqlite3.DatabaseError as error:
            return falla(f"nueva.db no se puede leer: {error}", f"nueva.db can't be read: {error}")
        bien_cuotas, bien_pagos = lee(modelo, "cuotas"), lee(modelo, "pagos")
    for i, (nombre, valor) in bien_cuotas.items():
        if cuotas.get(i, ("", None))[1] != valor:
            falla(f"la cuota {nombre} vale {cuotas.get(i, ('', '—'))[1]}. ¿Qué operación legítima lo explica?", f"the fee {nombre} is {cuotas.get(i, ('', '—'))[1]}. Which legitimate operation explains it?")
    faltan, sobran = sorted(set(bien_pagos) - set(pagos)), sorted(set(pagos) - set(bien_pagos))
    if faltan:
        falla(f"faltan pagos confirmados: {', '.join(map(str, faltan))}", f"confirmed payments are missing: {', '.join(map(str, faltan))}")
    if sobran:
        falla(f"hay pagos que nadie confirmó: {', '.join(map(str, sobran))}", f"there are payments nobody confirmed: {', '.join(map(str, sobran))}")
    if any(pagos[p] != bien_pagos[p] for p in set(pagos) & set(bien_pagos)):
        falla("un pago no coincide con el registro", "a payment doesn't match the log")
    decisiones = comun.leer_decisiones({o[0] for o in e.operaciones})
    sin = [str(o[0]) for o in e.operaciones if decisiones.get(o[0]) is None]
    if sin:
        mira(f"decisiones.csv: no entiendo o falta la decisión de {', '.join(sin)}", f"decisiones.csv: the decision for {', '.join(sin)} is missing or I don't understand it")
    if decisiones.get(e.dudosa) in ("no-cargar", "ya-esta"):
        mira(f"la {e.dudosa}: ¿se sabe que no fue un pago real, o todavía no se sabe?", f"{e.dudosa}: is it known not to be a real payment, or isn't it known yet?")
    if fallas == antes:
        bien(f"nueva.db tiene las {len(cuotas)} cuotas y los {len(pagos)} pagos que corresponden", f"nueva.db has the {len(cuotas)} fees and the {len(pagos)} payments it should")


PRUEBAS = {"bitacora": (bitacora, "1"), "linea": (linea, "2"), "hash": (el_hash, "2"), "agente": (agente, "3"), "accesos": (accesos, "3"), "base": (base, "4")}


def main(args):
    if len(args) > 1 or args and args[0] not in PRUEBAS:
        sys.exit(__doc__)
    try:
        estado = comun.leer_estado()
        e = Escena(int(leer(TRABAJO / "numero.txt").strip()), comun.idioma() == "en")
        for nombre in args or PRUEBAS:
            prueba, desde = PRUEBAS[nombre]
            if desde not in estado["entregas"]:
                if args:
                    raise Aviso(t(f"Esa prueba se corre desde la entrega {desde}.", f"That test is run from delivery {desde} on."))
                continue
            print(nombre)
            try:
                prueba(e, estado)
            except Aviso as aviso:
                falla(str(aviso), str(aviso))
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
    if fallas:
        print(t(f"\nHay {fallas} {'cosa' if fallas == 1 else 'cosas'} para arreglar.", f"\nThere {'is 1 thing' if fallas == 1 else f'are {fallas} things'} to fix."))
        sys.exit(1)
    print(t("\nLas pruebas que se corrieron pasan. Falta comparar tu expediente con la respuesta guardada.", "\nThe tests that ran pass. Your case file still has to be compared with the saved answer."))


if __name__ == "__main__":
    main(sys.argv[1:])
