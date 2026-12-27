#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/. Tiene las respuestas: abrilo después de terminar.

    python3 revisar.py linea        tu línea de tiempo
    python3 revisar.py ocho         las ocho afirmaciones
    python3 revisar.py busquedas    los huecos 1 a 3, con casos chicos
    python3 revisar.py casos        los casos que elegiste para probar tus búsquedas
    python3 revisar.py museo        las cinco afirmaciones del museo
    python3 revisar.py              todo
"""
import csv
import io
import json
import re
import sys

from piezas import TRABAJO, Aviso, leer_registro, simple, t
from registro import TABLAS, cargar, encontrados, llamar

MUESTRA, CONTRADICE, NO_SE = "la muestra", "la contradice", "no se puede saber"
VACIOS = {"", "-", "...", "…", "?"}
VEREDICTOS = [
    (NO_SE, r"no se (puede )?sab(e|er)|no se puede (afirmar|decir)|(it )?(can('t|not| not) be|is not|isn't|not) known|unknown|(we )?can('t|not| not) (know|tell|say)"),
    (CONTRADICE, r"(un campo )?(la |lo )?(contradice|desmiente)|contradicha|(a field )?contradicts( it)?|contradicted"),
    (MUESTRA, r"(un campo )?(la |lo )?muestra|mostrada|(a field )?shows( it)?|shown"),
]
# Afirmación: veredicto, eventos que hacen falta y campos que la deciden. El segundo grupo de eventos también vale.
OCHO = {
    1: (MUESTRA, {"r-06"}, {"useridentity", "arn", "eventname", "requestparameters", "bucketname", "bucketpolicy", "eventtime", "errorcode"}),
    2: (CONTRADICE, {"r-06"}, {"sourceipaddress"}),
    3: (NO_SE, set(), set()),
    4: (NO_SE, set(), set()),
    5: (CONTRADICE, {"r-10"}, {"errorcode", "errormessage"}),
    6: (MUESTRA, {"r-01"}, {"useridentity", "arn", "eventname", "requestparameters", "eventselectors", "dataresources", "eventtime", "errorcode"}),
    7: (NO_SE, set(), set()),
    8: (MUESTRA, {"r-11"}, {"errorcode", "errormessage", "useridentity", "accountid", "requestparameters", "eventtime"}),
}
MUSEO = {
    1: (NO_SE, set(), set()),
    2: (MUESTRA, {"m-05"}, {"useridentity", "arn", "sessioncontext", "sessionissuer", "username", "eventname", "eventtime", "requestparameters", "errorcode"}),
    3: (CONTRADICE, {"m-01"}, {"errorcode", "errormessage"}),
    4: (NO_SE, set(), set()),
    5: (NO_SE, set(), set()),
}
# Los pedidos que la línea de tiempo no puede saltear, con la franja que se nombra si falta uno.
CLAVES = {"r-01": "12-13", "r-05": "14-15", "r-10": "14-15", "r-02": "14-15", "r-06": "14-15", "r-04": "17-18", "r-14": "17-18"}
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def leer_tabla(nombre):
    """Las filas de trabajo/NOMBRE.csv, con las columnas en castellano. Acepta coma o punto y coma."""
    archivo = TRABAJO / f"{nombre}.csv"
    if not archivo.is_file():
        raise Aviso(t(f"No encuentro trabajo/{nombre}.csv. Corré: python3 registro.py preparar", f"I can't find trabajo/{nombre}.csv. Run: python3 registro.py preparar en"))
    try:
        texto = archivo.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{nombre}.csv: guardalo con codificación UTF-8.", f"{nombre}.csv: save it with UTF-8 encoding."))
    es, en, _ = TABLAS[nombre]
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or tuple(simple(c) for c in filas[0]) not in (es, en):
        raise Aviso(t(f"El primer renglón de {nombre}.csv tiene que ser: {','.join(es)}", f"The first line of {nombre}.csv has to be: {','.join(en)}"))
    for n, fila in enumerate(filas[1:], 2):
        if len(fila) > len(es) and any(c.strip() for c in fila[len(es):]):
            raise Aviso(t(f"{nombre}.csv, fila {n}: hay columnas de más. Si un texto lleva comas, va entre comillas dobles.", f"{nombre}.csv, row {n}: there are too many columns. If a text has commas, put it in double quotes."))
    return [dict(zip(es, [c.strip() for c in fila] + [""] * len(es))) for fila in filas[1:]]


def ids_en(texto):
    return {f"{letra}-{int(n):02d}" for letra, n in re.findall(r"\b([rmt])-?(\d{1,2})\b", texto.lower())}


def campos_de(evento):
    """Todos los nombres de campo de un evento, también los de adentro."""
    nombres = {"errorcode", "errormessage"}  # que falten también dice algo

    def recorrer(valor):
        if isinstance(valor, dict):
            for clave, dentro in valor.items():
                nombres.add(clave.lower())
                recorrer(dentro)
        elif isinstance(valor, list):
            for dentro in valor:
                recorrer(dentro)

    recorrer(evento)
    return nombres


def palabras(texto):
    return set(re.findall(r"[a-z]+", texto.lower()))


def nombres_de(evento):
    """Con qué se reconoce a quien pidió. En el rol compartido hace falta la sesión."""
    quien = evento["userIdentity"]
    if quien["type"] == "IAMUser":
        return (quien["userName"],)
    if quien["type"] == "AWSAccount":
        return ("anonym", "anonim", "sin cuenta", "sin identidad", "without an account", "no account")
    _, rol, sesion = quien["arn"].split("/")
    corto = sesion if rol == "mantenimiento" else rol
    return ("asistente", "agente", "assistant", "agent") if corto == "asistente-consultas" else (corto,)


def linea():
    print(t("Línea de tiempo", "Timeline"))
    eventos, antes, vistos, horas = {e["eventID"]: e for e in leer_registro("red")}, problemas, set(), []
    for n, fila in enumerate(leer_tabla("linea"), 1):
        ids = ids_en(fila["evento"])
        if len(ids) != 1 or not ids <= set(eventos):
            falla(t(f"fila {n}: en «evento» va uno solo de red/, como r-03", f"row {n}: “event” takes a single one from red/, such as r-03"))
            continue
        nombre = ids.pop()
        evento = eventos[nombre]
        vistos.add(nombre)
        horas.append(evento["eventTime"])
        hora = evento["eventTime"][11:19]
        escrita = re.search(r"\d{1,2}:\d{2}(:\d{2})?", fila["hora"])
        if not escrita or not hora.startswith(escrita.group().zfill(5 if escrita.group(1) is None else 8)):
            falla(t(f"{nombre}: la hora no es la de eventTime", f"{nombre}: the time is not the one in eventTime"))
        if not any(q in simple(fila["quien"]) for q in nombres_de(evento)):
            falla(t(f"{nombre}: en «quien» falta quién pidió. En el rol mantenimiento, es la sesión: el final del arn. En los demás, el nombre del rol", f"{nombre}: “who” doesn't say who asked. With the role mantenimiento, it is the session: the end of the arn. With the others, the role's name"))
        if evento["sourceIPAddress"] not in fila["desde"]:
            falla(t(f"{nombre}: en «desde» va la dirección de sourceIPAddress", f"{nombre}: “from” takes the address in sourceIPAddress"))
        if simple(fila["que"]) in VACIOS:
            falla(t(f"{nombre}: falta «que»", f"{nombre}: “what” is missing"))
        dicho = simple(fila["resultado"])
        rechazado = bool(re.search(r"rechaz|deneg|reject|denied|\berror\b|accessdenied", dicho))
        hecho = bool(re.search(r"\bhech[oa]\b|acept|cumpl|salio|\bdone\b|accept|\bok\b|went through|succe", dicho))
        if rechazado == hecho:
            falla(t(f"{nombre}: en «resultado» va hecho o rechazado", f"{nombre}: “result” takes done or rejected"))
        elif rechazado != ("errorCode" in evento):
            falla(t(f"{nombre}: el resultado no coincide con el evento. ¿Trae errorCode?", f"{nombre}: the result doesn't match the event. Does it have an errorCode?"))
        sirven = {"errorcode", "errormessage"} if "errorCode" in evento else campos_de(evento)
        if not palabras(fila["campo"]) & sirven:
            falla(t(f"{nombre}: en «campo» va el que muestra ese hecho, escrito como en el archivo. En un rechazo, errorCode", f"{nombre}: “field” takes the one that shows that fact, written as in the file. In a rejection, errorCode"))
    if horas != sorted(horas):
        falla(t("las filas no están ordenadas por hora", "the rows are not in time order"))
    for franja in sorted({CLAVES[c] for c in set(CLAVES) - vistos}):
        cuantos = sum(1 for c in set(CLAVES) - vistos if CLAVES[c] == franja)
        desde, hasta = franja.split("-")
        falla(t(f"entre las {desde} y las {hasta} falta: {cuantos}. Volvé a la lista de la consigna", f"between {desde}:00 and {hasta}:00, missing: {cuantos}. Go back to the list in the instructions"))
    if problemas == antes:
        bien(t(f"{len(vistos)} pedidos en orden, y no falta ninguno de los que hacían falta. «que» no lo leo: comparalo con la solución",
               f"{len(vistos)} requests in order, and none of the necessary ones is missing. I don't read “what”: compare it with the solution"))


def afirmaciones(nombre, esperadas):
    antes, filas, cambiadas = problemas, {}, []
    for fila in leer_tabla(nombre):
        numero = re.search(r"\d+", fila["afirmacion"])
        if not numero or int(numero.group()) not in esperadas or int(numero.group()) in filas:
            falla(t(f"{nombre}.csv: en «afirmacion» va un número del 1 al {len(esperadas)}, una vez cada uno", f"{nombre}.csv: “statement” takes a number from 1 to {len(esperadas)}, once each"))
            continue
        filas[int(numero.group())] = fila
    vacias = [str(n) for n in esperadas if n not in filas or simple(filas[n]["veredicto"]) in VACIOS]
    if vacias:
        falla(t(f"falta el veredicto de: {', '.join(vacias)}. Primero todas, después la revisión", f"the verdict is missing for: {', '.join(vacias)}. First all of them, then the check"))
        return
    for n, (veredicto, eventos, campos) in esperadas.items():
        fila = filas[n]
        limpio = re.split(r"[:;,(]", simple(fila["veredicto"]))[0].strip(" .«»\"'“”")
        dicho = next((v for v, forma in VEREDICTOS if re.fullmatch(f"({forma})( .*)?", limpio)), None)
        if dicho is None:
            falla(t(f"{n}: el veredicto es uno de estos tres: {MUESTRA}, {CONTRADICE}, {NO_SE}", f"{n}: the verdict is one of these three: a field shows it, a field contradicts it, can't be known"))
        elif dicho != veredicto:
            falla(t(f"{n}: el veredicto no es ese. ¿Qué campo lo decide? ¿Dice eso, o algo más chico?", f"{n}: that is not the verdict. Which field decides it? Does it say that, or something smaller?"))
        elif veredicto == NO_SE:
            if simple(fila["falta"]) in VACIOS:
                falla(t(f"{n}: el veredicto está bien. En «falta», escribí qué dato haría falta para saberlo", f"{n}: the verdict is right. In “missing”, write which data you would need to know"))
        elif not eventos <= ids_en(fila["evento"]):
            falla(t(f"{n}: el veredicto está bien, pero el evento que lo decide es otro", f"{n}: the verdict is right, but the event that decides it is another one"))
        elif not campos & palabras(fila["campo"]):
            falla(t(f"{n}: el veredicto y el evento están bien, pero ese campo no lo decide", f"{n}: the verdict and the event are right, but that field does not decide it"))
        if simple(fila["explicacion"]) not in VACIOS:
            cambiadas.append(str(n))
    if problemas == antes:
        bien(t(f"las {len(esperadas)}, con su evento y su campo. «falta» no lo leo: comparalo con la solución", f"all {len(esperadas)}, with their event and field. I don't read “missing”: compare it with the solution"))
        if cambiadas:
            print("       " + t(f"Con explicación: {', '.join(cambiadas)}", f"With an explanation: {', '.join(cambiadas)}"))


def ocho():
    print(t("Ocho afirmaciones", "Eight statements"))
    afirmaciones("ocho", OCHO)


def museo():
    print(t("El museo", "The museum"))
    afirmaciones("museo", MUSEO)


def chico(nombre, pedido=None, error=None, numero=1):
    evento = {"eventID": f"x-{numero:02d}", "eventTime": "2027-01-10T12:00:00Z", "userIdentity": {"type": "IAMUser", "arn": "arn:aws:iam::111122223333:user/ana", "userName": "ana"},
              "eventSource": ("cloudtrail" if "Trail" in nombre or "Logging" in nombre or "Selectors" in nombre else "s3") + ".amazonaws.com",
              "eventName": nombre, "sourceIPAddress": "192.0.2.1", "requestParameters": pedido}
    return {**evento, "errorCode": error, "errorMessage": error} if error else evento


def selectores(*grupos):
    return {"trailName": "x", "eventSelectors": [{"readWriteType": "All", "includeManagementEvents": True, "dataResources": [{"type": "AWS::S3::Object", "values": g}] if g else []} for g in grupos]}


def busquedas():
    print(t("Las dos búsquedas (huecos 1 a 3)", "The two searches (gaps 1 to 3)"))
    modulo, antes, caja = cargar(), problemas, {"bucketName": "caja"}
    pruebas = [
        (t("un pedido que se cumplió", "a request that went through"), chico("PutBucketPolicy", caja), True),
        (t("un pedido rechazado", "a rejected request"), chico("PutBucketPolicy", caja, "AccessDenied"), False),
        (t("un pedido con otro error", "a request with another error"), chico("PutBucketPolicy", caja, "MalformedPolicy"), False),
    ]
    for que, evento, esperado in pruebas:
        dio = llamar(modulo.salio_bien, evento)
        if dio is not esperado:
            falla(t(f"hueco 1: {que}: se esperaba {esperado} y dio {dio!r}", f"gap 1: {que}: expected {esperado} and got {dio!r}"))
    P, A, si, no = "cambios_de_politica", "registros_apagados", True, False
    lista = [
        (P, t("poner una política", "putting a policy"), chico("PutBucketPolicy", caja), si),
        (P, t("borrar una política", "deleting a policy"), chico("DeleteBucketPolicy", caja), si),
        (P, t("leer una política", "reading a policy"), chico("GetBucketPolicy", caja), no),
        (P, t("un cambio de política rechazado", "a rejected policy change"), chico("PutBucketPolicy", caja, "AccessDenied"), no),
        (P, t("un borrado que falló por otro motivo", "a deletion that failed for another reason"), chico("DeleteBucketPolicy", caja, "NoSuchBucket"), no),
        (P, t("apagar el bloqueo general, que no es una política", "turning off the general block, which is not a policy"), chico("PutAccountPublicAccessBlock", {}), no),
        (P, t("un pedido de otro servicio", "a request to another service"), chico("StopLogging", {"name": "x"}), no),
        (A, t("detener el registro", "stopping the log"), chico("StopLogging", {"name": "x"}), si),
        (A, t("borrar el registro", "deleting the log"), chico("DeleteTrail", {"name": "x"}), si),
        (A, t("dejar de anotar archivos", "no longer recording files"), chico("PutEventSelectors", selectores([])), si),
        (A, t("elegir un depósito para anotar", "choosing one bucket to record"), chico("PutEventSelectors", selectores(["arn:aws:s3:::caja/"])), no),
        (A, t("dos grupos, y uno anota archivos", "two groups, and one records files"), chico("PutEventSelectors", selectores([], ["arn:aws:s3:::caja/"])), no),
        (A, t("detenerlo, pero rechazado", "stopping it, but rejected"), chico("StopLogging", {"name": "x"}, "AccessDenied"), no),
        (A, t("dejar de anotar archivos, pero rechazado", "no longer recording files, but rejected"), chico("PutEventSelectors", selectores([]), "AccessDenied"), no),
        (A, t("mirar qué se anota", "looking at what is recorded"), chico("GetEventSelectors", {"trailName": "x"}), no),
        (A, t("volver a encenderlo", "turning it back on"), chico("StartLogging", {"name": "x"}), no),
        (A, t("un cambio de política", "a policy change"), chico("PutBucketPolicy", caja), no),
    ]
    for funcion, que, evento, esperado in lista:
        dio = bool(encontrados(modulo, funcion, [evento]))
        if dio != esperado:
            falla(f"{funcion}: {que}: " + (t("tiene que aparecer y no aparece", "has to appear and doesn't") if esperado else t("no tiene que aparecer y aparece", "must not appear and does")))
    # Todos juntos: cada búsqueda tiene que elegir los suyos entre los de las dos.
    juntos = [{**e, "eventID": f"x-{n:02d}"} for n, (_, _, e, _) in enumerate(lista)]
    tiene = {(f, json.dumps(e)): si_o_no for f, _, e, si_o_no in lista}
    for funcion in (P, A):
        esperados = [j["eventID"] for j, (_, _, e, _) in zip(juntos, lista) if tiene.get((funcion, json.dumps(e)))]
        if problemas == antes and (encontrados(modulo, funcion, juntos) != esperados or encontrados(modulo, funcion, []) != []):
            falla(t(f"{funcion}: de a uno anda, y con varios eventos juntos o con ninguno, no", f"{funcion}: it works one at a time, but not with several events together or with none"))
    if problemas == antes:
        bien(t(f"los {len(pruebas) + len(lista)} casos dan lo que tienen que dar", f"the {len(pruebas) + len(lista)} cases give what they have to give"))


def casos():
    print(t("Tus casos de prueba", "Your test cases"))
    antes, eventos, modulo = problemas, {e["eventID"]: e for e in leer_registro("red")}, cargar()
    dieron = {"politica": encontrados(modulo, "cambios_de_politica", list(eventos.values())), "apagado": encontrados(modulo, "registros_apagados", list(eventos.values()))}
    cerca = {"politica": ("BucketPolicy",), "apagado": ("EventSelectors", "StopLogging", "DeleteTrail")}
    hay, avisos, difieren = set(), [], []
    for n, fila in enumerate(leer_tabla("casos"), 1):
        escrita = simple(fila["busqueda"])
        busqueda = "politica" if re.search(r"politic|policy", escrita) else "apagado" if re.search(r"apagad|registro|switched|off|log", escrita) else None
        ids = ids_en(fila["evento"])
        previsto = simple(fila["previsto"])
        no = bool(re.fullmatch(r"no( aparece| tiene que aparecer)?|(it )?(does(n't| not)|must(n't| not)) appear|not? appears?", previsto))
        si = bool(re.fullmatch(r"si|aparece|si,? aparece|tiene que aparecer|yes|(it )?appears?|has to appear", previsto))
        if not busqueda or len(ids) != 1 or not ids <= set(eventos) or no == si:
            falla(t(f"fila {n}: van «politica» o «apagado», un evento de red/ y «aparece» o «no aparece»", f"row {n}: it takes “policy” or “switched off”, one event from red/, and “appears” or “doesn't appear”"))
            continue
        nombre = ids.pop()
        if simple(fila["porque"]) in VACIOS:
            falla(t(f"fila {n}: falta el porqué", f"row {n}: the reason is missing"))
        if si != (nombre in dieron[busqueda]):
            if simple(fila["explicacion"]) in VACIOS:
                falla(t(f"fila {n}: {nombre} dio lo contrario de lo previsto. Si está mal la función, corregila; si no, dejá lo previsto y escribí en «explicacion» qué no miraste",
                        f"row {n}: {nombre} gave the opposite of what you predicted. If the function is wrong, fix it; if not, keep the prediction and write in “explanation” what you missed"))
            difieren.append(nombre)
        hay.add((busqueda, nombre in dieron[busqueda]))
        if nombre not in dieron[busqueda]:
            avisos.append((busqueda, nombre, any(c in eventos[nombre]["eventName"] for c in cerca[busqueda])))
    for busqueda in ("politica", "apagado"):
        visible = t(busqueda, {"politica": "policy", "apagado": "switched off"}[busqueda])
        for aparece in (True, False):
            if (busqueda, aparece) not in hay:
                falla(t(f"para «{visible}» falta un caso que {'aparece' if aparece else 'no aparece'}", f"“{visible}” needs a case that {'appears' if aparece else 'does not appear'}"))
        if any(b == busqueda for b, _, _ in avisos) and not any(b == busqueda and c for b, _, c in avisos):
            print(t(f"aviso  «{visible}»: tu caso que no aparece vale, pero también lo dejaría afuera una búsqueda mal hecha. Sumá uno más parecido",
                    f"note   “{visible}”: your case that doesn't appear is valid, but a badly made search would leave it out too. Add a more similar one"))
    if problemas == antes:
        bien(t("las dos búsquedas tienen un caso de cada lado", "both searches have a case on each side"))


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    partes = {"linea": linea, "ocho": ocho, "busquedas": busquedas, "casos": casos, "museo": museo}
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] not in partes):
        sys.exit(__doc__.strip())
    try:
        for nombre, parte in partes.items():
            if len(sys.argv) == 1 or nombre == sys.argv[1]:
                parte()
    except Aviso as aviso:
        sys.exit(str(aviso))
    if problemas:
        sys.exit(t(f"Quedan {problemas} por arreglar.", f"{problemas} left to fix."))
    print(t("Listo: no falta nada.", "Done: nothing is missing.") if len(sys.argv) == 1 else t("Bien esta parte.", "This part is fine."))
