#!/usr/bin/env python3
"""Compara una nube con lo decidido. Solo mira: no cambia ningún archivo.

    python3 trabajo/comprobar.py practica
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from piezas import (NO_SE, PERMITIDO, Aviso, Caso, NoPude, de_afuera, decidir, entra,
                    lecturas_elegidas, mostrar, t)

# Cada función mira un área y devuelve una lista de filas. Una fila son tres cosas:
# (qué se miró, lo esperado, lo observado). Si algo no se pudo mirar, lo observado es NoPude("por qué").


def almacenamiento(caso):
    """Resuelta. El bloqueo general y, para cada archivo, a quién de afuera le llega."""
    decidido = caso.decidido["almacenamiento"]
    filas = [("bloqueo", decidido["bloqueo"], caso.bloqueo())]
    for archivo, esperado in decidido["archivos"].items():
        filas.append((archivo, esperado, de_afuera(caso, archivo)))
    return filas


def accesos(caso):
    """Hueco 1. Para cada pedido de la tabla, si hoy se permite o se rechaza."""
    filas = []
    for pedido in caso.decidido["accesos"]:
        que = f"{pedido['quien']} {pedido['accion']} {pedido['recurso']}"
        resultado, linea = decidir(caso, pedido)
        if resultado == NO_SE:
            observado = NoPude(linea)
        elif resultado == PERMITIDO:
            observado = "permitido"
        else:
            observado = "rechazado"
        filas.append((que, pedido["espero"], observado))
    return filas


def credenciales(caso):
    """Hueco 2. Quién recibe cada credencial y cuánto dura. También, las que nadie decidió."""
    decididas = caso.decidido["credenciales"]
    observadas = caso.leer("credenciales.json")
    filas = []
    for identidad, campos in decididas.items():
        for campo, esperado in campos.items():
            filas.append((f"{identidad} {campo}", esperado, observadas.get(identidad, {}).get(campo)))
    for identidad in observadas:
        if identidad not in decididas:
            filas.append((identidad, "no existe", "existe"))
    return filas


def tokens(caso):
    """Resuelta. Qué tokens de afuera reciben la credencial del rol que publica."""
    condicion = caso.leer("credenciales.json")["role/publicador"]["condicion"]
    filas = []
    for token in caso.decidido["tokens"]:
        observado = "entra" if entra(condicion, token["datos"]) else "no entra"
        filas.append((token["token"], token["espero"], observado))
    return filas


def contenedor(caso):
    """Hueco 3. Cada opción del contenedor que tiene fila en decidido.json."""
    config = caso.contenedor()
    filas = []
    for campo, esperado in caso.decidido["contenedor"].items():
        filas.append((campo, esperado, config[campo]))
    return filas


def registro(caso):
    """Hueco 4. Si el registro está encendido y qué lecturas anota."""
    decidido = caso.decidido["registro"]
    observado = caso.leer("registro.json")
    filas = []
    for campo, esperado in decidido.items():
        valor = lecturas_elegidas(observado) if campo == "lecturas" else observado.get(campo)
        filas.append((campo, esperado, valor))
    return filas


def estado(esperado, observado):
    """Hueco 5. Devuelve "igual", "distinto" o "no pude"."""
    if isinstance(observado, NoPude):
        return "no pude"
    return "igual" if esperado == observado else "distinto"


# De acá para abajo ya está hecho.

AREAS = [almacenamiento, accesos, credenciales, tokens, contenedor, registro]


def mirar(caso, area):
    """Las filas de un área. Si no se pudo mirar, o no hay ninguna fila, una sola que lo dice."""
    try:
        return area(caso) or [(area.__name__, "", NoPude(t("no hay ninguna fila", "there are no rows")))]
    except NoPude as motivo:
        return [(area.__name__, "", motivo)]


def informe(caso):
    """Muestra lo que no coincide y devuelve 0 solo si se pudo mirar todo y todo coincide."""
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
