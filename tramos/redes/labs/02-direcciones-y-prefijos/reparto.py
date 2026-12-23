#!/usr/bin/env python3
"""Comprueba si un reparto de direcciones cumple las condiciones de un caso.

Uso: python3 reparto.py <caso> <reparto>

No compara con una respuesta guardada: cualquier reparto que cumpla las
condiciones está bien. No abre conexiones ni cambia ningún archivo.
Sale con 0 si las cumple, con 1 si alguna falla y con 2 si no pudo leer algo.
"""
import sys
from ipaddress import IPv4Network


class NoSeLee(Exception):
    pass


def renglones(ruta):
    """Devuelve los pares «nombre dato», sin comentarios ni renglones vacíos."""
    try:
        with open(ruta, encoding="utf-8-sig") as archivo:
            lineas = archivo.read().splitlines()
    except (OSError, UnicodeDecodeError) as error:
        raise NoSeLee(f"No se pudo leer {ruta}: {error}")
    pares = {}
    for numero, linea in enumerate(lineas, 1):
        partes = linea.split("#")[0].split()
        if not partes:
            continue
        if len(partes) != 2:
            raise NoSeLee(f"{ruta}, renglón {numero}: se esperan un nombre y un dato.")
        if partes[0] in pares:
            raise NoSeLee(f"{ruta}, renglón {numero}: «{partes[0]}» está repetido.")
        pares[partes[0]] = partes[1]
    return pares


def leer_red(nombre, texto):
    """Devuelve la red que contiene esa dirección y la dirección escrita."""
    direccion, barra, prefijo = texto.partition("/")
    if not barra or not prefijo.isdecimal():
        raise NoSeLee(f"{nombre}: en «{texto}», después de la barra va el largo del prefijo, por ejemplo /26.")
    try:
        return IPv4Network(texto, strict=False), direccion
    except ValueError as error:
        raise NoSeLee(f"{nombre}: «{texto}» no es una red IPv4 ({error}).")


def comprobar(bloque, equipos, reparto):
    problemas = []
    redes = {}
    for nombre in equipos:
        if nombre not in reparto:
            problemas.append(f"{nombre}: falta en el reparto.")
    for nombre, texto in reparto.items():
        if nombre not in equipos:
            problemas.append(f"{nombre}: no es una red de este caso.")
            continue
        red, direccion = leer_red(nombre, texto)
        if direccion != str(red.network_address):
            problemas.append(
                f"{nombre}: no está alineada. {direccion} no es el comienzo de una "
                f"red /{red.prefixlen}: queda adentro de {red}."
            )
            continue
        redes[nombre] = red
        if not red.subnet_of(bloque):
            problemas.append(f"{nombre}: {red} no entra en el bloque {bloque}.")
        libres = red.num_addresses - 2
        hacen_falta = equipos[nombre] + 1
        if red.prefixlen > 30:
            problemas.append(
                f"{nombre}: {red} no alcanza. Una /31 sirve para un enlace entre dos "
                "equipos y una /32 nombra una sola dirección."
            )
        elif libres < hacen_falta:
            problemas.append(
                f"{nombre}: {red} no alcanza. Se pueden asignar {libres} direcciones "
                f"y hacen falta {hacen_falta}, contando la del router."
            )
    nombres = list(redes)
    for i, una in enumerate(nombres):
        for otra in nombres[i + 1:]:
            if redes[una].overlaps(redes[otra]):
                problemas.append(
                    f"{una} y {otra}: se pisan. {redes[una]} y {redes[otra]} "
                    "tienen direcciones en común."
                )
    return redes, problemas


def main():
    if len(sys.argv) != 3:
        raise NoSeLee("Uso: python3 reparto.py <caso> <reparto>")
    caso = renglones(sys.argv[1])
    try:
        bloque = IPv4Network(caso.pop("bloque"))
        equipos = {nombre: int(cantidad) for nombre, cantidad in caso.items()}
    except (KeyError, ValueError) as error:
        raise NoSeLee(f"{sys.argv[1]}: el caso está mal escrito ({error}).")
    redes, problemas = comprobar(bloque, equipos, renglones(sys.argv[2]))
    if problemas:
        for problema in problemas:
            print(f"MAL  {problema}")
        return 1
    for nombre, red in redes.items():
        print(
            f"bien {nombre}: {red}, equipos de {red[1]} a {red[-2]}, "
            f"broadcast {red.broadcast_address}"
        )
    print("El reparto cumple las cuatro condiciones.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except NoSeLee as error:
        print(error, file=sys.stderr)
        sys.exit(2)
