"""Compara trabajo/ con la respuesta guardada. Lo llama check.sh. Tiene respuestas: no lo abras antes de terminar."""
import sys

import apoyo
import armar
import reglas
import semana
from apoyo import Problema, a_fecha, a_texto, leer_csv, mas

SI = ("sí", "si", "yes")
SALIDAS = {"problema real": "problema real", "real problem": "problema real",
           "actividad permitida": "actividad permitida", "allowed activity": "actividad permitida",
           "regla equivocada": "regla equivocada", "wrong rule": "regla equivocada",
           "no se puede determinar": "no se puede determinar", "cannot be determined": "no se puede determinar",
           "can't be determined": "no se puede determinar", "can’t be determined": "no se puede determinar"}
RESPUESTAS = dict({s: "sí" for s in SI}, no="no", **{t: "no se puede saber" for t in (
    "no se puede saber", "cannot be known", "can't be known", "can’t be known", "cannot tell", "can't tell", "can’t tell")})
PAPELES = {"fallo": "el primer fallo", "ingreso": "el ingreso", "conexión": "la conexión a un destino que no es habitual",
           "salida": "el cierre de la sesión"}


def ids_de(texto):
    return [t for t in texto.replace(",", " ").replace(";", " ").split() if t]


# --- Leer lo que escribiste. Solo mira la forma.

def leer_fuentes():
    horas = set()
    for n, r in enumerate(leer_csv("fuentes.csv", ("fuente", "equipo", "desde", "hasta")), 1):
        if (r["fuente"], r["equipo"]) not in armar.PARES:
            raise Problema(f"fuentes.csv, renglón {n}: {r['fuente']} de {r['equipo']} no está en esperadas")
        try:
            desde, hasta = a_fecha(r["desde"]), a_fecha(r["hasta"])
        except ValueError:
            raise Problema(f"fuentes.csv, renglón {n}: las horas van como 2027-03-01T14:00:00Z") from None
        if (desde.minute, desde.second, hasta.minute, hasta.second) != (0, 0, 0, 0) or not desde < hasta:
            raise Problema(f"fuentes.csv, renglón {n}: van horas en punto, y «hasta» es después de «desde»")
        t = r["desde"]
        while t < r["hasta"]:
            horas.add((r["fuente"], r["equipo"], t))
            t = mas(t, 3600)
    if not horas:
        raise Problema("fuentes.csv no tiene ningún renglón")
    return horas


def leer_casos():
    casos, lugares = {}, set()
    for r in leer_csv("casos.csv", ("lugar", "caso", "alertas", "motivo")):
        if not r["lugar"].isdigit() or int(r["lugar"]) in lugares or not r["caso"] or r["caso"] in casos:
            raise Problema("casos.csv: cada caso lleva un nombre y un número de lugar, sin repetir ninguno de los dos")
        if not ids_de(r["alertas"]) or not r["motivo"]:
            raise Problema(f"casos.csv: a «{r['caso']}» le faltan las alertas o el motivo")
        lugares.add(int(r["lugar"]))
        casos[r["caso"]] = (int(r["lugar"]), ids_de(r["alertas"]))
    if not casos:
        raise Problema("casos.csv no tiene ningún caso")
    return casos


def leer_cierres():
    cierres = {}
    for r in leer_csv("cierres.csv", ("caso", "salida", "permiso", "escalar", "citas")):
        if r["salida"].lower() not in SALIDAS:
            raise Problema(f"cierres.csv, «{r['caso']}»: en salida va una de las cuatro, así escrita: " + ", ".join(sorted(set(SALIDAS.values()))))
        if r["escalar"].lower() not in SI + ("no",):
            raise Problema(f"cierres.csv, «{r['caso']}»: en escalar va sí o no")
        if r["caso"] in cierres:
            raise Problema(f"cierres.csv: «{r['caso']}» está dos veces")
        r["salida"], r["escalar"] = SALIDAS[r["salida"].lower()], r["escalar"].lower() != "no"
        r["permiso"] = "" if r["permiso"].lower() in ("", "ninguno", "none") else r["permiso"].upper()
        r["citas"] = ids_de(r["citas"])
        cierres[r["caso"]] = r
    if not cierres:
        raise Problema("cierres.csv no tiene ningún caso")
    return cierres


def leer_linea(eventos):
    linea = leer_csv("linea.csv", ("id", "hora_corregida", "orden", "nota"))
    if len(linea) < 4:
        raise Problema("linea.csv tiene menos de cuatro renglones")
    for n, r in enumerate(linea):
        if r["id"] not in eventos:
            raise Problema(f"linea.csv: no hay ningún evento {r['id']}")
        if len(r["hora_corregida"]) == 8:
            r["hora_corregida"] = eventos[r["id"]]["hora"][:11] + r["hora_corregida"] + "Z"
        try:
            a_fecha(r["hora_corregida"])
        except ValueError:
            raise Problema(f"linea.csv, {r['id']}: la hora va como 14:05:00 o completa") from None
        r["orden"] = {"sure": "seguro", "doubtful": "dudoso", "first": "primero"}.get(r["orden"].lower(), r["orden"].lower())
        if r["orden"] not in (("primero", "", "seguro") if n == 0 else ("seguro", "dudoso")):
            raise Problema(f"linea.csv, {r['id']}: en orden va seguro o dudoso, y en el primer renglón, primero")
    if len({r["id"] for r in linea}) != len(linea):
        raise Problema("linea.csv tiene un evento dos veces")
    return linea


def leer_preguntas():
    respuestas = {}
    for r in leer_csv("preguntas.csv", ("numero", "respuesta", "evidencia")):
        if r["respuesta"].lower() not in RESPUESTAS:
            raise Problema(f"preguntas.csv, {r['numero']}: va sí, no o no se puede saber")
        if not r["evidencia"]:
            raise Problema(f"preguntas.csv, {r['numero']}: falta la evidencia")
        respuestas[r["numero"]] = (RESPUESTAS[r["respuesta"].lower()], ids_de(r["evidencia"]))
    if set(respuestas) != {"1", "2", "3", "4"}:
        raise Problema("preguntas.csv lleva las preguntas 1 a 4, una vez cada una")
    return respuestas


# --- Comparar. Cada función devuelve lo que falta: si no falta nada, una lista vacía.

def ver_fuentes(ctx):
    mias, h, faltan = leer_fuentes(), ctx["r"]["hueco"], set()
    t = h["desde"]
    while t < h["hasta"]:
        faltan.add((h["fuente"], h["equipo"], t))
        t = mas(t, 3600)
    dice = []
    if faltan - mias:
        dice.append(f"hay {len(faltan - mias)} horas sin señal que no están en tu lista. Contá horas distintas, no filas")
    if mias - faltan:
        dice.append(f"tu lista tiene {len(mias - faltan)} horas que sí tienen señal. Mirá si «hasta» entra, y si no era un lote que llegó tarde")
    return dice


def identidad(con):
    """La identidad de cada evento que no es señal, hecha sin SQL."""
    tabla = con.execute("SELECT identidad, fuente, nombre, desde, hasta FROM identidades").fetchall()
    cierto = {}
    for ident, hora, fuente, actor, origen in con.execute("SELECT id, hora, fuente, actor, origen FROM eventos WHERE accion <> 'señal'"):
        nombre = actor or origen
        quien = [i for i, f, n, desde, hasta in tabla if f == fuente and n == nombre and desde <= hora and (hasta is None or hora < hasta)]
        cierto[ident] = quien[0] if quien else None
    return cierto


def ver_unir(ctx):
    sql = apoyo.leer("unir.sql")
    for con, donde in ((ctx["con"], "en tu semana"), (armar.Semana(ctx["r"]["numero"] + 1).base(), "en otra semana, armada con otro número")):
        nombres, filas = apoyo.filas(con, sql)
        nombres = [n.lower().split(".")[-1] for n in nombres]
        if "id" not in nombres or "identidad" not in nombres:
            return ["la consulta tiene que devolver las columnas id e identidad"]
        a, b, cierto = nombres.index("id"), nombres.index("identidad"), identidad(con)
        filas = [(f[a], None if f[b] in ("", "ninguna", "sin identidad", "none") else f[b]) for f in filas]
        senales = {i for i, in con.execute("SELECT id FROM eventos WHERE accion = 'señal'")}
        filas = [f for f in filas if f[0] not in senales]
        dice = []
        if len(filas) > len({f[0] for f in filas}):
            dice.append(f"{donde}, {len(filas) - len({f[0] for f in filas})} filas de más: algún evento sale dos veces. Mirá las fechas")
        if set(cierto) - {f[0] for f in filas}:
            dice.append(f"{donde}, faltan {len(set(cierto) - {f[0] for f in filas})} eventos. Uno sin identidad también tiene que salir, y uno sin «hasta» sigue vigente")
        otros = {f[0] for f in filas if f[0] not in cierto}
        mal = sorted({f[0] for f in filas if f[0] in cierto and f[1] != cierto[f[0]]})
        if otros:
            dice.append(f"{donde}, hay {len(otros)} id que no son de eventos")
        if mal and not dice:
            dice.append(f"{donde}, {len(mal)} eventos con otra identidad. El primero es {mal[0]}")
        if dice:
            return dice
    return []


def donde_esta(casos, ids):
    return [caso for caso, (_, alertas) in casos.items() if set(alertas) & ids]


def ver_casos(ctx):
    casos, dice = leer_casos(), []
    alertas = {f[0] for f in semana.las_alertas(ctx["con"], ctx["r"]["reglas"])}
    todas = [a for _, lista in casos.values() for a in lista]
    if len(todas) != len(set(todas)):
        dice.append("hay una alerta en dos casos")
    if alertas - set(todas):
        dice.append(f"faltan {len(alertas - set(todas))} alertas de las que dan las reglas como vinieron")
    if set(todas) - alertas:
        dice.append("no es una alerta de las reglas como vinieron: " + ", ".join(sorted(set(todas) - alertas)))
    for caso, (_, lista) in casos.items():
        if len({ctx["historia"].get(a) for a in lista}) > 1:
            dice.append(f"«{caso}» junta alertas de asuntos distintos. Mirá identidad, equipo y hora")
    if not dice:
        real = sorted(casos[c][0] for c in donde_esta(casos, ctx["real"]))
        ctx["avisos"].append(f"el problema real está en el lugar {real[0]} de {len(casos)}" + (
            ": lo que atendiste antes lo hizo esperar" if real[0] > 1 else ""))
        if len(real) > 1:
            ctx["avisos"].append("lo partiste en dos casos: cuentan lo mismo")
    return dice


def ver_cierres(ctx):
    casos, cierres, r, dice = leer_casos(), leer_cierres(), ctx["r"], []
    for caso, c in cierres.items():
        if caso not in casos:
            dice.append(f"«{caso}» no está en casos.csv")
        malas = [i for i in c["citas"] if i not in ctx["eventos"]]
        if malas:
            dice.append(f"«{caso}» cita eventos que no existen: {', '.join(malas)}")
    if dice:
        return dice
    reales = donde_esta(casos, ctx["real"])
    if not reales:
        return ["ningún caso de casos.csv tiene las alertas del problema real"]
    hasta = min(casos[c][0] for c in reales)
    for caso, (lugar, _) in sorted(casos.items(), key=lambda c: c[1][0]):
        if lugar <= hasta and caso not in cierres:
            dice.append(f"falta cerrar «{caso}», que está en el lugar {lugar}")
    citas = set()
    for caso in reales:
        if caso in cierres:
            c = cierres[caso]
            citas |= set(c["citas"])
            if c["salida"] != "problema real":
                dice.append(f"«{caso}» es el problema real, y lo cerraste como «{c['salida']}»")
            if c["permiso"]:
                dice.append(f"«{caso}»: {c['permiso']} no lo cubre. Compará identidad, equipo, acción, objeto, destino y horas")
            if not c["escalar"]:
                dice.append(f"«{caso}»: con el criterio de la biblioteca, se escala")
    for papel, que in (("lectura", "la lectura o exportación de los datos de socios"), ("conexión", "la conexión que salió después")):
        if citas and not citas & set(r["historias"]["real"][papel]):
            dice.append(f"se te escapó {que}: no la cita el cierre del problema real")
    parecida = {i for lista in r["historias"]["parecida"].values() for i in lista}
    for caso in donde_esta(casos, parecida):
        if caso in cierres:
            c = cierres[caso]
            if c["salida"] != "actividad permitida" or c["permiso"] != r["permiso"] or c["escalar"]:
                dice.append(f"«{caso}» tiene un permiso que lo cubre entero: va actividad permitida, con su número y sin escalar")
    for caso in cierres:
        if caso not in reales and caso not in donde_esta(casos, parecida):
            ctx["avisos"].append(f"«{caso}» no tiene respuesta guardada: comparalo con la solución")
    return dice


def corregida(ctx, ident):
    e = ctx["eventos"][ident]
    return mas(e["hora"], -ctx["relojes"][e["equipo"]][0])


def ver_linea(ctx):
    linea, dice, real = leer_linea(ctx["eventos"]), [], ctx["r"]["historias"]["real"]
    for r in linea:
        if r["hora_corregida"] != corregida(ctx, r["id"]):
            dice.append(f"{r['id']}: la hora corregida no da. Si el reloj adelanta, se resta")
    if dice:
        return dice
    for antes, r in zip(linea, linea[1:]):
        a, b = ctx["eventos"][antes["id"]]["equipo"], ctx["eventos"][r["id"]]["equipo"]
        distancia = (a_fecha(r["hora_corregida"]) - a_fecha(antes["hora_corregida"])).total_seconds()
        if distancia < 0:
            dice.append(f"{r['id']} va antes que {antes['id']}: ordená por la hora corregida")
            continue
        margen = 0 if a == b else ctx["relojes"][a][1] + ctx["relojes"][b][1]
        if (distancia <= margen) != (r["orden"] == "dudoso"):
            dice.append(f"{r['id']}, después de {antes['id']}: revisá si el orden es seguro o dudoso")
    mios = {r["id"] for r in linea}
    for papel, que in PAPELES.items():
        if papel in real and real[papel][0] not in mios:
            dice.append(f"falta {que}")
    if real["lectura"][0] not in mios or real["lectura"][-1] not in mios:
        dice.append("falta la exportación" if len(real["lectura"]) == 1 else "falta la primera o la última lectura de fichas de socios")
    return dice


def ver_preguntas(ctx):
    mias, dice = leer_preguntas(), []
    for p in ctx["r"]["preguntas"]:
        respuesta, evidencia = mias[str(p["numero"])]
        if respuesta != p["respuesta"]:
            pista = {"hueco": "el hueco quedó sin decir. Mirá si están todas las señales de esas horas",
                     "nada": "la fuente está completa ese día", "aparece": "hay un evento que lo muestra",
                     "nombre": "mirá «desde» y «hasta»"}[p["clase"]]
            dice.append(f"pregunta {p['numero']}: {pista}")
        elif p["clase"] == "aparece":
            sirven = {i for i, e in ctx["eventos"].items() if e["fuente"] == "flujos" and e["origen"] == ctx["r"]["origen"]
                      and e["objeto"] == "correo.example" and e["hora"][:13] == ctx["r"]["hueco"]["desde"][:11] + "13"}
            if not sirven & set(evidencia):
                dice.append(f"pregunta {p['numero']}: la respuesta está bien. Citá el id del evento que lo muestra")
    return dice


def ver_regla(ctx):
    mias, r, dice = apoyo.mis_reglas(), ctx["r"], []
    for regla in reglas.BUENAS:
        for _, caso, espera, salio in apoyo.probar({regla: mias[regla]}, [f for f in reglas.pruebas() if f["regla"] == regla]):
            if espera != salio:
                dice.append(f"{regla}, «{caso}»: la ficha pide {espera} y sale {salio}")
    if dice:
        return dice
    vieja = {f[:3] for f in semana.las_alertas(ctx["con"], r["reglas"])}
    buenas = {f[:3] for f in semana.las_alertas(ctx["con"], reglas.BUENAS)}
    nuevas = {f[:3] for f in semana.las_alertas(ctx["con"], mias)}
    historia = ctx["historia"]
    deben = {(historia[i], regla) for i, regla, _ in buenas}
    dan = {(historia.get(i), regla) for i, regla, _ in nuevas}
    if deben - dan:
        dice.append("sobre la semana, " + ", ".join(sorted({regla for _, regla in deben - dan})) + " todavía calla algo que su ficha pide")
    if dan - deben:
        dice.append("sobre la semana, " + ", ".join(sorted({regla for _, regla in dan - deben})) + " avisa de más")
    pruebas = apoyo.leer_pruebas()
    for regla, caso, espera, salio in apoyo.probar(reglas.BUENAS, pruebas):
        if espera != salio:
            dice.append(f"pruebas.csv, «{caso}»: esperás {espera}, y según la ficha de {regla} va {salio}")
    if not any(espera != salio for _, _, espera, salio in apoyo.probar(r["reglas"], pruebas)):
        dice.append("pruebas.csv: todos tus casos pasan también con la regla como vino. Falta el caso que muestra la falla")
    semana_como_vino = armar.Semana(r["numero"]).pruebas_a_la_vista()
    if {(f["regla"], f["caso"]) for f in semana_como_vino} - {(f["regla"], f["caso"]) for f in pruebas}:
        dice.append("pruebas.csv: sacaste casos que ya estaban. Dejalos: vigilan que el arreglo no rompa otra cosa")
    if not dice:
        ctx["avisos"].append(f"ahora también sale {', '.join(sorted(i for i, _, _ in nuevas - vieja))}")
    return dice


PARTES = {"fuentes": ver_fuentes, "unir": ver_unir, "casos": ver_casos, "cierres": ver_cierres, "linea": ver_linea,
          "preguntas": ver_preguntas}


def forma(ctx):
    """Solo mira que los archivos se puedan leer: no dice si están bien."""
    mal = 0
    con = ctx["con"]
    for nombre, leer in (("fuentes.csv", leer_fuentes), ("unir.sql", lambda: apoyo.filas(con, apoyo.leer("unir.sql"))),
                         ("casos.csv", leer_casos), ("cierres.csv", leer_cierres), ("linea.csv", lambda: leer_linea(ctx["eventos"])),
                         ("preguntas.csv", leer_preguntas), ("pruebas.csv", apoyo.leer_pruebas)):
        try:
            leer()
            print(f"se lee   {nombre}")
        except Problema as problema:
            mal += 1
            print(f"FALTA    {problema}" if nombre.split(".")[0] in str(problema) else f"FALTA    {nombre}: {problema}")
    print("Esto mira solo la forma: no dice si las respuestas están bien.")
    return 1 if mal else 0


def contexto():
    con, r = apoyo.abrir(), apoyo.la_respuesta()
    eventos = {f[0]: dict(zip(("hora", "fuente", "equipo", "origen", "objeto"), f[1:]))
               for f in con.execute("SELECT id, hora, fuente, equipo, origen, objeto FROM eventos")}
    historia = {i: h for h, papeles in r["historias"].items() for lista in papeles.values() for i in lista}
    return dict(con=con, r=r, eventos=eventos, historia=historia, real={i for i, h in historia.items() if h == "real"}, avisos=[],
                relojes={e: (a, m) for e, a, m in con.execute("SELECT equipo, adelanta, margen FROM relojes")})


def main(que):
    ctx, mal = contexto(), 0
    if que == "forma":
        return forma(ctx)
    for nombre, ver in ({"regla": ver_regla} if que == "regla" else PARTES).items():
        try:
            dice = ver(ctx)
        except Problema as problema:
            dice = [str(problema)]
        for texto in dice:
            print(f"FALTA  {nombre}: {texto}")
        if not dice:
            print(f"bien   {nombre}")
        mal += bool(dice)
        while ctx["avisos"]:
            print(f"ojo    {nombre}: {ctx['avisos'].pop(0)}")
    if mal:
        print("Todavía no. Corregí y volvé a correr.")
    elif que == "regla":
        print("La regla corregida cumple su ficha, y tus pruebas descubren la falla.")
    else:
        print("Coincide con la respuesta guardada. Las notas y los motivos no los lee ningún programa: comparalos con la solución.")
    return 1 if mal else 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "todo"))
    except Problema as problema:
        sys.exit(f"Problema: {problema}")
