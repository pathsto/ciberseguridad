"""Pasa los días del caso por tus cuentas y tu regla.

Uso: python3 correr.py                 un día común: a mano y con el agente, y los dos límites
     python3 correr.py cuenta 150 2    lo mismo con otras alertas por día y otros minutos de revisión
     python3 correr.py pico            el día de 300 alertas y las tres salidas
     python3 correr.py cola            dónde quedan los problemas del pico, con tu regla
     python3 correr.py cola caja       lo mismo, si el ruido apunta a otro equipo
     python3 correr.py tope            el día del pico con tres topes de gasto
     python3 correr.py tope 600        con el tope que elijas, en créditos
     python3 correr.py en ...          lo mismo, en inglés
"""
import math
import sys

import comun as c

T = {
    "es": {"falta": "Falta escribir {} en cuentas.py.", "numero": "{} tiene que devolver un número y devolvió {!r}.",
           "comun": "Turno de {} minutos, {} alertas", "col": ("por alerta", "entran", "hacen falta", "sobran"),
           "mano": "a mano", "agente": "con el agente", "limites": "Los dos límites",
           "lim1": "con {} alertas, revisar cada una puede llevar hasta {} minutos",
           "lim2": "con {} minutos de revisión, entran hasta {} alertas",
           "otra": "Si revisar cada una lleva otra cosa", "col2": ("revisar", "por alerta", "entran", "¿entran las {}?"), "si": "sí", "no": "no",
           "rapido": "1. Revisar más rápido",
           "r1": "{} alertas en {} minutos: {} para cada una. Rehacer una de cada {} lleva {}. Para revisar quedan {}.",
           "r2": "Prueba guardada, con 40 propuestas del agente ya investigadas. Ocho estaban mal.",
           "r3": "  a {} minutos cada una: encontró {} de las 8 malas",
           "cerrar": "2. Cerrar lo que sobra", "espera": "3. Dejarlo en espera",
           "dias": ("día", "esperaban", "entraron", "atendidas", "cerradas", "quedan"),
           "cierra": "La cuenta cierra los siete días.", "nocierra": "Tu cuenta dice que no cierran los días: {}",
           "cola": "Día 2, con tu regla: entran {} de {}. El ruido apunta a {}.",
           "colp": ("problema", "hora", "equipo", "lugar", "si queda en espera", "si se cierra lo que sobra"),
           "atendida": "se atiende el día {}", "nunca": "sin atender al día 7", "mirada": "atendida", "ciega": "cerrada sin mirar",
           "mas": "La que más esperó, de los siete días: {} ({}, {}).", "un_dia": "1 día", "varios": "{} días", "ninguna": "Ninguna alerta esperó.",
           "tope": "Día 2: {} alertas, {} créditos por propuesta",
           "colt": ("tope", "gastado", "propuestas", "con agente", "a mano", "atendidas", "quedan", "sin propuesta"),
           "notat": "«sin propuesta»: de las que quedan, las que el agente no llegó a mirar."},
    "en": {"falta": "{} isn't written yet in cuentas.py.", "numero": "{} has to return a number and it returned {!r}.",
           "comun": "Shift of {} minutes, {} alerts", "col": ("per alert", "fit", "needed", "left over"),
           "mano": "by hand", "agente": "with the agent", "limites": "The two limits",
           "lim1": "with {} alerts, reviewing each one can take up to {} minutes",
           "lim2": "with {} minutes of review, up to {} alerts fit",
           "otra": "If reviewing each one takes something else", "col2": ("review", "per alert", "fit", "do the {} fit?"), "si": "yes", "no": "no",
           "rapido": "1. Review faster",
           "r1": "{} alerts in {} minutes: {} for each one. Redoing one in {} takes {}. That leaves {} for reviewing.",
           "r2": "Saved trial, with 40 of the agent's proposals already investigated. Eight were wrong.",
           "r3": "  at {} minutes each: found {} of the 8 wrong ones",
           "cerrar": "2. Close what doesn't fit", "espera": "3. Leave it waiting",
           "dias": ("day", "waiting", "came in", "handled", "closed", "left"),
           "cierra": "The count balances on all seven days.", "nocierra": "Your count says these days don't balance: {}",
           "cola": "Day 2, with your rule: {} of {} fit. The noise targets {}.",
           "colp": ("problem", "time", "machine", "place", "if it's left waiting", "if what doesn't fit is closed"),
           "atendida": "handled on day {}", "nunca": "not handled by day 7", "mirada": "handled", "ciega": "closed without looking",
           "mas": "The one that waited longest, of the seven days: {} ({}, {}).", "un_dia": "1 day", "varios": "{} days", "ninguna": "No alert waited.",
           "tope": "Day 2: {} alerts, {} credits per proposal",
           "colt": ("cap", "spent", "proposals", "with agent", "by hand", "handled", "left", "no proposal"),
           "notat": "“no proposal”: of the ones left, those the agent didn't get to look at."},
}
ALIAS = {"count": "cuenta", "peak": "pico", "queue": "cola", "cap": "tope"}


def principal():
    pedido = [ALIAS.get(p.lower(), p.lower()) for p in sys.argv[1:]]
    en = pedido[:1] == ["en"]
    if pedido[:1] in (["en"], ["es"]):
        pedido.pop(0)
    t = T["en" if en else "es"]
    modo, datos = (pedido[0], pedido[1:]) if pedido else ("cuenta", [])

    def n(valor):
        texto = f"{valor:.2f}".rstrip("0").rstrip(".")
        texto = "0" if texto == "-0" else texto
        return texto if en else texto.replace(".", ",")

    try:
        if modo == "cuenta" and len(datos) in (0, 2):
            llegan, revisar = (int(datos[0]), float(datos[1].replace(",", "."))) if datos else (c.LLEGAN, c.REVISAR)
            bien = 0 < llegan <= 100000 and 0 <= revisar <= 1000
        elif modo == "tope" and len(datos) <= 1:
            topes = [int(datos[0])] if datos else [360, 450, 900]
            bien = 0 <= topes[0] <= 1000000
        else:
            bien = pedido == ["pico"] or (modo == "cola" and (not datos or len(datos) == 1 and datos[0] in c.EQUIPOS))
    except ValueError:
        bien = False
    if not bien:
        sys.exit(__doc__)
    por_alerta, tope_revisar, no_cierran, regla = c.cargar_cuentas(en)

    def numero(nombre, funcion, *partes):
        salio = funcion(*partes)
        if salio is None:
            sys.exit(t["falta"].format(nombre))
        if isinstance(salio, bool) or not isinstance(salio, (int, float)) or not math.isfinite(salio):
            sys.exit(t["numero"].format(nombre, salio))
        return salio

    def con_agente(revisar):
        minutos = numero("por_alerta", por_alerta, revisar, c.A_MANO, c.CADA)
        if minutos <= 0:
            sys.exit(t["numero"].format("por_alerta", minutos))
        return minutos

    if modo == "cuenta":
        minutos = con_agente(revisar)
        print(t["comun"].format(c.TURNO, llegan) + "\n")
        print(f"{'':<15}" + "".join(f"{x:>13}" for x in t["col"]))
        for nombre, cada_una in ((t["mano"], c.A_MANO), (t["agente"], minutos)):
            celdas = (cada_una, c.entran(c.TURNO, cada_una), llegan * cada_una, c.TURNO - llegan * cada_una)
            print(f"{nombre:<15}" + "".join(f"{n(x):>13}" for x in celdas))
        tope = numero("tope_revisar", tope_revisar, c.TURNO, llegan, c.A_MANO, c.CADA)
        print("\n" + t["limites"])
        print(t["lim1"].format(llegan, n(tope)))
        print(t["lim2"].format(n(revisar), c.entran(c.TURNO, minutos)))
        if not datos:
            print("\n" + t["otra"])
            print("".join(f"{x.format(llegan):>18}" for x in t["col2"]))
            for otro in (1, 2, 2.8, 3, 4.8, 6):
                minutos = con_agente(otro)
                caben = c.entran(c.TURNO, minutos)
                print("".join(f"{x:>18}" for x in (n(otro), n(minutos), n(caben), t["si" if caben >= llegan else "no"])))
        return

    entran_hoy = c.entran(c.TURNO, con_agente(c.REVISAR))
    if modo == "pico":
        tope = numero("tope_revisar", tope_revisar, c.TURNO, c.PICO, c.A_MANO, c.CADA)
        print(t["rapido"])
        print(t["r1"].format(c.PICO, c.TURNO, n(c.TURNO / c.PICO), c.CADA, n(c.A_MANO / c.CADA), n(tope)))
        print(t["r2"])
        print(t["r3"].format(n(2), 8))
        print(t["r3"].format(n(0.4), 3))
        for titulo, cerrar in ((t["cerrar"], True), (t["espera"], False)):
            dias = c.tabla(cerrar, entran_hoy)
            print("\n" + titulo)
            print("".join(f"{x:>11}" for x in t["dias"]))
            for d in dias:
                print("".join(f"{d[x]:>11}" for x in ("dia", "esperaban", "entraron", "atendidas", "cerradas", "quedan")))
            fallan = no_cierran(dias)
            if fallan is None:
                sys.exit(t["falta"].format("no_cierran"))
            print(t["nocierra"].format(", ".join(map(str, fallan))) if fallan else t["cierra"])
    elif modo == "cola":
        if regla(c.para_la_regla(c.alertas_del_dia(1)[0])) is None:
            sys.exit(t["falta"].format("regla"))
        ruido_en = datos[0] if datos else "consultas"
        destino = c.pasar_los_dias(regla, entran_hoy, ruido_en)
        print(t["cola"].format(entran_hoy, c.PICO, ruido_en) + "\n")
        anchos = (10, 7, 12, 7, 22, 0)
        print("".join(f"{x:<{a}}" for x, a in zip(t["colp"], anchos)))
        for d in destino.values():
            a = d["alerta"]
            if a["problema"]:
                espera = t["nunca"] if d["atendida"] is None else t["atendida"].format(d["atendida"])
                celdas = (a["id"], a["hora"], a["equipo"], d["lugar"], espera, t["mirada" if d["lugar"] <= entran_hoy else "ciega"])
                print("".join(f"{x:<{w}}" for x, w in zip(celdas, anchos)))
        esperas = [((d["atendida"] or c.DIAS) - d["alerta"]["dia"], d["alerta"]) for d in destino.values()]
        dias, alerta = max(esperas, key=lambda e: e[0])
        print("\n" + (t["mas"].format(t["un_dia"] if dias == 1 else t["varios"].format(dias), alerta["id"], alerta["equipo"]) if dias else t["ninguna"]))
    else:
        minutos = con_agente(c.REVISAR)
        print(t["tope"].format(c.PICO, c.PRECIO) + "\n")
        print("".join(f"{x:>{max(10, len(x) + 2)}}" for x in t["colt"]))
        for tope in topes:
            r = c.con_tope(tope, minutos)
            celdas = (tope, r["gastado"], r["propuestas"], r["con"], r["sin"], r["con"] + r["sin"], r["quedan_con"] + r["quedan_sin"], r["quedan_sin"])
            print("".join(f"{x:>{max(10, len(e) + 2)}}" for x, e in zip(celdas, t["colt"])))
        print(t["notat"])


if __name__ == "__main__":
    principal()
