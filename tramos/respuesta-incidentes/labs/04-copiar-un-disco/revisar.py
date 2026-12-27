#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/.

    python3 revisar.py ficha           la copia, los tres hashes y la ficha
    python3 revisar.py predicciones    que la tabla esté completa. No dice si acertaste
    python3 revisar.py montajes        la columna «cambio», contra las copias que montaste
    python3 revisar.py diferencias     cuántos bytes cambian en otra.img y dónde

Sin nada más, revisa las cuatro cosas. Siempre vuelve a calcular el hash del original.
"""
import re
import shutil
import sys
from datetime import datetime, timezone

from comun import COPIA, DIFERENCIAS, FICHA, MONTAJES, ORIGINAL, OTRA, TRABAJO, Aviso, distintos, exigir, journal_pendiente, leer_campos, leer_inicio, leer_montajes, sha256, si_no, simple, t

ANTES = "montajes-antes-de-mirar.csv"
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def mira(texto):
    print(f"{t('mirá', 'look')}   {texto}")


def original():
    inicio = leer_inicio()["sha256"]
    exigir(ORIGINAL, ("Sin el original no se puede seguir: empezá otra vez.", "Without the original you can't go on: start again."))
    if sha256(ORIGINAL) == inicio:
        bien(t("el original tiene el mismo hash que al empezar", "the original has the same hash as at the start"))
    else:
        falla(t("el original cambió. Eso no se arregla: anotalo, cambiale el nombre a trabajo/ y empezá otra vez", "the original changed. That can't be fixed: note it, rename trabajo/ and start again"))
    return inicio


def hora(valor):
    """Una hora con su zona, o None. Acepta «Z», «+00:00», «UTC» y un espacio en lugar de la T."""
    texto = re.sub(r"\s*(UTC|GMT|Z)$", "+00:00", valor.strip().strip("«»\"'"), flags=re.I)
    texto = re.sub(r"\s+(?=[+-]\d\d:?\d\d$)", "", texto)
    texto = re.sub(r"([+-]\d\d)(\d\d)$", r"\1:\2", texto)
    try:
        leida = datetime.fromisoformat(texto)
    except ValueError:
        return None
    return leida.astimezone(timezone.utc) if leida.tzinfo else None


def ficha():
    inicio = original()
    exigir(COPIA, ("Hacela con dd.", "Make it with dd."))
    copia = sha256(COPIA)
    if copia == inicio:
        bien(t("copia.img es igual al original", "copia.img is equal to the original"))
    else:
        falla(t("copia.img no es igual al original. Si la montaste, borrala y hacela de nuevo con dd", "copia.img is not equal to the original. If you mounted it, delete it and make it again with dd"))
    datos = leer_campos("ficha.txt", FICHA)
    for campo in FICHA:
        if not datos[campo]:
            falla(t(f"ficha: falta «{campo}»", f"record: “{campo}” is missing"))
    for campo, real in (("hash_original_antes", inicio), ("hash_copia", copia), ("hash_original_despues", sha256(ORIGINAL))):
        # Vale pegado tal como lo muestra sha256sum, con el nombre del archivo.
        anotados = re.findall(r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])", datos[campo].lower())
        if datos[campo] and anotados != [real]:
            falla(t(f"ficha: «{campo}» no es el hash que da el archivo. Son 64 letras y números, enteros", f"record: “{campo}” isn't the hash the file gives. It is 64 letters and digits, whole"))
        elif datos[campo]:
            bien(t(f"ficha: «{campo}» coincide", f"record: “{campo}” matches"))
    for campo, nombre in (("original", "original"), ("copia", "copia")):
        if datos[campo] and f"{nombre}.img" not in simple(datos[campo]):
            falla(t(f"ficha: «{campo}» tiene que nombrar el archivo {nombre}.img", f"record: “{campo}” has to name the file {nombre}.img"))
    if datos["programa"] and not re.search(r"\d", datos["programa"]):
        falla(t("ficha: en «programa» falta la versión. La da dd --version", "record: the version is missing in “programa”. dd --version gives it"))
    empezo, termino = hora(datos["hora_inicio"]), hora(datos["hora_fin"])
    for campo, leida in (("hora_inicio", empezo), ("hora_fin", termino)):
        if datos[campo] and leida is None:
            falla(t(f"ficha: «{campo}» va en UTC, como 2027-03-02T13:05:00Z", f"record: “{campo}” goes in UTC, like 2027-03-02T13:05:00Z"))
    if empezo and termino:
        if termino < empezo:
            falla(t("ficha: terminó antes de empezar", "record: it ended before it started"))
        else:
            bien(t("ficha: las horas están en orden", "record: the times are in order"))


def faltas(tabla):
    lista = []
    for copia, fila in tabla.items():
        if si_no(fila["predigo_cambio"]) is None:
            lista.append(t(f"{copia}: en «predigo_cambio» va sí o no", f"{copia}: “predigo_cambio” takes yes or no"))
        if not fila["motivo"]:
            lista.append(t(f"{copia}: falta «motivo»", f"{copia}: “motivo” is missing"))
    return lista


def predicciones():
    original()
    pendientes = faltas(leer_montajes())
    for falta in pendientes:
        falla(falta)
    if not pendientes:
        if not (TRABAJO / ANTES).exists():
            shutil.copyfile(TRABAJO / "montajes.csv", TRABAJO / ANTES)
        bien(t("las cuatro predicciones están, y quedó una copia. Si acertaste se ve al montar", "the four predictions are there, and a copy was kept. Whether you were right shows when you mount"))


def montajes():
    inicio, en_ejemplo = original(), (TRABAJO / "ejemplo.txt").exists()
    if not (TRABAJO / ANTES).exists():
        raise Aviso(t("Primero las predicciones: python3 revisar.py predicciones", "Predictions first: python3 revisar.py predicciones"))
    tabla, antes = leer_montajes(), leer_montajes(ANTES)
    for copia in MONTAJES:
        espera = copia in ("escribir", "ro")
        cambio = espera
        if not en_ejemplo:
            ruta = exigir(TRABAJO / f"{copia}.img", ("Hacela con cp a partir de copia.img y montala.", "Make it with cp from copia.img and mount it."))
            cambio = sha256(ruta) != inicio
            if espera and journal_pendiente(ruta):
                falla(t(f"{copia}: su journal sigue pendiente. O no se montó, o el dispositivo no permitía escribir", f"{copia}: its journal is still pending. Either it wasn't mounted, or the device didn't allow writing"))
                continue
            if cambio and not espera:
                mira(t(f"{copia}: cambió, y no tenía que cambiar. Mirá con qué comando la montaste y repetilo con una copia nueva", f"{copia}: it changed, and it shouldn't have. Check which command you mounted it with and repeat it with a new copy"))
        quedo, predijo = si_no(tabla[copia]["cambio"]), si_no(antes[copia]["predigo_cambio"])
        dice = t("cambia" if cambio else "no cambia", "it changes" if cambio else "it doesn't change")
        if quedo is None:
            falla(t(f"{copia}: completá «cambio» con sí o no", f"{copia}: complete “cambio” with yes or no"))
        elif quedo != cambio:
            quien = t("ejemplo/montajes.txt dice", "ejemplo/montajes.en.txt says") if en_ejemplo else t("el hash dice", "the hash says")
            falla(t(f"{copia}: pusiste «{tabla[copia]['cambio']}» y {quien} que {dice}", f"{copia}: you wrote “{tabla[copia]['cambio']}” and {quien} that {dice}"))
        elif predijo == cambio:
            bien(t(f"{copia}: {dice}. Lo habías predicho", f"{copia}: {dice}. You had predicted it"))
        else:
            mira(t(f"{copia}: {dice}. Habías predicho lo contrario: ¿qué lo explica?", f"{copia}: {dice}. You had predicted the opposite: what explains it?"))


def diferencias():
    original()
    for ruta in (COPIA, OTRA):
        exigir(ruta, ("Corré: python3 disco.py otra", "Run: python3 disco.py otra"))
    lugares, datos = distintos(COPIA, OTRA), leer_campos("diferencias.txt", DIFERENCIAS)
    if not lugares:
        raise Aviso(t("otra.img es igual a copia.img. Borrala y corré: python3 disco.py otra", "otra.img is equal to copia.img. Delete it and run: python3 disco.py otra"))
    for campo, real in (("bytes_distintos", len(lugares)), ("primera_posicion", lugares[0]), ("ultima_posicion", lugares[-1])):
        numero = re.fullmatch(r"\D*(\d+)\D*", re.sub(r"(?<=\d)[.,\s](?=\d{3}\b)", "", datos[campo]))
        if not numero:
            falla(t(f"diferencias: en «{campo}» va un número", f"differences: “{campo}” takes a number"))
        elif int(numero[1]) == real:
            bien(t(f"diferencias: «{campo}» coincide", f"differences: “{campo}” matches"))
        elif campo != "bytes_distintos" and int(numero[1]) == real - 1:
            falla(t(f"diferencias: «{campo}» quedó contada desde 0. Acá va como la muestra cmp, que cuenta desde 1", f"differences: “{campo}” is counted from 0. Here it goes as cmp shows it, which counts from 1"))
        else:
            falla(t(f"diferencias: «{campo}» no coincide con lo que da cmp -l", f"differences: “{campo}” doesn't match what cmp -l gives"))
    for campo in ("se_puede_afirmar", "no_se_puede_afirmar"):
        if datos[campo]:
            mira(t(f"diferencias: «{campo}» lo comparás vos con la solución", f"differences: you compare “{campo}” with the solution yourself"))
        else:
            falla(t(f"diferencias: falta «{campo}»", f"differences: “{campo}” is missing"))


if __name__ == "__main__":
    ordenes = {"ficha": ficha, "predicciones": predicciones, "montajes": montajes, "diferencias": diferencias}
    pedido = sys.argv[1] if len(sys.argv) > 1 else "todo"
    if len(sys.argv) > 2 or pedido != "todo" and pedido not in ordenes:
        sys.exit(__doc__)
    try:
        for orden in [ordenes[pedido]] if pedido in ordenes else [ficha, predicciones, montajes, diferencias]:
            orden()
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
    sys.exit(1 if problemas else 0)
