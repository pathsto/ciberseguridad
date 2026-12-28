#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/.

    python3 revisar.py prediccion    que esté completa. No dice si acertaste
    python3 revisar.py observado     tu tabla contra la de fechas.py repetir, y contra lo que predijiste
    python3 revisar.py fichas        las historias posibles, y qué fecha descarta a las otras
    python3 revisar.py bitacora      la corrección y la pregunta

Sin nada más, revisa todo. Las respuestas de las fichas están en datos.py: abrilo después de terminar.
"""
import re
import sys

from comun import COLUMNAS_BITACORA, COLUMNAS_FICHAS, COLUMNAS_OBSERVADO, COLUMNAS_PREDICCION, FECHAS, FECHAS_EN, OPERACIONES, TRABAJO, Aviso, filas_csv, hora, simple, t
from datos import ENTRADA, NO_CIERRA, POSIBLES

PALABRAS = {"ahora": "ahora", "now": "ahora", "igual": "igual", "same": "igual", "original": "igual", "la del original": "igual", "the original": "igual",
            "pedida": "pedida", "la pedida": "pedida", "given": "pedida", "otra": "otra", "other": "otra", "-": "-"}
VISTA = {"ahora": "now", "igual": "same/original", "pedida": "given", "otra": "other", "-": "-"}
NOMBRES = {"contenido": "contenido", "content": "contenido", "modificacion": "contenido", "modify": "contenido", "modification": "contenido", "mtime": "contenido", "m": "contenido",
           "metadatos": "metadatos", "metadata": "metadatos", "cambio": "metadatos", "change": "metadatos", "ctime": "metadatos", "c": "metadatos",
           "acceso": "acceso", "access": "acceso", "atime": "acceso", "a": "acceso",
           "nacimiento": "nacimiento", "birth": "nacimiento", "creacion": "nacimiento", "creation": "nacimiento", "btime": "nacimiento", "b": "nacimiento"}
TIPOS = {"hecho": "hecho", "fact": "hecho", "decision": "decision", "accion": "accion", "action": "accion", "pregunta": "pregunta", "question": "pregunta"}
VACIOS = {"", "-", "...", "…", "?"}
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def mira(texto):
    print(f"{t('mirá', 'look')}   {texto}")


def ver(palabra):
    return t("igual/original" if palabra == "igual" else palabra, VISTA[palabra])


def tabla(nombre, columnas):
    """{operación: {fecha: palabra, nota}} de una de las dos tablas."""
    filas = {}
    for fila in filas_csv(nombre, columnas):
        operacion = simple(fila["operacion"]).replace(" ", "-").replace("cp--p", "cp-p")
        if operacion not in OPERACIONES or operacion in filas:
            falla(t(f"{nombre}: «{fila['operacion']}» no es una de las diez, o está dos veces", f"{nombre}: “{fila['operacion']}” isn't one of the ten, or is there twice"))
            continue
        filas[operacion] = {"nota": fila.get("nota", "")}
        for f in FECHAS:
            palabra = PALABRAS.get(simple(fila[f]).strip("."))
            if palabra is None:
                falla(t(f"{nombre}, {operacion}, {f}: va ahora, igual, original, pedida, otra o -",
                        f"{nombre}, {operacion}, {FECHAS_EN[FECHAS.index(f)]}: it takes now, same, original, given, other or -"))
            filas[operacion][f] = palabra
    for operacion in OPERACIONES:
        if operacion not in filas:
            falla(t(f"{nombre}: falta {operacion}", f"{nombre}: {operacion} is missing"))
    return filas


def prediccion():
    antes = problemas
    tabla("prediccion.csv", COLUMNAS_PREDICCION)
    if problemas == antes:
        bien(t("la predicción está completa", "the prediction is complete"))


def observado():
    antes = problemas
    if not (TRABAJO / "repeticion.csv").is_file():
        raise Aviso(t("Falta la repetición. Corré: python3 fechas.py repetir", "The repetition is missing. Run: python3 fechas.py repetir"))
    mia, programa = tabla("observado.csv", COLUMNAS_OBSERVADO), tabla("repeticion.csv", COLUMNAS_PREDICCION)
    if problemas > antes:
        return
    for operacion in OPERACIONES:
        for f, en in zip(FECHAS, FECHAS_EN):
            vi, dio = mia[operacion][f], programa[operacion][f]
            if vi == dio:
                continue
            es_texto = f"{operacion}, {f}: anotaste «{ver(vi)}» y al repetirla dio «{ver(dio)}»"
            en_texto = f"{operacion}, {en}: you wrote “{ver(vi)}” and the repetition gave “{ver(dio)}”"
            if simple(mia[operacion]["nota"]) in VACIOS:
                falla(t(f"{es_texto}. Hacela otra vez. Si te da lo mismo, vale lo que viste: contalo en nota, con el sistema de archivos",
                        f"{en_texto}. Do it again. If you get the same, what you saw counts: tell it in nota (note), with the file system"))
            else:
                mira(t(f"{es_texto}. Queda tu nota. ¿Qué lo explicaría?", f"{en_texto}. Your note stays. What would explain it?"))
    if problemas == antes:
        bien(t("tu tabla coincide con la repetición, o tiene una nota donde no", "your table matches the repetition, or has a note where it doesn't"))
    dije = tabla("prediccion.csv", COLUMNAS_PREDICCION)
    distintas = [f"{o} ({t(f, FECHAS_EN[FECHAS.index(f)])})" for o in OPERACIONES if o in dije for f in FECHAS if dije[o][f] and dije[o][f] != mia[o][f]]
    if distintas:
        mira(t("predijiste otra cosa en: ", "you predicted something else in: ") + ", ".join(distintas))
        print(t("       No hay que corregir la predicción. Escribí qué regla te faltaba", "       Don't correct the prediction. Write which rule you were missing"))


def descartes(texto):
    """{historia: {fechas}} de «3 nacimiento; 4 contenido». Lo que no sea una fecha queda como está."""
    partes = re.split(r"(?<!\d)([1-4])(?!\d)", simple(texto))
    dichos = {}
    for n, resto in zip(partes[1::2], partes[2::2]):
        palabras = [p for p in re.findall(r"[a-z]+", resto) if p not in ("y", "e", "and", "o", "or", "la", "el", "de", "los", "su", "its", "of", "fecha", "the", "date", "por", "by", "historia", "story", "no", "cierra")]
        dichos.setdefault(int(n), set()).update(NOMBRES.get(p, p) for p in palabras)
    return dichos


def fichas():
    antes = problemas
    vistas = {}
    for fila in filas_csv("fichas.csv", COLUMNAS_FICHAS):
        numero = re.sub(r"\D", "", fila["ficha"])
        if not numero or int(numero) not in POSIBLES or int(numero) in vistas:
            falla(t(f"fichas.csv: «{fila['ficha']}» no es una ficha, o está dos veces", f"fichas.csv: “{fila['ficha']}” isn't a card, or is there twice"))
            continue
        vistas[int(numero)] = fila
    for n, posibles in POSIBLES.items():
        fila = vistas.get(n)
        if not fila or fila["posibles"] in VACIOS:
            falla(t(f"ficha {n}: falta completarla", f"card {n}: still to complete"))
            continue
        dichas = {int(x) for x in re.findall(r"\d+", fila["posibles"])}
        if dichas != posibles:
            sobran, faltan = dichas - posibles, posibles - dichas
            if sobran:
                falla(t(f"ficha {n}: hay una historia marcada como posible que no deja esas cuatro fechas. Revisalas de a una", f"card {n}: a story marked as possible doesn't leave those four dates. Check them one by one"))
            if faltan:
                falla(t(f"ficha {n}: descartaste una historia que sí puede dejar esas cuatro fechas", f"card {n}: you ruled out a story that can leave those four dates"))
            continue
        hallados = descartes(fila["descartadas"])
        for historia, fechas in NO_CIERRA[n].items():
            dicho = hallados.get(historia, set())
            if not dicho:
                falla(t(f"ficha {n}: falta decir qué fecha descarta a la historia {historia}, así: {historia} contenido", f"card {n}: say which date rules out story {historia}, like this: {historia} content"))
            elif dicho - set(FECHAS):
                falla(t(f"ficha {n}, historia {historia}: van solo nombres de fechas: {', '.join(FECHAS)}", f"card {n}, story {historia}: it takes only names of dates: {', '.join(FECHAS_EN)}"))
            elif not dicho <= fechas:
                falla(t(f"ficha {n}, historia {historia}: esa fecha sí puede cerrar. ¿Cuál no?", f"card {n}, story {historia}: that date can fit. Which one doesn't?"))
        for sobra in set(hallados) - set(NO_CIERRA[n]):
            falla(t(f"ficha {n}: la historia {sobra} está como posible y como descartada", f"card {n}: story {sobra} is both possible and ruled out"))
        if len(fila["otro_dato"].split()) < 3:
            falla(t(f"ficha {n}: en otro_dato va qué mirarías para separar las posibles", f"card {n}: otro_dato (other data) takes what you would look at to tell the possible ones apart"))
    if problemas == antes:
        bien(t("las seis fichas tienen sus historias, y cada descarte, su fecha", "the six cards have their stories, and each one ruled out, its date"))
        mira(t("otro_dato lo comparás vos con la solución. Tiene que dar distinto según la historia", "you compare otro_dato (other data) with the solution yourself. It has to come out differently depending on the story"))


def bitacora():
    antes = problemas
    corrige = pregunta = False
    filas = filas_csv("bitacora.csv", COLUMNAS_BITACORA)
    primera = filas[0] if filas else {}
    if primera.get("numero") != "1" or simple(primera["que"]) not in {simple(e.split(",")[5]) for e in ENTRADA} or hora(primera["hora_hecho"]) != hora("2027-10-05T16:30:12Z") or hora(primera["hora_anotado"]) != hora("2027-10-06T12:20:00Z") \
            or primera["corrige"] or [simple(primera[c]) for c in ("quien", "tipo", "motivo", "evidencia")] not in [[simple(e.split(",")[i]) for i in (3, 4, 6, 7)] for e in ENTRADA]:
        falla(t("bitácora: la entrada 1 queda como estaba. Se corrige con otra", "log: entry 1 stays as it was. It is corrected with another one"))
    for i, fila in enumerate(filas, 1):
        hecho, anotado, tipo = hora(fila["hora_hecho"]), hora(fila["hora_anotado"]), TIPOS.get(simple(fila["tipo"]))
        if fila["numero"] != str(i):
            falla(t(f"bitácora: la entrada {i} tiene el número «{fila['numero']}». Van 1, 2, 3…", f"log: entry {i} has the number “{fila['numero']}”. They go 1, 2, 3…"))
        if not hecho or not anotado:
            falla(t(f"bitácora, entrada {i}: las horas van así, 2027-10-06T12:40:00Z", f"log, entry {i}: times go like this, 2027-10-06T12:40:00Z"))
        elif anotado < hecho:
            falla(t(f"bitácora, entrada {i}: se anotó antes de que pasara", f"log, entry {i}: it was noted before it happened"))
        if not tipo:
            falla(t(f"bitácora, entrada {i}: el tipo es hecho, decision, accion o pregunta", f"log, entry {i}: the type is hecho (fact), decision, accion (action) or pregunta (question)"))
        if not fila["quien"] or simple(fila["que"]) in VACIOS:
            falla(t(f"bitácora, entrada {i}: falta quien o que", f"log, entry {i}: quien (who) or que (what) is missing"))
        if fila["corrige"] and not (fila["corrige"].isdigit() and 0 < int(fila["corrige"]) < i):
            falla(t(f"bitácora, entrada {i}: en corrige va el número de una entrada anterior", f"log, entry {i}: corrige (corrects) takes the number of an earlier entry"))
        if i > 1 and tipo == "hecho" and fila["corrige"] == "1":
            corrige = True
            if simple(fila["evidencia"]) in VACIOS:
                falla(t(f"bitácora, entrada {i}: falta la evidencia", f"log, entry {i}: the evidence is missing"))
        pregunta = pregunta or i > 1 and tipo == "pregunta"
    if not corrige:
        falla(t("bitácora: falta una entrada hecho con un 1 en corrige", "log: a hecho (fact) entry with a 1 in corrige (corrects) is missing"))
    if not pregunta:
        falla(t("bitácora: falta una entrada pregunta", "log: a pregunta (question) entry is missing"))
    if problemas == antes:
        bien(t("la entrada 1 sigue ahí, corregida, y queda una pregunta abierta", "entry 1 is still there, corrected, and a question stays open"))
        mira(t("¿tu corrección dice solo lo que muestra el disco? Comparala con la solución", "does your correction say only what the disk shows? Compare it with the solution"))


if __name__ == "__main__":
    ordenes = {"prediccion": prediccion, "observado": observado, "fichas": fichas, "bitacora": bitacora}
    pedido = sys.argv[1] if len(sys.argv) > 1 else "todo"
    if len(sys.argv) > 2 or pedido != "todo" and pedido not in ordenes:
        sys.exit(__doc__)
    try:
        for orden in [ordenes[pedido]] if pedido in ordenes else ordenes.values():
            orden()
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
    sys.exit(1 if problemas else 0)
