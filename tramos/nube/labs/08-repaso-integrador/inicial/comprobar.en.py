#!/usr/bin/env python3
"""Compares a cloud with what was decided. It only looks: it changes no file.

    python3 trabajo/comprobar.py practica
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from piezas import (NO_SE, PERMITIDO, Aviso, Caso, NoPude, de_afuera, decidir, entra,
                    lecturas_elegidas, mostrar, t)

# Each function looks at one area and returns a list of rows. A row is three things:
# (what was looked at, what was expected, what was observed). If something couldn't be looked at,
# what was observed is NoPude("why"): "I couldn't". The names stay in Spanish, as in the JSON files.


def almacenamiento(caso):
    """Solved. The general block and, for each file, who from outside it reaches."""
    decidido = caso.decidido["almacenamiento"]
    filas = [("bloqueo", decidido["bloqueo"], caso.bloqueo())]
    for archivo, esperado in decidido["archivos"].items():
        filas.append((archivo, esperado, de_afuera(caso, archivo)))
    return filas


def accesos(caso):
    """Gap 1. For each request in the table, whether today it is allowed or rejected."""
    filas = []
    for pedido in caso.decidido["accesos"]:
        que = f"{pedido['quien']} {pedido['accion']} {pedido['recurso']}"
        resultado, linea = decidir(caso, pedido)
        # resultado is one of the four from class 2. Decide what goes in observado:
        # "permitido" (allowed), "rechazado" (rejected) or NoPude(linea).
        raise NotImplementedError("gap 1")
        filas.append((que, pedido["espero"], observado))
    return filas


def credenciales(caso):
    """Gap 2. Who receives each credential and how long it lasts. Also, those nobody decided on."""
    decididas = caso.decidido["credenciales"]
    observadas = caso.leer("credenciales.json")
    filas = []
    # Both are dictionaries: for each identity, its fields. Two loops are needed.
    raise NotImplementedError("gap 2")
    return filas


def tokens(caso):
    """Solved. Which outside tokens receive the credential of the role that publishes."""
    condicion = caso.leer("credenciales.json")["role/publicador"]["condicion"]
    filas = []
    for token in caso.decidido["tokens"]:
        observado = "entra" if entra(condicion, token["datos"]) else "no entra"
        filas.append((token["token"], token["espero"], observado))
    return filas


def contenedor(caso):
    """Gap 3. Each container option that has a row in decidido.json."""
    config = caso.contenedor()
    filas = []
    raise NotImplementedError("gap 3")
    return filas


def registro(caso):
    """Gap 4. Whether the log is on and which reads it records."""
    decidido = caso.decidido["registro"]
    observado = caso.leer("registro.json")
    filas = []
    # The field "lecturas" (reads) isn't in the file like that: lecturas_elegidas(observado) gives it.
    raise NotImplementedError("gap 4")
    return filas


def estado(esperado, observado):
    """Gap 5. Returns "igual" (same), "distinto" (different) or "no pude" (I couldn't)."""
    # isinstance(observado, NoPude) is True if what was observed is a NoPude.
    raise NotImplementedError("gap 5")


# From here down it is already done.

AREAS = [almacenamiento, accesos, credenciales, tokens, contenedor, registro]


def mirar(caso, area):
    """The rows of an area. If it couldn't be looked at, or there are no rows, a single one saying so."""
    try:
        return area(caso) or [(area.__name__, "", NoPude(t("no hay ninguna fila", "there are no rows")))]
    except NoPude as motivo:
        return [(area.__name__, "", motivo)]


def informe(caso):
    """Shows what doesn't match and returns 0 only if everything could be looked at and everything matches."""
    cuenta = {"igual": 0, "distinto": 0, "no pude": 0}
    for area in AREAS:
        for que, esperado, observado in mirar(caso, area):
            como = estado(esperado, observado)
            cuenta[como] += 1
            if como == "no pude":
                print(f"{t('NO LO PUDE COMPROBAR', 'I COULD NOT CHECK THIS')}  {area.__name__}: {que}\n    {observado}")
            elif como == "distinto":
                print(f"{t('DISTINTO', 'DIFFERENT')}  {area.__name__}: {que}\n    {t('esperado', 'expected')}: {mostrar(esperado)}\n    {t('observado', 'observed')}: {mostrar(observado)}")
    print(t(f"Iguales: {cuenta['igual']}. Distintas: {cuenta['distinto']}. Sin comprobar: {cuenta['no pude']}.",
            f"Same: {cuenta['igual']}. Different: {cuenta['distinto']}. Not checked: {cuenta['no pude']}."))
    return 1 if cuenta["distinto"] or cuenta["no pude"] else 0


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__.strip())
    try:
        sys.exit(informe(Caso(sys.argv[1])))
    except (Aviso, NoPude) as aviso:
        sys.exit(str(aviso))
