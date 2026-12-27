#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/.

    python3 revisar.py entradas        nombre, tamano y primer_cluster, contra los 32 bytes de cada entrada
    python3 revisar.py prediccion      clusters y ocupados. De la predicción mira solo que esté
    python3 revisar.py recuperados     compara lo que sacaste con los hashes de antes de borrar
    python3 revisar.py informe         que el informe y la bitácora estén completos. No dice si tus frases están bien
    python3 revisar.py imagen          que el original y la copia sigan iguales

Sin nada más, revisa todo.
"""
import os
import re
import sys

from comun import BITACORA, BORRADOS, COPIA, INFORME, ORIGINAL, TABLA, TRABAJO, Aviso, filas_csv, hora, leer_campos, publicado, sha256, simple, t
from leer import Imagen

TIPOS = {"hecho": "hecho", "fact": "hecho", "decision": "decision", "accion": "accion", "action": "accion", "pregunta": "pregunta", "question": "pregunta"}
PREDICCION = {"completo": "completo", "completa": "completo", "entero": "completo", "entera": "completo", "todo": "completo", "complete": "completo", "whole": "completo", "all": "completo",
              "en parte": "en parte", "parte": "en parte", "una parte": "en parte", "parcial": "en parte", "incompleto": "en parte", "in part": "en parte", "partly": "en parte", "part": "en parte",
              "partial": "en parte", "incomplete": "en parte", "nada": "nada", "ninguna": "nada", "ninguno": "nada", "nothing": "nada", "none": "nada"}
PASA = {4: "en parte", 5: "completo", 6: "nada"}
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def mira(texto):
    print(f"{t('mirá', 'look')}   {texto}")


def abrir():
    """La imagen original, que no cambia."""
    if not ORIGINAL.is_file() or sha256(ORIGINAL) != publicado():
        raise Aviso(t("trabajo/original.img falta o cambió. Corré: python3 revisar.py imagen", "trabajo/original.img is missing or changed. Run: python3 revisar.py imagen"))
    return Imagen(ORIGINAL)


def tabla():
    filas = {}
    for fila in filas_csv("archivos.csv", TABLA):
        n = re.sub(r"\D", "", fila["entrada"])
        if n not in map(str, BORRADOS) or int(n) in filas:
            raise Aviso(t(f"archivos.csv: va un renglón para cada entrada, 4, 5 y 6. Este dice «{fila['entrada']}»", f"archivos.csv: there is one line for each entry, 4, 5 and 6. This one says “{fila['entrada']}”"))
        filas[int(n)] = fila
    for n in BORRADOS:
        if n not in filas:
            raise Aviso(t(f"archivos.csv: falta el renglón de la entrada {n}", f"archivos.csv: the line for entry {n} is missing"))
    return filas


def un_numero(valor):
    """2916, 2.916, «2916 bytes» o 0x0b64. Si no es un número, None."""
    texto = simple(valor)
    if re.fullmatch(r"0x[0-9a-f]+", texto):
        return int(texto, 16)
    partes = re.fullmatch(r"(?:cluster )?(\d{1,3}(?:[., ]\d{3})+|\d+)(?: ?(?:bytes?|b))?", texto)
    return int(re.sub(r"\D", "", partes[1])) if partes else None


def lista(valor):
    """5-10, «5 a 10», «9 y 10», «9, 10» o «ninguno». Devuelve un conjunto, o None si no se entiende."""
    texto = re.sub(r"\b(el|los|clusters?|del|de|the|from)\b", " ", simple(valor))
    if re.fullmatch(r"\s*(ningun[oa]?|nada|none|no|0|-)\s*", texto):
        return set()
    texto = re.sub(r"\s*(?:-|–|\bal?\b|\bto\b|\bhasta\b)\s*", "-", texto)
    numeros = set()
    for pedazo in re.split(r"[\s,;+/&]+|\b(?:y|e|and)\b", texto):
        if not pedazo:
            continue
        partes = re.fullmatch(r"(\d{1,4})(?:-(\d{1,4}))?", pedazo)
        if not partes:
            return None
        numeros |= set(range(int(partes[1]), int(partes[2] or partes[1]) + 1))
    return numeros or None


def predicho(valor):
    """«completo», «en parte» o «nada», aunque sigan una coma y un motivo. Si no es ninguna, None."""
    return PREDICCION.get(re.split(r"[,;:.(]", simple(valor).strip("«»\"' "))[0].strip())


def si_no(valor):
    palabra = simple(valor).replace(",", " ").strip(" .").split(" ")[0]
    return True if palabra in ("si", "s", "yes", "y") else False if palabra in ("no", "n") else None


def entradas():
    lector = abrir()
    for n, fila in tabla().items():
        real, antes = lector.archivo(n), problemas
        nombre = re.sub(r"[\s.«»“”\"'`]", "", fila["nombre"]).upper()  # El punto no está en la entrada, y los espacios son relleno.
        sin_primera = real["nombre"][1:].replace(".", "")
        if not nombre:
            falla(t(f"{n}: falta el nombre", f"{n}: the name is missing"))
        elif nombre[1:] == sin_primera and nombre[0].isalnum():
            mira(t(f"{n}: la «{nombre[0]}» no está en la entrada: ahí hay un E5. ¿De dónde la sacaste? En la tabla va «_»", f"{n}: the “{nombre[0]}” isn't in the entry: there is an E5 there. Where did you get it from? The table takes “_”"))
        elif nombre not in (sin_primera, *(c + sin_primera for c in "_?*-")):
            falla(t(f"{n}: ese no es el nombre que se lee. Son 8 letras y 3 de extensión, con «_» en lugar de la primera", f"{n}: that isn't the name you can read. It is 8 letters and 3 for the extension, with “_” instead of the first one"))
        for campo, que_es, valor in (("tamano", t("los bytes 28 a 31", "bytes 28 to 31"), real["tamano"]), ("primer_cluster", t("los bytes 26 y 27", "bytes 26 and 27"), real["primero"])):
            anotado = un_numero(fila[campo])
            if anotado is None:
                falla(t(f"{n}: en {campo} va un número", f"{n}: {campo} takes a number"))
            elif anotado != valor:
                al_reves = int.from_bytes(valor.to_bytes(2, "little"), "big")
                falla(t(f"{n}: {campo} no es {anotado}. Mirá {que_es}", f"{n}: {campo} isn't {anotado}. Look at {que_es}") + (t(", y dalos vuelta: el primero es el que menos vale", ", and turn them round: the first one is worth least") if anotado == al_reves else ""))
        if problemas == antes:
            bien(t(f"{n}: tamaño y primer cluster son los de la entrada", f"{n}: size and first cluster are the ones in the entry"))


def prediccion():
    lector = abrir()
    ocupados = {c for n in lector.numeros() if not lector.archivo(n)["borrado"] for c in lector.clusters(n)}
    for n, fila in tabla().items():
        real, antes = lector.archivo(n), problemas
        suyos = set(range(real["primero"], real["primero"] - (-real["tamano"] // 512)))
        for campo, valor, pista in (("clusters", suyos, t("dividí el tamaño por 512, redondeá para arriba y contá desde el primer cluster", "divide the size by 512, round up and count from the first cluster")),
                                    ("ocupados", suyos & ocupados, t("buscá cuáles de esos usa hoy un archivo a la vista", "look for which of those a visible file uses today"))):
            anotado = lista(fila[campo])
            if anotado is None:
                falla(t(f"{n}: en {campo} van números, como 5-10, o «ninguno»", f"{n}: {campo} takes numbers, like 5-10, or “ninguno” (none)"))
            elif anotado != valor:
                if valor and anotado == {c + 31 for c in valor}:
                    pista = t("son sectores: restales 31", "those are sectors: subtract 31")
                elif campo == "clusters" and anotado == set(lector.clusters(n)):
                    pista = t("esos son los que Sleuth Kit leería hoy, y acá van los que ocupaba si estaban seguidos", "those are the ones Sleuth Kit would read today, and this takes the ones it used if they were in a row")
                falla(t(f"{n}: {campo} no da: ", f"{n}: {campo} doesn't add up: ") + pista)
        if not predicho(fila["prediccion"]):
            falla(t(f"{n}: en prediccion va completo, en parte o nada", f"{n}: prediccion takes completo (complete), en parte (in part) or nada (nothing)"))
        if problemas == antes:
            bien(t(f"{n}: clusters y ocupados. Tu predicción es «{fila['prediccion']}»", f"{n}: clusters and ocupados. Your prediction is “{fila['prediccion']}”"))


def recuperados():
    lector = abrir()
    guardados = {int(f["entrada"]): f["sha256"] for f in filas_csv("hashes-antes.csv", ["entrada", "sha256"])}
    for n, fila in tabla().items():
        nombre, antes = f"recuperado-{n}.txt", problemas
        ruta = TRABAJO / nombre
        if not ruta.is_file():
            falla(t(f"no encuentro trabajo/{nombre}", f"I can't find trabajo/{nombre}"))
            continue
        if ruta.read_bytes() != lector.contenido(n):
            falla(t(f"{nombre} no es lo que icat saca de la entrada {n}. Sacalo otra vez, y no lo guardes desde un editor", f"{nombre} isn't what icat takes out of entry {n}. Take it out again, and don't save it from an editor"))
            continue
        if os.name != "nt" and ruta.stat().st_mode & 0o111:
            falla(t(f"{nombre} se puede ejecutar. Sacale el permiso: chmod -x trabajo/{nombre}", f"{nombre} can be run. Remove the permission: chmod -x trabajo/{nombre}"))
        igual = sha256(ruta) == guardados[n]
        como = t("es el de antes de borrar", "is the one from before it was deleted") if igual else t("NO es el de antes de borrar", "is NOT the one from before it was deleted")
        anotado = si_no(fila["coincide"])
        if anotado is None:
            falla(t(f"{n}: en coincide va si o no", f"{n}: coincide (matches) takes si (yes) or no"))
        elif anotado != igual:
            falla(t(f"{n}: revisá coincide. El hash de {nombre} {como}", f"{n}: check coincide (matches). The hash of {nombre} {como}"))
        if problemas == antes:
            bien(t(f"{nombre}: su hash {como}", f"{nombre}: its hash {como}"))
        dicho = predicho(fila["prediccion"])
        if dicho and dicho != PASA[n]:
            mira(t(f"{n}: habías predicho «{fila['prediccion']}». No la cambies: escribí qué no habías visto", f"{n}: you had predicted “{fila['prediccion']}”. Don't change it: write what you hadn't seen"))


def informe():
    antes = problemas
    for campo, valor in leer_campos("informe.txt", INFORME).items():
        if len(valor.split()) < 4:
            falla(t(f"informe.txt: en {campo} va una frase entera", f"informe.txt: {campo} takes a whole sentence"))
    tipos, corregidas = {}, set()
    for i, fila in enumerate(filas_csv("bitacora.csv", BITACORA), 1):
        hecho, anotado, tipo = hora(fila["hora_hecho"]), hora(fila["hora_anotado"]), TIPOS.get(simple(fila["tipo"]))
        donde = t(f"bitácora, entrada {i}: ", f"log, entry {i}: ")
        if fila["numero"] != str(i):
            falla(donde + t(f"tiene el número «{fila['numero']}». Van 1, 2, 3…", f"it has the number “{fila['numero']}”. They go 1, 2, 3…"))
        if not hecho or not anotado:
            falla(donde + t("las horas van así, 2027-09-09T14:00:00Z", "times go like this, 2027-09-09T14:00:00Z"))
        elif anotado < hecho:
            falla(donde + t("se anotó antes de que pasara", "it was noted before it happened"))
        if not tipo:
            falla(donde + t("el tipo es hecho, decision, accion o pregunta", "the type is hecho (fact), decision, accion (action) or pregunta (question)"))
        if not fila["quien"] or not fila["que"]:
            falla(donde + t("falta quien o que", "quien (who) or que (what) is missing"))
        if tipo in ("hecho", "accion") and not fila["evidencia"]:
            falla(donde + t("falta la evidencia: dónde se puede comprobar", "evidencia is missing: where it can be checked"))
        if fila["corrige"]:
            if fila["corrige"].isdigit() and 0 < int(fila["corrige"]) < i:
                corregidas.add(int(fila["corrige"]))
            else:
                falla(donde + t("en corrige va el número de una entrada anterior", "corrige (corrects) takes the number of an earlier entry"))
        tipos[i] = tipo
    quedan = [tipo for i, tipo in tipos.items() if i not in corregidas]
    for tipo, en in (("accion", "action"), ("hecho", "fact"), ("pregunta", "question")):
        if tipo not in quedan:
            falla(t(f"bitácora: falta una entrada de tipo {tipo}", f"log: an entry of type {tipo} ({en}) is missing"))
    if problemas == antes:
        bien(t("el informe y la bitácora están completos. Si tus frases afirman de más, eso lo mirás vos con la solución", "the report and the log are complete. Whether your sentences claim too much is for you to look at with the solution"))


def imagen():
    for ruta, como in ((ORIGINAL, "python3 preparar.py"), (COPIA, "cp trabajo/original.img trabajo/copia.img")):
        if not ruta.is_file():
            raise Aviso(t(f"No encuentro trabajo/{ruta.name}. Se crea con: {como}", f"I can't find trabajo/{ruta.name}. It is created with: {como}"))
        if sha256(ruta) == publicado():
            bien(t(f"{ruta.name} tiene el hash del comienzo", f"{ruta.name} has the hash from the start"))
        else:
            falla(t(f"{ruta.name} cambió. Anotá qué corriste. La copia se hace de nuevo; si cambió el original, cambiale el nombre a trabajo/ y empezá otra vez",
                    f"{ruta.name} changed. Note what you ran. The copy is made again; if the original changed, rename trabajo/ and start again"))


PARTES = {"entradas": entradas, "prediccion": prediccion, "recuperados": recuperados, "informe": informe, "imagen": imagen}

if __name__ == "__main__":
    pedidas = sys.argv[1:] or list(PARTES)
    if any(p not in PARTES for p in pedidas):
        sys.exit(__doc__)
    for parte in pedidas:
        try:
            PARTES[parte]()
        except Aviso as aviso:
            falla(str(aviso))
    if problemas:
        sys.exit(t(f"\nHay {problemas} para arreglar.", f"\nThere are {problemas} to fix."))
    print(t("\nNo falta nada.", "\nNothing is missing.") if len(pedidas) == len(PARTES) else t("\nEsta parte está.", "\nThis part is done."))
