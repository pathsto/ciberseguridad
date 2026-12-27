#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/. Tiene los criterios: abrilo después de terminar.

    python3 revisar.py cambios       tu tabla de cambios
    python3 revisar.py equipo        el árbol reparado: prueba cada regreso y mira que siga lo legítimo
    python3 revisar.py primera       lo de arriba, más las cuatro respuestas de la primera mitad
    python3 revisar.py copias        tu tabla de copias
    python3 revisar.py base          tus decisiones y trabajo/nueva.db
    python3 revisar.py               todo, con el informe y la bitácora
"""
import re
import sqlite3
import sys
from contextlib import closing
from datetime import datetime

from base import NUEVA, abrir, contenido, leer_decisiones
from comun import TRABAJO, Aviso, filas_csv, hora, leer_campos, simple, t
from datos import (AJENA, CAMBIOS, COLUMNAS, COLUMNAS_CAMBIOS, COLUMNAS_COPIAS, COPIAS, DEBIDO, DUDOSA, INFORME, LEGITIMAS, LEGITIMOS, OPERACIONES,
                   PRODUCTOS, ROTA, VENTAS, YA_ESTAN)
from equipo import iguales, leer_arbol, regresos

TIPOS = {"hecho": "hecho", "fact": "hecho", "decision": "decision", "accion": "accion", "action": "accion", "pregunta": "pregunta", "question": "pregunta"}
VACIOS = {"", "-", "...", "…"}
ABRE_LA_TIENDA, PRIMER_REPORTE = datetime(2027, 8, 19, 12, 0), datetime(2027, 8, 23, 11, 0)
LA_ENTRADA = r"w3pn|(notebook|laptop)[- ]vieja|old (notebook|laptop)"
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


def cambios():
    antes = titulo("Cambios", "Changes")
    dichos = {ruta: set() for ruta in CAMBIOS}
    for n, fila in enumerate(filas_csv("cambios.csv", COLUMNAS_CAMBIOS), 1):
        # Va el camino desde la raíz del equipo. También sirve con trabajo/sospechoso/ adelante.
        rutas = [r for r in CAMBIOS if re.search(rf"(?:^|[\s/`,;]){re.escape(r)}(?=$|[\s`,;.])", fila["archivo"])]
        trabajos, nadie = set(re.findall(r"T-\d+", fila["trabajo"].upper().replace("T ", "T-"))), re.search(r"\b(nadie|ningun[oa]?|no figura|nobody|none|no one|no job|not listed)\b", simple(fila["trabajo"]))
        if not rutas:
            falla(t(f"renglón {n}: «{fila['archivo']}» no es un archivo que haya cambiado. Va con su camino, como /etc/hostname", f"line {n}: “{fila['archivo']}” isn't a file that changed. It goes with its path, like /etc/hostname"))
        if not trabajos and not nadie:
            falla(t(f"renglón {n}: en trabajo va su código, como T-31, o nadie", f"line {n}: job takes its code, like T-31, or nobody"))
        if simple(fila["que_cambio"]) in VACIOS or simple(fila["por_que"]) in VACIOS:
            falla(t(f"renglón {n}: falta que_cambio o por_que", f"line {n}: what_changed or why is missing"))
        for ruta in rutas:
            dichos[ruta] |= trabajos | ({None} if nadie else set())
    for ruta, debidos in CAMBIOS.items():
        if not dichos[ruta]:
            falla(t(f"/{ruta} cambió y no está en tu tabla", f"/{ruta} changed and isn't in your table"))
            continue
        for sobra in dichos[ruta] - debidos:
            falla(t(f"/{ruta}: volvé a mirar. {f'{sobra} no explica ese cambio' if sobra else 'Un trabajo de la lista sí lo explica entero'}", f"/{ruta}: look again. {f'{sobra} does not explain that change' if sobra else 'A job on the list does explain all of it'}"))
        if debidos - dichos[ruta]:
            falla(t(f"/{ruta}: hay algo más que cambió en ese archivo. Miralo renglón por renglón", f"/{ruta}: something else changed in that file. Look at it line by line"))
    if problemas == antes:
        bien(t("cada cambio está con el trabajo que lo explica, o con nadie", "each change is with the job that explains it, or with nobody"))


def equipo():
    antes = titulo("Equipo reparado", "Repaired machine")
    arbol = leer_arbol(TRABAJO / "reparado")
    for (es, en), abre in regresos(arbol):
        if abre:
            falla(t(f"{es}: {abre}", f"{en}: {abre}"))
    if problemas == antes:
        bien(t("ninguno de los cinco caminos que se probaron deja volver", "none of the five routes that were tried allows a return"))
    # Lo que tiene que quedar: la referencia, con los trabajos de la lista y sin la clave por la que entraron.
    debido = {ruta: texto for ruta, (texto, _) in DEBIDO.items()}
    debido["root/.ssh/authorized_keys"] = "\n".join(r for r in debido["root/.ssh/authorized_keys"].splitlines() if "W3PN" not in r)
    for ruta in sorted(set(arbol) | set(debido)):
        if ruta not in debido:
            if ruta in LEGITIMOS:
                falla(t(f"/{ruta}: un trabajo de la lista lo borró, y volvió", f"/{ruta}: a job on the list deleted it, and it is back"))
            else:
                falla(t(f"/{ruta}: queda un archivo que ningún trabajo explica", f"/{ruta}: there is a file left that no job explains"))
        elif ruta not in arbol:
            falla(t(f"/{ruta}: falta, y tiene que estar", f"/{ruta}: it is missing, and it has to be there"))
        elif not iguales(ruta, arbol[ruta], debido[ruta]):
            falla(t(f"/{ruta}: no es la referencia más lo que dice la lista de trabajos. Puede sobrar algo ajeno, o faltar algo legítimo", f"/{ruta}: it isn't the reference plus what the list of jobs says. Something foreign may be left over, or something legitimate missing"))
    if problemas == antes:
        bien(t("siguen los cambios legítimos, e Iván y Lucía entran", "the legitimate changes are still there, and Iván and Lucía get in"))
        print(t("       Esto mira solo lo que está en los árboles. De lo demás no dice nada", "       This looks only at what is in the trees. It says nothing about the rest"))


def palabra(campos, campo, en, espera):
    """La respuesta empieza con limpiar o con reinstalar, y sigue el motivo."""
    m = re.match(r"\W*(limpi\w*|clean\w*|re-?instal\w*)\W*(.*)", simple(campos[campo]))
    if not m:
        falla(t(f"«{campo}:» empieza con una de estas dos palabras: limpiar o reinstalar", f"“{en}:” starts with one of these two words: clean or reinstall"))
    elif not m[2]:
        falla(t(f"«{campo}:» falta el motivo", f"“{en}:” the reason is missing"))
    elif m[1].startswith("re") or espera == "limpiar":
        return "reinstalar" if m[1].startswith("re") else "limpiar"
    else:
        falla(t(f"«{campo}:» volvé a mirar qué permisos tuvo quien entró y qué dice alcance.txt", f"“{en}:” look again at what permissions the intruder had and what alcance.txt says"))
    return None


def respuestas():
    antes = titulo("Respuestas de la primera mitad", "Answers from the first half")
    campos = leer_campos("informe.txt", INFORME)
    if not re.search(LA_ENTRADA, simple(campos["entrada"])):
        falla(t("«entrada:» tiene que nombrar la clave por la que entraron, como en credenciales.csv", "“entry:” has to name the key they got in with, as in credenciales.csv"))
    dicho = simple(campos["no_se_miro"])
    # «Nada, se miró todo» no nombra lo que falta. «Nada de /usr/bin» y «ningún programa» sí.
    todo_mirado = re.match(r"\W*(nada|ningun[oa]?|nothing|none)\b( ?[^\w\s/](?! ?(ni|nor|not)\b)|$|[^.,;:]*\b(sin (mirar|revisar|comparar)|dej\w+ de (mirar|revisar)|left out|missed|unchecked)\b)", dicho)
    if todo_mirado or not re.search(
            r"/usr|/boot|/var|/tmp|binari|\bram\b|program|paquete|package|arranque|boot|kernel|nucleo|memori|memory|duen|owner|permis|sistema|system", dicho):
        falla(t("«no_se_miro:» tiene que nombrar al menos uno de los lugares que alcance.txt dice que nadie miró", "“not_looked_at:” has to name at least one of the places alcance.txt says nobody looked at"))
    palabra(campos, "radio", "radio", "reinstalar")
    if palabra(campos, "club", "club", "limpiar") == "reinstalar":
        mira(t("club: reinstalar también vale, y es más prudente. ¿Qué dato del caso permitía limpiar?", "club: reinstalling is also valid, and more cautious. Which fact in the case allowed cleaning?"))
    if problemas == antes:
        bien(t("están las cuatro. Los motivos, comparalos con la solución", "all four are there. Compare the reasons with the solution"))


def primera():
    cambios()
    equipo()
    respuestas()


def copias():
    antes = titulo("Copias", "Backups")
    filas = {}
    for fila in filas_csv("copias.csv", COLUMNAS_COPIAS):
        filas[simple(fila["copia"]).replace(".db", "")] = {c: simple(v).strip(".") for c, v in fila.items()}
    si, no = r"(si|s|x|yes|y|abre|opens)\b", r"(no|n|not|doesn'?t|does not)\b"
    for copia in COPIAS:
        fila = filas.get(copia)
        if not fila:
            falla(t(f"falta el renglón de {copia}", f"the line for {copia} is missing"))
            continue
        abre, sirve = copia != ROTA, copia == "copia-14"
        for columna, en, debido in (("abre", "opens", abre), ("sirve", "usable", sirve)):
            if not re.match(f"{si}|{no}", fila[columna]):
                falla(t(f"{copia}: en {columna} va si o no", f"{copia}: {en} takes yes or no"))
            elif bool(re.match(si, fila[columna])) != debido:
                falla(t(f"{copia}: volvé a mirar «{columna}»", f"{copia}: look again at “{en}”"))
        if abre and not re.search(r"\b(ok|si|bien|yes|fine)\b", fila["integridad"]):
            falla(t(f"{copia}: en integridad va lo que contestó integrity_check", f"{copia}: integrity takes what integrity_check answered"))
        if not abre and re.match(r"(ok|si|bien|yes|fine)\b", fila["integridad"]):
            falla(t(f"{copia}: si no abre, integrity_check no contestó", f"{copia}: if it doesn't open, integrity_check didn't answer"))
        dato, limpio = fila["dato_alterado"], r"(ningun[oa]?|nada|no|no hay|no hay ningun[oa]?|no tiene|sin alterar|none|nothing|no data|0)"
        if dato in VACIOS:
            falla(t(f"{copia}: falta dato_alterado. Si no se puede ver, escribí eso", f"{copia}: altered_data is missing. If it can't be seen, write that"))
        elif copia == ROTA and re.fullmatch(limpio, dato):
            falla(t(f"{copia}: no se pudo abrir, así que no se sabe si tenía datos alterados", f"{copia}: it couldn't be opened, so it isn't known whether it had altered data"))
        elif copia == "copia-15" and not re.search(r"\btazas?\b|\b600\b|producto 4\b|product 4\b", dato):
            falla(t(f"{copia}: hay un dato que ni la lista de precios ni el registro explican", f"{copia}: there is a value that neither the price list nor the log explains"))
        elif copia == "copia-17" and not re.search(r"remera|taza|disco|producto [145]\b|product [145]\b|\b(600|1200|1800)\b", dato):
            falla(t(f"{copia}: nombrá al menos un precio que ninguna operación legítima explique", f"{copia}: name at least one price that no legitimate operation explains"))
        elif copia == "copia-14" and re.search(r"remera|bolsa|cuaderno|taza|disco|calco", dato) and not re.match(limpio, dato):
            mira(t(f"{copia}: nombrás un producto. ¿Está bien o está alterado? Compará con la lista de precios", f"{copia}: you name a product. Is it right or altered? Compare with the price list"))
    if problemas == antes:
        bien(t("las cuatro están clasificadas", "all four are classified"))


def base():
    antes = titulo("Decisiones y base nueva", "Decisions and new database")
    for numero, (decision, por_que) in sorted({**{o[0]: (None, "") for o in OPERACIONES}, **leer_decisiones()}.items()):
        debida = "ya-esta" if numero in YA_ESTAN else "cargar" if numero in LEGITIMAS else "dudosa" if numero == DUDOSA else "no-cargar"
        if decision is None:
            falla(t(f"{numero}: la decisión es cargar, no-cargar, ya-esta o dudosa", f"{numero}: the decision is load, do-not-load, already-there or doubtful"))
        elif por_que in VACIOS:
            falla(t(f"{numero}: falta por_que", f"{numero}: why is missing"))
        elif decision == debida:
            continue
        elif numero in YA_ESTAN and decision == "no-cargar":
            mira(t(f"{numero}: no se carga. ¿Por qué? Fijate si ya está en la copia", f"{numero}: it isn't loaded. Why? See whether it is already in the backup"))
        elif numero == AJENA and decision == "dudosa":
            mira(t(f"{numero}: no se carga, y está bien. ¿Qué dice confirmaciones.csv? ¿Queda alguna duda?", f"{numero}: it isn't loaded, and that is right. What does confirmaciones.csv say? Is any doubt left?"))
        else:
            falla(t(f"{numero}: volvé a mirar la hora de la copia y confirmaciones.csv", f"{numero}: look again at the time of the backup and at confirmaciones.csv"))
    if not NUEVA.is_file():
        raise Aviso(t("Falta trabajo/nueva.db. Se crea con: python3 base.py restaurar copia-NN", "trabajo/nueva.db is missing. It is created with: python3 base.py restaurar copia-NN"))
    with closing(abrir(NUEVA)) as nueva:
        try:
            productos, ventas = contenido(nueva)
        except sqlite3.DatabaseError:
            raise Aviso(t("nueva.db no se puede leer. Volvé a restaurar.", "nueva.db can't be read. Restore again."))
    precios, debidas = {i: (n, p) for i, n, p in PRODUCTOS}, {v[0]: v[1:] for v in VENTAS}
    for numero, momento, _, tipo, producto, cantidad, precio, *nombre in OPERACIONES:
        if numero not in LEGITIMAS | YA_ESTAN:
            continue
        if tipo == "venta":
            debidas[numero] = (momento, producto, cantidad, precio)
        else:
            precios[producto] = (nombre[0] if nombre else precios[producto][0], precio)
    for i in sorted(set(precios) | set(productos)):
        if precios.get(i) != productos.get(i):
            falla(t(f"producto {i}: en nueva.db está {productos.get(i, ('sin cargar',))[-1]}, y tendría que ser {precios.get(i, ('nada',))[-1]}", f"product {i}: nueva.db has {productos.get(i, ('nothing',))[-1]}, and it should be {precios.get(i, ('nothing',))[-1]}"))
    if DUDOSA in ventas:
        falla(t(f"venta {DUDOSA}: nadie pudo confirmarla. Va en el informe, no en la base", f"sale {DUDOSA}: nobody could confirm it. It goes in the report, not in the database"))
    for i in sorted(set(debidas) ^ set(ventas) - {DUDOSA}):
        falla(t(f"venta {i}: {'falta en' if i in debidas else 'sobra en'} nueva.db", f"sale {i}: {'missing from' if i in debidas else 'should not be in'} nueva.db"))
    total = lambda filas: sum(c * p for _, _, c, p in filas.values())  # noqa: E731
    if total(ventas) != total(debidas) or any(ventas[i] != debidas[i] for i in set(ventas) & set(debidas)):
        falla(t(f"el total de ventas es {total(ventas)}, y tendría que ser {total(debidas)}", f"the sales total is {total(ventas)}, and it should be {total(debidas)}"))
    if problemas == antes:
        bien(t(f"{len(productos)} productos y {len(ventas)} ventas, por {total(ventas)}. La {DUDOSA} quedó afuera", f"{len(productos)} products and {len(ventas)} sales, for {total(ventas)}. {DUDOSA} was left out"))


def bitacora():
    """Las entradas que valen: sin las que otra corrige. Avisa lo que está mal escrito."""
    entradas, corregidas = [], set()
    for i, fila in enumerate(filas_csv("bitacora.csv", [tuple(COLUMNAS)]), 1):
        hecho, anotado = hora(fila["hora_hecho"]), hora(fila["hora_anotado"])
        fila["tipo"], fila["todo"] = TIPOS.get(simple(fila["tipo"])), simple(" ".join((fila["que"], fila["motivo"], fila["evidencia"])))
        if fila["numero"] != str(i):
            falla(t(f"bitácora: la entrada {i} tiene el número «{fila['numero']}». Van 1, 2, 3…", f"log: entry {i} has the number “{fila['numero']}”. They go 1, 2, 3…"))
        if not hecho or not anotado:
            falla(t(f"bitácora, entrada {i}: las horas van así, 2027-08-18T14:00:00Z", f"log, entry {i}: times go like this, 2027-08-18T14:00:00Z"))
        elif anotado < hecho:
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


def informe():
    antes = titulo("Bitácora", "Log")
    entradas = bitacora()
    if not any(e["tipo"] == "decision" and "marta" in simple(e["quien"]) and "instal" in e["todo"] and e["motivo"] not in VACIOS for e in entradas):
        falla(t("falta una entrada decision de Marta: reinstalar tienda, con su motivo", "a decision entry by Marta is missing: reinstall tienda, with its reason"))
    if not any(e["tipo"] == "accion" and re.search(LA_ENTRADA, e["todo"]) and e["evidencia"] not in VACIOS for e in entradas):
        falla(t("falta una entrada accion que nombre la clave por la que entraron, con su evidencia", "an accion (action) entry that names the key they got in with, with its evidence, is missing"))
    if not any(e["tipo"] in ("decision", "accion") and re.search(r"copia[- ]14|backup[- ]14", e["todo"]) for e in entradas):
        falla(t("falta una entrada decision o accion con la copia que elegiste", "a decision or accion (action) entry with the backup you chose is missing"))
    if not any(e["tipo"] == "pregunta" and str(DUDOSA) in e["todo"] for e in entradas):
        falla(t("falta una entrada pregunta con la operación que quedó dudosa, por su número", "a pregunta (question) entry with the operation left in doubt, by its number, is missing"))
    if problemas == antes:
        bien(t("están la reinstalación, la clave, la copia y la duda", "the reinstall, the key, the backup and the doubt are there"))
    antes = titulo("Informe para abrir", "Report for opening")
    campos = leer_campos("informe.txt", INFORME)
    if not re.search(rf"\b{DUDOSA}\b", campos["dudosa"]) or len(campos["dudosa"].split()) < 4:
        falla(t("«dudosa:» tiene que decir qué operación queda en duda, por su número, y qué falta para resolverla", "“doubtful:” has to say which operation is in doubt, by its number, and what is missing to settle it"))
    for es, en in INFORME[5:7]:
        if campos[es] in VACIOS:
            falla(t(f"falta «{es}:»", f"“{en}:” is missing"))
    if campos["para_abrir"] not in VACIOS and len([x for x in campos["para_abrir"].split(";") if x.strip()]) < 3:
        falla(t("«para_abrir:» lleva al menos tres condiciones, separadas con punto y coma", "“to_open:” takes at least three conditions, separated by semicolons"))
    fecha = re.search(r"\d{4}-\d\d-\d\d[T ]\d\d:\d\d(:\d\d)?Z", campos["se_vigila_hasta"])
    hasta = hora(fecha[0]) if fecha else None
    if not hasta:
        falla(t("«se_vigila_hasta:» lleva una fecha con hora, así: 2027-08-20T12:00Z", "“watch_until:” takes a date and time, like this: 2027-08-20T12:00Z"))
    elif hasta <= ABRE_LA_TIENDA:
        falla(t("«se_vigila_hasta:» tiene que ser después de abrir, el 19 de agosto a las 12:00Z", "“watch_until:” has to be after opening, on 19 August at 12:00Z"))
    elif hasta < PRIMER_REPORTE:
        mira(t("dejás de vigilar antes de que corra el reporte de los lunes. ¿Alcanza?", "you stop watching before the Monday report runs. Is that enough?"))
    if problemas == antes:
        bien(t("están la duda, las condiciones, la señal y la fecha. Si son buenas, comparalo con la solución", "the doubt, the conditions, the signal and the date are there. Whether they are good, compare with the solution"))


if __name__ == "__main__":
    partes = {"cambios": [cambios], "changes": [cambios], "equipo": [equipo], "machine": [equipo], "primera": [primera], "first": [primera], "copias": [copias], "backups": [copias],
              "base": [base], "database": [base], "": [primera, copias, base, informe]}
    if len(sys.argv) > 2 or "".join(sys.argv[1:]) not in partes:
        sys.exit(__doc__)
    try:
        for parte in partes["".join(sys.argv[1:])]:
            parte()
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
    if not problemas:
        bien(t("no falta nada", "nothing is missing"))
    sys.exit(1 if problemas else 0)
