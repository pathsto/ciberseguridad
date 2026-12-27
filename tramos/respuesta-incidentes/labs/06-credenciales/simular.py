#!/usr/bin/env python3
"""Prepara la práctica y corre un plan de cambios, de a cinco minutos por paso.

    python3 simular.py preparar                       crea trabajo/ (con «en» al final, en inglés)
    python3 simular.py correr                         corre tu plan, trabajo/plan.txt
    python3 simular.py correr planes/falla-1.txt      corre otro plan
"""
import sys
from pathlib import Path

from accesos import Accesos, alcance
from comun import (CAMPOS_FALLAS, CAMPOS_INFORME, COLUMNAS, COLUMNAS_ALCANCE, INVENTARIO, MINUTOS, NOMBRES, TOCADO, TRABAJO,
                   Aviso, hora_paso, leer_campos, leer_plan, t)

EXPUESTAS = alcance(INVENTARIO, TOCADO)
QUIENES = {"token-servicio": ("el servicio publicar-grilla", "the service publicar-grilla"), "token-agente": ("el agente asistente-programacion", "the agent asistente-programacion"),
           "clave-copias": ("la copia nocturna", "the nightly backup"), "ssh-ivan": ("Iván, en servidor", "Iván, on servidor"), "contrasena-lucia": ("Lucía, en el panel", "Lucía, on the panel")}


def simular(plan):
    """{pasos: un renglón por paso, accesos: cómo quedó todo, cortado: minutos por credencial, tocadas}"""
    a = Accesos(INVENTARIO, TOCADO, plan["aislado"])
    pasos, cortado, tocadas = [], dict.fromkeys(QUIENES, 0), set()
    for n, (verbo, cred) in enumerate(plan["pasos"], 1):
        nota, escrita, antes = "", None, a.abren()
        if verbo not in ("aislar", "esperar") and plan["desde"] == TOCADO and a.aislado:
            nota = t(f"no se pudo: {TOCADO} ya no tiene red", f"it couldn't be done: {TOCADO} no longer has a network")
        elif verbo == "aislar":
            nota = t("ya estaba aislado", "it was already isolated") if a.aislado else ""
            a.aislado = True
        elif verbo in ("crear", "cambiar"):
            a.nueva(cred)
            escrita = cred if plan["desde"] == TOCADO else None
            if verbo == "cambiar":
                a.anular(cred)
                a.entregar(cred)
        elif verbo == "entregar":
            if a.ultima[cred] == a.usa[cred]:
                nota = t("no hay ninguna nueva: primero se crea", "there is no new one: create it first")
            a.entregar(cred)
        elif verbo in ("anular", "cerrar"):
            if not (a.viejas(cred) if verbo == "anular" else {x for x in a.sirven if x[0] == cred}):
                nota = t("no cambió nada: ya estaba hecho", "nothing changed: it was already done")
            (a.anular if verbo == "anular" else a.cerrar)(cred)
        if cred and not nota:
            tocadas.add(cred)
        hechos = a.intruso(escrita)
        sin = [c for c in QUIENES if not a.trabaja(c)]
        for c in sin:
            cortado[c] += MINUTOS
        cerradas = sorted({c for c, _ in antes} - {c for c, _ in a.abren()}, key=list(INVENTARIO).index)
        pasos.append({"n": n, "verbo": verbo, "cred": cred, "nota": nota, "hechos": hechos, "sin": sin, "cerradas": cerradas})
    return {"pasos": pasos, "accesos": a, "cortado": cortado, "tocadas": tocadas}


def mostrar(plan, nombre):
    r = simular(plan)
    a = r["accesos"]
    estado = t("aislado", "isolated") if plan["aislado"] else t("conectado", "connected")
    lineas = [t(f"{nombre}. Cambios desde {plan['desde']}; {TOCADO}, {estado}", f"{nombre}. Changes from {plan['desde']}; {TOCADO}, {estado}")]
    if plan["espero"]:
        lineas.append(t("Esperabas: ", "You expected: ") + plan["espero"])
    lineas.append("")
    sin = []
    for p in r["pasos"]:
        que = " ".join(x for x in (t(*NOMBRES[p["verbo"]]), TOCADO if p["verbo"] == "aislar" else p["cred"]) if x)
        lineas.append(f"p{p['n']:02d}  {hora_paso(p['n']):%H:%M}  {que}" + (f" ({p['nota']})" if p["nota"] else ""))
        for hecho, cred in p["hechos"]:
            lineas.append(t(f"    quien entró lee la nueva: {cred}", f"    the intruder reads the new one: {cred}") if hecho == "lee"
                          else t(f"    quien entró abre otra sesión: {cred}", f"    the intruder opens another session: {cred}"))
        lineas += [t(f"    a quien entró ya no le sirve: {c}", f"    no longer works for the intruder: {c}") for c in p["cerradas"]]
        for es, en, cuales in (("se queda sin acceso", "loses access", [c for c in p["sin"] if c not in sin]), ("vuelve a tener acceso", "gets access back", [c for c in sin if c not in p["sin"]])):
            lineas += [t(f"    quien la usa {es}: {c}", f"    whoever uses it {en}: {c}") for c in cuales]
        sin = p["sin"]
    lineas += ["", t(f"Prueba de acceso, {hora_paso(len(r['pasos']) + 1):%H:%M}: lo que abre quien entró", f"Access test, {hora_paso(len(r['pasos']) + 1):%H:%M}: what the intruder can open")]
    for cred, abre in a.prueba().items():
        lineas.append(f"  {cred:<17} " + (t("ABRE ", "OPENS ") + abre if abre else t("no abre nada", "opens nothing")))
    lineas.append(t("Quiénes las usan", "Who uses them"))
    for cred, quien in QUIENES.items():
        como = t("NO TIENE UNA QUE SIRVA", "HAS NONE THAT WORKS") if not a.trabaja(cred) else t("trabaja con la nueva", "works with the new one") if a.usa[cred] else t("sigue con la vieja", "still on the old one")
        lineas.append(f"  {t(*quien)}: {como}. " + t(f"Cortado: {r['cortado'][cred]} min", f"Down: {r['cortado'][cred]} min"))
    otras = sorted(r["tocadas"] - set(EXPUESTAS), key=list(INVENTARIO).index)
    lineas.append(t("Las otras seis: ", "The other six: ") + (t("cambiaste ", "you changed ") + ", ".join(otras) if otras else t("siguen iguales", "stay the same")))
    return "\n".join(lineas)


def preparar(lengua="es"):
    if lengua not in ("es", "en"):
        raise Aviso("preparar | preparar en")
    if TRABAJO.exists():
        raise Aviso(t("Ya existe trabajo/. Para empezar de nuevo, cambiale el nombre.", "trabajo/ already exists. To start again, rename it."))
    TRABAJO.mkdir()
    (TRABAJO / "idioma.txt").write_text(lengua + "\n", encoding="utf-8")
    en = lengua == "en"
    for nombre, contenido in {
        "alcance.csv": ",".join(COLUMNAS_ALCANCE[en]) + "\n" + "".join(f"{c},,\n" for c in INVENTARIO),
        "fallas.txt": t("# Para cada plan que falla: qué esperás, antes de correrlo; qué falló y cómo se arregla, después.\n",
                        "# For each plan that fails: what you expect, before running it; what failed and how it is fixed, afterwards.\n")
        + "".join(("\n" if i % 3 == 0 else "") + f"{c[en]}:\n" for i, c in enumerate(CAMPOS_FALLAS)),
        "plan.txt": t("# Un paso por renglón. Cada uno lleva cinco minutos.\n# «espero:» va en un solo renglón, y antes de correr el plan.\ndesde:\nespero:\n",
                      "# One step per line. Each one takes five minutes.\n# “expect:” goes on a single line, and before running the plan.\nfrom:\nexpect:\n"),
        "bitacora.csv": ",".join(COLUMNAS) + "\n",
        "informe.txt": t("# Los minutos, en números. Lo demás, con tus palabras.\n", "# The minutes, in numbers. The rest, in your own words.\n") + "".join(f"{c[en]}:\n" for c in CAMPOS_INFORME),
    }.items():
        (TRABAJO / nombre).write_text(contenido, encoding="utf-8")
    print(t("Listo: trabajo/ tiene alcance.csv, fallas.txt, plan.txt, bitacora.csv e informe.txt.", "Done: trabajo/ has alcance.csv, fallas.txt, plan.txt, bitacora.csv and informe.txt."))


def correr(cual=None):
    ruta = Path(cual) if cual else TRABAJO / "plan.txt"
    if not TRABAJO.is_dir():
        raise Aviso(t("Primero prepará la práctica: python3 simular.py preparar", "First prepare the practice: python3 simular.py preparar en"))
    plan = leer_plan(ruta)
    nombre = ruta.name.split(".")[0]
    if nombre in ("falla-1", "falla-2", "falla-3"):
        campo = CAMPOS_FALLAS[3 * (int(nombre[-1]) - 1)]
        if not leer_campos("fallas.txt", CAMPOS_FALLAS)[campo[0]]:
            raise Aviso(t(f"Antes de correrlo, completá «{campo[0]}:» en trabajo/fallas.txt.", f"Before running it, complete “{campo[1]}:” in trabajo/fallas.txt."))
    elif not plan["espero"]:
        raise Aviso(t(f"{ruta.name}: antes de correrlo, completá «espero:» con lo que creés que va a pasar.", f"{ruta.name}: before running it, complete “expect:” with what you think will happen."))
    texto = mostrar(plan, nombre)
    print(texto)
    with (TRABAJO / "corridas.txt").open("a", encoding="utf-8") as archivo:
        archivo.write(texto + "\n\n" + "-" * 40 + "\n\n")


if __name__ == "__main__":
    ordenes = {"preparar": preparar, "correr": correr}
    if len(sys.argv) not in (2, 3) or sys.argv[1] not in ordenes:
        sys.exit(__doc__)
    try:
        ordenes[sys.argv[1]](*sys.argv[2:])
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
