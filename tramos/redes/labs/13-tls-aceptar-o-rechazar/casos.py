#!/usr/bin/env python3
"""Arma seis casos de certificados y comprueba tus decisiones.

  python3 casos.py preparar NUMERO CARPETA
  python3 casos.py verificar CARPETA

Calcula con las reglas de la clase: no abre conexiones ni mira certificados de verdad.
El mismo número da siempre los mismos casos.
"""
import hashlib
import os
import re
import sys
from datetime import datetime, timedelta

CLUB, OTRA = "Autoridad del club", "Otra autoridad"
FALLAS = ["nombre", "fecha", "autoridad"]
PALABRAS = {
    "acepta": "acepta", "accept": "acepta", "accepts": "acepta",
    "nombre": "nombre", "name": "nombre", "fecha": "fecha", "date": "fecha",
    "autoridad": "autoridad", "authority": "autoridad",
}
SERVICIOS = ["reservas", "turnos", "mareas", "socios", "fotos"]


class Azar:
    """Números que dependen solo de la ronda, en cualquier versión de Python."""

    def __init__(self, numero):
        self.numero, self.paso = numero, 0

    def hasta(self, tope):
        self.paso += 1
        resumen = hashlib.sha256(f"{self.numero}:{self.paso}".encode()).digest()
        return int.from_bytes(resumen[:8], "big") % tope

    def elegir(self, lista):
        return lista[self.hasta(len(lista))]


def coincide(pedido, cubierto):
    """Etiqueta por etiqueta, sin distinguir mayúsculas. El * cubre una sola, la primera."""
    pedido, cubierto = pedido.lower().split("."), cubierto.lower().split(".")
    if len(pedido) != len(cubierto) or all(parte.isdecimal() for parte in pedido):
        return False
    return cubierto[0] in ("*", pedido[0]) and pedido[1:] == cubierto[1:]


def fallas(caso):
    """Las comprobaciones que no pasan, todas."""
    malas = set()
    if not any(coincide(caso["pide"], nombre) for nombre in caso["nombres"]):
        malas.add("nombre")
    if not caso["desde"] <= caso["ahora"] <= caso["hasta"]:
        malas.add("fecha")
    if caso["firma"] not in caso["confia"]:
        malas.add("autoridad")
    return malas


def armar(numero):
    azar = Azar(numero)
    hoy = datetime(2026, 3, 1, 9) + timedelta(days=azar.hasta(200))

    def caso(**cambios):
        servicio = azar.elegir(SERVICIOS)
        base = {
            "pide": f"{servicio}.remo.test", "nombres": [f"{servicio}.remo.test"], "ahora": hoy,
            "desde": hoy - timedelta(days=20 + azar.hasta(40)), "hasta": hoy + timedelta(days=20 + azar.hasta(40)),
            "firma": CLUB, "confia": [CLUB],
        }
        base.update(cambios)
        return base

    uno, otro = azar.elegir([("reservas", "turnos"), ("mareas", "fotos"), ("socios", "reservas")])
    enganosos = [
        {"pide": f"{uno}.remo.test", "nombres": ["*.remo.test"]},
        {"pide": f"{uno.capitalize()}.Remo.test", "nombres": [f"{uno}.remo.test"]},
        {"pide": f"{uno}.remo.test", "nombres": [f"{otro}.remo.test", f"{uno}.remo.test"]},
        {"hasta": hoy + timedelta(hours=3)},
        {"firma": OTRA, "confia": [CLUB, OTRA]},
    ]
    de_nombre = [
        {"pide": f"{uno}.sur.remo.test", "nombres": ["*.remo.test"]},
        {"pide": "remo.test", "nombres": ["*.remo.test"]},
        {"pide": "192.0.2.10", "nombres": [f"{uno}.remo.test"]},
        {"pide": f"{uno}.remo.test", "nombres": [f"{otro}.remo.test"]},
    ]
    de_fecha = [
        {"hasta": hoy - timedelta(hours=2)},
        {"desde": hoy + timedelta(days=1), "hasta": hoy + timedelta(days=91)},
        {"ahora": datetime(2020, 1, 1, 0, 5)},
    ]
    de_autoridad = [{"firma": OTRA}, {"confia": [OTRA]}]
    dobles = [
        {**de_nombre[3], **de_fecha[0]},
        {**de_fecha[0], **de_autoridad[0]},
        {**de_nombre[0], **de_autoridad[1]},
    ]
    casos = [
        caso(**azar.elegir(grupo))
        for grupo in (enganosos, enganosos, de_nombre, de_fecha, de_autoridad, dobles)
    ]
    for lugar in range(len(casos) - 1, 0, -1):
        cambio = azar.hasta(lugar + 1)
        casos[lugar], casos[cambio] = casos[cambio], casos[lugar]
    return dict(zip("ABCDEF", casos))


def escribir(casos):
    def hora(momento):
        return momento.strftime("%Y-%m-%d %H:%M")

    partes = []
    for letra, caso in casos.items():
        partes.append(
            f"Caso {letra}\n"
            f"  el cliente pide           {caso['pide']}\n"
            f"  su reloj dice             {hora(caso['ahora'])}\n"
            f"  confía en                 {', '.join(caso['confia'])}\n"
            f"  el certificado nombra a   {', '.join(caso['nombres'])}\n"
            f"  vale desde                {hora(caso['desde'])}\n"
            f"  vale hasta                {hora(caso['hasta'])}\n"
            f"  lo firmó                  {caso['firma']}\n"
        )
    return "\n".join(partes)


def preparar(numero, carpeta):
    os.mkdir(carpeta)
    with open(os.path.join(carpeta, "numero.txt"), "w", encoding="utf-8") as archivo:
        archivo.write(f"{numero}\n")
    with open(os.path.join(carpeta, "casos.txt"), "w", encoding="utf-8") as archivo:
        archivo.write(escribir(armar(numero)))
    with open(os.path.join(carpeta, "respuestas.txt"), "w", encoding="utf-8") as archivo:
        archivo.write(
            f"# Ronda {numero}. Una línea por caso: la letra y acepta,\n"
            "# o la letra y todas las comprobaciones que fallan: nombre, fecha, autoridad.\n"
            "# Por ejemplo: X nombre fecha\n"
        )
    print(f"Ronda {numero}: mirá {carpeta}/casos.txt y completá {carpeta}/respuestas.txt")


def leer(renglon):
    """Devuelve la letra y lo que respondiste, o None si no se entiende."""
    letra, *resto = re.split(r"[\s,;:.)+]+", renglon.strip().strip(",;:.)+"))
    dichas = {PALABRAS.get(palabra.lower()) for palabra in resto if palabra.lower() not in ("y", "and")}
    if letra.upper() not in tuple("ABCDEF") or not dichas or None in dichas or ("acepta" in dichas and len(dichas) > 1):
        return None
    return letra.upper(), dichas - {"acepta"}


def verificar(carpeta):
    with open(os.path.join(carpeta, "numero.txt"), encoding="utf-8") as archivo:
        casos = armar(int(archivo.read()))
    with open(os.path.join(carpeta, "respuestas.txt"), encoding="utf-8-sig") as archivo:
        renglones = [linea.strip() for linea in archivo if linea.strip() and not linea.startswith("#")]
    tuyas, bien = {}, True
    for renglon in renglones:
        leida = leer(renglon)
        if leida is None:
            print(f"No entiendo «{renglon}»: va la letra y después acepta, o nombre, fecha, autoridad.")
            bien = False
        elif leida[0] in tuyas:
            print(f"Caso {leida[0]}: está dos veces.")
            bien = False
        else:
            tuyas[leida[0]] = leida[1]
    for letra, caso in casos.items():
        if letra not in tuyas:
            print(f"Caso {letra}: falta.")
            bien = False
        elif tuyas[letra] != fallas(caso):
            print(f"Caso {letra}: revisalo. Mirá las tres comprobaciones por separado.")
            bien = False
    print("Todo coincide." if bien else "Todavía no coincide.")
    return 0 if bien else 1


def main():
    argumentos = sys.argv[1:]
    if len(argumentos) == 3 and argumentos[0] == "preparar" and argumentos[1].isdecimal():
        preparar(int(argumentos[1]), argumentos[2])
        return 0
    if len(argumentos) == 2 and argumentos[0] == "verificar":
        return verificar(argumentos[1])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
