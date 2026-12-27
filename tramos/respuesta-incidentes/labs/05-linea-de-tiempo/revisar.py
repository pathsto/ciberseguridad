#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/.

    python3 revisar.py linea        los diez renglones: busca cada cita en la imagen, y mira las horas y el orden
    python3 revisar.py archivo      el archivo que sacaste y su ficha
    python3 revisar.py preguntas    que las cinco respuestas estén completas. No dice si acertaste
    python3 revisar.py imagen       que el original y la copia sigan iguales

Sin nada más, revisa todo. No tiene las respuestas: lo que deducís lo comparás vos con la solución.
"""
import hashlib
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from fnmatch import fnmatchcase

from comun import COPIA, DE_FECHAS, HISTORIAL, ORIGINAL, REGISTROS, RENGLONES, TRABAJO, FICHA, Aviso, leer_campos, leer_linea, leer_preguntas, sha256, sha_publicado, si_no, simple, t, texto_de
from leer import Imagen

LOCAL = timezone(timedelta(hours=-3))  # La hora de Buenos Aires, que es a donde apunta /etc/localtime en la imagen.
FECHAS = {"fecha", "fechas", "date", "dates", "mactime", "fls", "cronologia", "cronologia.csv", "fechas.txt"}
NOMBRES = {"m": ("contenido", "content"), "a": ("acceso", "access"), "c": ("metadatos", "metadata"), "b": ("creación", "creation")}
# El archivo que nadie reconoce, sin escribir su nombre acá.
ESPERADO = "8ef77308"
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def mira(texto):
    print(f"{t('mirá', 'look')}   {texto}")


def imagen():
    publicado = sha_publicado()
    for ruta, como in ((ORIGINAL, "python3 preparar.py"), (COPIA, "cp trabajo/original.img trabajo/copia.img")):
        if not ruta.is_file():
            raise Aviso(t(f"No encuentro trabajo/{ruta.name}. Se crea con: {como}", f"I can't find trabajo/{ruta.name}. It is created with: {como}"))
        if sha256(ruta) == publicado:
            bien(t(f"{ruta.name} tiene el hash del comienzo", f"{ruta.name} has the hash from the start"))
        else:
            falla(t(f"{ruta.name} cambió. Anotá qué corriste. La copia se hace de nuevo; si cambió el original, cambiale el nombre a trabajo/ y empezá otra vez",
                    f"{ruta.name} changed. Note what you ran. The copy is made again; if the original changed, rename trabajo/ and start again"))


def abrir():
    """{ruta: inodo} y la imagen. Se busca en el original, que no cambia."""
    if not ORIGINAL.is_file() or sha256(ORIGINAL) != sha_publicado():
        raise Aviso(t("trabajo/original.img falta o cambió. Corré: python3 revisar.py imagen", "trabajo/original.img is missing or changed. Run: python3 revisar.py imagen"))
    lector = Imagen(ORIGINAL)
    return lector, {ruta: (n, tipo) for ruta, n, tipo in lector.recorrer()}


# --- Horas

def hora(valor):
    """(hora con su huso, precisión en segundos), o None. Acepta «Z», «UTC», «+00:00» y un espacio en lugar de la T."""
    texto = re.sub(r"\s*(UTC|GMT|Z)$", "+00:00", valor.strip().strip("«»“”\"'"), flags=re.I)
    m = re.fullmatch(r"(\d{4}-\d\d-\d\d)[T ]+(\d\d:\d\d)(:\d\d)?([.,]\d+)?\s*([+-]\d\d:?\d\d)?", texto, re.I)
    if not m:
        return None
    try:
        leida = datetime.strptime(f"{m[1]} {m[2]}{m[3] or ':00'}", "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None
    huso = m[5] and m[5].replace(":", "")
    if huso:
        corre = timedelta(hours=int(huso[1:3]), minutes=int(huso[3:]))
        leida = leida.replace(tzinfo=timezone(-corre if huso[0] == "-" else corre))
    return leida, 1 if m[3] else 60


def sin_hora(valor):
    """Vale «sin hora» y también un intervalo, «entre … y …»: es una deducción, y la hora no está en la cita."""
    texto = simple(valor)
    if texto.startswith(("sin hora", "no time", "without time", "no hour")):
        return True
    m = re.fullmatch(r"(?:entre|between)\s+(.+?)\s+(?:y|and)\s+(.+)", valor.strip(), re.I)
    if not m:
        return False
    extremos = [hora(m[1]), hora(m[2])]
    return all(e and e[0].utcoffset() == timedelta(0) for e in extremos) and extremos[0][0] <= extremos[1][0]


def coincide(anotada, real, precision=1):
    """Iguales al segundo, o al minuto si alguna de las dos no trae segundos."""
    (a, pa), p = anotada, max(anotada[1], precision)
    return a.astimezone(timezone.utc).timestamp() // p == real.astimezone(timezone.utc).timestamp() // p


# --- Citas

def limpiar(texto):
    return " ".join(re.sub(r"[«»“”`]", '"', texto).split())


def buscar(texto, rutas):
    """Las rutas de la imagen que nombra un texto: enteras, con «*» o solo el nombre del archivo si hay uno solo así."""
    halladas = []
    for pedazo in re.split(r"[\s,;()«»“”\"'`|]+", texto):
        pedazo = pedazo.rstrip(".:/") if len(pedazo) > 1 else pedazo
        if not re.search(r"[A-Za-z]", pedazo):
            continue
        if "*" in pedazo:
            iguales = [r for r in rutas if fnmatchcase(r, pedazo) or fnmatchcase(r.rsplit("/", 1)[1], pedazo)]
        elif pedazo in rutas or "/" + pedazo in rutas:
            iguales = [pedazo if pedazo in rutas else "/" + pedazo]
        else:
            iguales = [r for r in rutas if r.endswith("/" + pedazo.split("trabajo/")[-1])]
            iguales = iguales if len(iguales) == 1 else []
        halladas += [r for r in iguales if r not in halladas]
    return halladas


def revisar_fechas(n, fila, lector, rutas):
    """La hora tiene que ser una de las cuatro fechas de un archivo citado."""
    citados = buscar(fila["cita"], rutas) or buscar(fila["fuente"], rutas)
    if not citados:
        return falla(t(f"{n}: en «cita» va la ruta del archivo, como sale en la línea de tiempo", f"{n}: “cita” takes the path of the file, as it appears in the timeline"))
    anotada = hora(fila["hora"])
    if anotada is None:
        return falla(t(f"{n}: una fecha de un archivo sí tiene hora. Copiala de la línea de tiempo", f"{n}: a file's date does have a time. Copy it from the timeline"))
    letras_citadas = re.search(r"(?<![\w.])(?=[.macb]*[macb])[m.][a.][c.][b.](?![\w.])", fila["cita"])
    for ruta in citados:
        datos = lector.inodo(rutas[ruta][0])
        letras = "".join(l for l in "macb" if coincide(anotada, datetime.fromtimestamp(datos[l], timezone.utc)))
        if not letras:
            continue
        if letras_citadas and letras_citadas[0].replace(".", "") != letras:
            return falla(t(f"{n}: a esa hora las letras de {ruta} no son «{letras_citadas[0]}»", f"{n}: at that time the letters for {ruta} aren't “{letras_citadas[0]}”"))
        bien(t(f"{n}: es la fecha de {', '.join(NOMBRES[l][0] for l in letras)} de {ruta}", f"{n}: it is the {', '.join(NOMBRES[l][1] for l in letras)} date of {ruta}"))
        if "b" not in letras and "c" not in letras and anotada[0].timestamp() < datos["b"]:
            mira(t(f"{n}: esa fecha es anterior a la creación del archivo en este disco. ¿Puede ser la hora del hecho?", f"{n}: that date is earlier than the file's creation on this disk. Can it be the time of the event?"))
        return None
    return falla(t(f"{n}: ninguna fecha de {citados[0]} es {fila['hora']}", f"{n}: no date of {citados[0]} is {fila['hora']}"))


def revisar_texto(n, fila, ruta, lector, rutas):
    """La cita tiene que estar en un renglón de ese archivo, y la hora tiene que ser la de ese renglón."""
    if rutas[ruta][1] != "r":
        return falla(t(f"{n}: {ruta} no es un archivo de texto. Si citás su fecha, en «fuente» va fechas", f"{n}: {ruta} isn't a text file. If you cite its date, “fuente” takes fechas"))
    partes = [p for p in (limpiar(p).strip('" ') for p in re.split(r"…|\.\.\.|\[…\]", fila["cita"])) if p]
    if sum(map(len, partes)) < 6:
        return falla(t(f"{n}: la cita es muy corta. Copiá un pedazo del renglón que se pueda encontrar", f"{n}: the quote is too short. Copy a piece of the line that can be found"))
    patron = re.compile(".*".join(map(re.escape, partes)))
    hallados = [r for r in lector.contenido(rutas[ruta][0]).decode("utf-8", "replace").splitlines() if patron.search(limpiar(r))]
    if not hallados:
        return falla(t(f"{n}: no encontré esa cita en {ruta}. Tiene que estar igual, en un solo renglón", f"{n}: I didn't find that quote in {ruta}. It has to be the same, on a single line"))
    horas = [h for h in (hora(" ".join(r.split()[:2]) if r[10:11] == " " else r.split()[0]) for r in hallados if r.split()) if h]
    if not horas:
        if sin_hora(fila["hora"]):
            return bien(t(f"{n}: la cita está en {ruta}, que no guarda la hora de cada renglón", f"{n}: the quote is in {ruta}, which doesn't keep the time of each line"))
        return falla(t(f"{n}: {ruta} no dice la hora de ese renglón. En «hora» va: sin hora. Si citás la fecha del archivo, en «fuente» va fechas",
                       f"{n}: {ruta} doesn't give the time of that line. “hora” takes: sin hora (no time). If you cite the file's date, “fuente” takes fechas"))
    anotada = hora(fila["hora"])
    if anotada is None:
        return falla(t(f"{n}: ese renglón de {ruta} tiene hora. Va en UTC, como 2027-03-02T13:05:00Z", f"{n}: that line of {ruta} has a time. It goes in UTC, like 2027-03-02T13:05:00Z"))
    reales = [(h if h.tzinfo else h.replace(tzinfo=LOCAL), p) for h, p in horas]
    if any(coincide(anotada, h, p) for h, p in reales):
        return bien(t(f"{n}: la cita está en {ruta}, y la hora es la de ese renglón", f"{n}: the quote is in {ruta}, and the time is the one on that line"))
    if any(coincide(anotada, h.replace(tzinfo=timezone.utc), p) for h, p in reales):
        return falla(t(f"{n}: copiaste la hora local como si fuera UTC. ¿Qué hora era en UTC?", f"{n}: you copied the local time as if it were UTC. What time was it in UTC?"))
    return falla(t(f"{n}: esa no es la hora de ese renglón de {ruta}", f"{n}: that isn't the time on that line of {ruta}"))


def linea():
    lector, rutas = abrir()
    filas = leer_linea()
    if len(filas) != RENGLONES:
        falla(t(f"hay {len(filas)} renglones completos y tienen que ser {RENGLONES}", f"there are {len(filas)} completed lines and there must be {RENGLONES}"))
    usados, anterior = [], None
    for fila in filas:
        n = fila["numero"]
        vacias = [c for c, v in fila.items() if not v]
        if vacias:
            falla(t(f"{n}: falta completar {', '.join(vacias)}", f"{n}: still to complete: {', '.join(vacias)}"))
            continue
        anotada = hora(fila["hora"])
        if anotada is None and not sin_hora(fila["hora"]):
            falla(t(f"{n}: la hora va en UTC, como 2027-03-02T13:05:00Z. Si la fuente no la dice, va: sin hora", f"{n}: the time goes in UTC, like 2027-03-02T13:05:00Z. If the source doesn't give it: sin hora (no time)"))
            continue
        if anotada and anotada[0].tzinfo is None:
            falla(t(f"{n}: falta decir que la hora es UTC. Termina en Z", f"{n}: it has to say that the time is UTC. It ends in Z"))
            continue
        if anotada and anotada[0].utcoffset() != timedelta(0):
            falla(t(f"{n}: la hora está en otro huso. Pasala a UTC", f"{n}: the time is in another time zone. Turn it into UTC"))
            continue
        if anotada:
            if anterior and anotada[0] < anterior[1]:
                falla(t(f"{n}: es anterior al renglón {anterior[0]}. Van por hora", f"{n}: it is earlier than line {anterior[0]}. They go by time"))
            anterior = (n, anotada[0])
        if FECHAS & set(re.split(r"[\s,;()/]+", simple(fila["fuente"]))):
            usados.append("fechas")
            revisar_fechas(n, fila, lector, rutas)
            continue
        fuentes = buscar(fila["fuente"], rutas)
        if len(fuentes) != 1:
            falla(t(f"{n}: en «fuente» va fechas, o la ruta de un solo archivo de la imagen, como /var/log/auth.log", f"{n}: “fuente” takes fechas (dates), or the path of a single file in the image, like /var/log/auth.log"))
            continue
        usados.append(fuentes[0])
        revisar_texto(n, fila, fuentes[0], lector, rutas)
    for ruta in (*REGISTROS, HISTORIAL):
        if ruta not in usados:
            falla(t(f"ningún renglón usa {ruta}", f"no line uses {ruta}"))
    if usados.count("fechas") < DE_FECHAS:
        falla(t(f"hay {usados.count('fechas')} renglones con fechas de archivos y tienen que ser {DE_FECHAS} o más", f"there are {usados.count('fechas')} lines with file dates and there must be {DE_FECHAS} or more"))
    mira(t("lo que se deduce y lo que falta lo comparás vos con la solución", "you compare what is deduced and what is missing with the solution yourself"))


def archivo():
    lector, rutas = abrir()
    ficha = leer_campos(texto_de("ficha.txt").splitlines(), FICHA, "ficha.txt")
    vacios = [c for c, v in ficha.items() if not v]
    for campo in vacios:
        falla(t(f"ficha: falta «{campo}»", f"record: “{campo}” is missing"))
    hallada = buscar(ficha["ruta"], rutas)
    if len(hallada) != 1 or rutas[hallada[0]][1] != "r":
        if ficha["ruta"]:
            falla(t("ficha: en «ruta» va la de un archivo de la imagen", "record: “ruta” takes the path of a file in the image"))
        return
    ruta = hallada[0]
    inodo, contenido = rutas[ruta][0], lector.contenido(rutas[ruta][0])
    real = hashlib.sha256(contenido).hexdigest()
    if ficha["inodo"]:
        if re.findall(r"\d+", ficha["inodo"]) == [str(inodo)]:
            bien(t(f"ficha: {inodo} es el inodo de {ruta}", f"record: {inodo} is the inode of {ruta}"))
        else:
            falla(t(f"ficha: ese no es el inodo de {ruta}. Está en la columna Meta de la línea de tiempo", f"record: that isn't the inode of {ruta}. It is in the Meta column of the timeline"))
    if ficha["sha256"]:
        # Vale pegado tal como lo muestra sha256sum, con el nombre del archivo.
        if re.findall(r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])", ficha["sha256"].lower()) == [real]:
            bien(t("ficha: el hash es el del archivo que está en la imagen", "record: the hash is that of the file in the image"))
        else:
            falla(t("ficha: el hash no es el del archivo que está en la imagen. Son 64 letras y números", "record: the hash isn't that of the file in the image. It is 64 letters and digits"))
    if ficha["guardado_en"]:
        nombre = ficha["guardado_en"].strip("`\"'«»").replace("\\", "/").rsplit("/", 1)[-1]
        sacado = TRABAJO / nombre
        if not sacado.is_file():
            falla(t(f"no encuentro trabajo/{nombre}", f"I can't find trabajo/{nombre}"))
        elif sacado.read_bytes() != contenido:
            falla(t(f"trabajo/{nombre} no es igual al archivo de la imagen. Sacalo otra vez", f"trabajo/{nombre} isn't the same as the file in the image. Take it out again"))
        else:
            bien(t(f"trabajo/{nombre} es igual al archivo de la imagen", f"trabajo/{nombre} is the same as the file in the image"))
            if os.name == "posix" and sacado.stat().st_mode & 0o111:
                falla(t(f"trabajo/{nombre} se puede ejecutar. Sacale el permiso: chmod -x trabajo/{nombre}", f"trabajo/{nombre} can be executed. Take that permission away: chmod -x trabajo/{nombre}"))
    if not hashlib.sha256(ruta.encode()).hexdigest().startswith(ESPERADO):
        mira(t("no es el archivo de la solución. ¿Qué lo hace sospechoso, y qué otro tiene fechas que no cierran entre sí?", "it isn't the file in the solution. What makes it suspicious, and which other one has dates that don't fit together?"))


def preguntas():
    numeros = {f["numero"] for f in leer_linea()}
    no_se_puede = 0
    for n, datos in leer_preguntas().items():
        puede = si_no(datos["se_puede"])
        if datos["se_puede"] and puede is None:
            falla(t(f"pregunta {n}: «se_puede» empieza con sí o no", f"question {n}: “se_puede” starts with yes or no"))
            continue
        faltan = [c for c in ("se_puede", "respuesta", "haria_falta" if puede is False else "renglones") if not datos[c]]
        if faltan:
            falla(t(f"pregunta {n}: falta completar {', '.join(faltan)}", f"question {n}: still to complete: {', '.join(faltan)}"))
            continue
        no_se_puede += not puede
        citados = re.findall(r"\d+", datos["renglones"])
        ajenos = [c for c in citados if c not in numeros]
        if ajenos or puede and not citados:
            falla(t(f"pregunta {n}: en «renglones» van números de tu linea.csv", f"question {n}: “renglones” takes line numbers from your linea.csv"))
        else:
            bien(t(f"pregunta {n}: está completa", f"question {n}: it is complete"))
    if no_se_puede == 0:
        falla(t("una de las cinco no se puede contestar con este disco. Buscá cuál y anotá qué haría falta", "one of the five can't be answered with this disk. Find which one and note what would be needed"))
    elif no_se_puede > 1:
        mira(t(f"pusiste que {no_se_puede} no se pueden contestar, y es una sola. Releé qué pide cada pregunta: «pudo» no pide certeza", f"you wrote that {no_se_puede} can't be answered, and it is only one. Read again what each question asks: “could” doesn't ask for certainty"))
    mira(t("las respuestas las comparás vos con la solución", "you compare the answers with the solution yourself"))


if __name__ == "__main__":
    ordenes = {"linea": linea, "archivo": archivo, "preguntas": preguntas, "imagen": imagen}
    pedido = sys.argv[1] if len(sys.argv) > 1 else "todo"
    if len(sys.argv) > 2 or pedido != "todo" and pedido not in ordenes:
        sys.exit(__doc__)
    try:
        for orden in [ordenes[pedido]] if pedido in ordenes else ordenes.values():
            orden()
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
    sys.exit(1 if problemas else 0)
