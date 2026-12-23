#!/usr/bin/env python3
"""Arma una conexión con varias respuestas y comprueba cómo la separaste.

  python3 ronda.py preparar NUMERO CARPETA
  python3 ronda.py verificar CARPETA

El mismo número da siempre la misma conexión. No usa la red.
"""
import hashlib
import os
import sys

sys.dont_write_bytecode = True
from comun import visible  # noqa: E402

CORTOS = ["Caño: 4200", "Codo: 950", "Rejilla: 1300", "Unión: 780", "Cupla: 640"]
RENGLONES = [
    "Llave de paso: 7800\n",
    "Cinta de teflón: 900\n",
    "Canilla de jardín: 12500\n",
    "Flotante para tanque: 8300\n",
    "Pegamento para PVC, chico: 3100\n",
]
BREVES = ["Codo: 950\n", "Caño: 4200\n", "Tapa: 310\n", "Niple: 720\n"]
OFERTAS = ["Oferta: llave francesa", "Oferta: caja de tornillos", "Oferta: pinza y destornillador"]
FINALES = {"completo": "completo", "incompleto": "incompleto", "complete": "completo", "incomplete": "incompleto"}
CITADAS = ["404 Not Found", "500 Internal Server Error", "502 Bad Gateway"]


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


def con_largo(estado, texto, declarado=None):
    datos = texto.encode()
    largo = len(datos) if declarado is None else declarado
    crudo = f"HTTP/1.1 {estado}\r\nContent-Length: {largo}\r\n\r\n".encode() + datos
    return crudo, int(estado[:3]), len(datos), "completo" if largo == len(datos) else "incompleto"


def en_chunks(textos, terminar=True):
    crudo = b"HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n\r\n"
    total = 0
    for texto in textos:
        datos = texto.encode()
        total += len(datos)
        crudo += f"{len(datos):x}\r\n".encode() + datos + b"\r\n"
    if terminar:
        crudo += b"0\r\n\r\n"
    return crudo, 200, total, "completo" if terminar else "incompleto"


def armar(numero):
    azar = Azar(numero)
    cita = (
        "Si la caja muestra esto:\r\n\r\n"
        f"HTTP/1.1 {azar.elegir(CITADAS)}\r\nContent-Length: 0\r\n\r\n"
        "avisale a Marta."
    )
    mensajes = [
        con_largo("200 OK", azar.elegir(CORTOS)),
        en_chunks([azar.elegir(BREVES), azar.elegir(RENGLONES)]),
        con_largo("200 OK", cita),
        azar.elegir([
            (b"HTTP/1.1 204 No Content\r\n\r\n", 204, 0, "completo"),
            con_largo("404 Not Found", ""),
        ]),
    ]
    for lugar in range(len(mensajes) - 1, 0, -1):
        otro = azar.hasta(lugar + 1)
        mensajes[lugar], mensajes[otro] = mensajes[otro], mensajes[lugar]
    oferta = azar.elegir(OFERTAS)
    mensajes.append(azar.elegir([
        con_largo("200 OK", oferta, len(oferta) + 7 + azar.hasta(20)),
        en_chunks([azar.elegir(RENGLONES), azar.elegir(BREVES)], terminar=False),
        con_largo("500 Internal Server Error", "No se pudo leer la oferta"),
    ]))
    return mensajes


def preparar(numero, carpeta):
    crudo = b"".join(mensaje[0] for mensaje in armar(numero))
    os.mkdir(carpeta)
    with open(os.path.join(carpeta, "conexion.bin"), "wb") as archivo:
        archivo.write(crudo)
    with open(os.path.join(carpeta, "conexion.txt"), "w", encoding="utf-8") as archivo:
        archivo.write(visible(crudo) + "\n")
    with open(os.path.join(carpeta, "numero.txt"), "w", encoding="utf-8") as archivo:
        archivo.write(f"{numero}\n")
    with open(os.path.join(carpeta, "respuestas.txt"), "w", encoding="utf-8") as archivo:
        archivo.write(
            f"# Ronda {numero}. Una línea por respuesta, en orden, con tres datos:\n"
            "# código, bytes de contenido que llegaron, y completo o incompleto.\n"
            "# Por ejemplo: 200 31 completo\n"
        )
    print(f"Ronda {numero}: mirá {carpeta}/conexion.txt y completá {carpeta}/respuestas.txt")


def verificar(carpeta):
    with open(os.path.join(carpeta, "numero.txt"), encoding="utf-8") as archivo:
        numero = int(archivo.read())
    with open(os.path.join(carpeta, "respuestas.txt"), encoding="utf-8") as archivo:
        lineas = [renglon.lower().split() for renglon in archivo if renglon.strip() and not renglon.startswith("#")]
    esperadas = [[str(codigo), str(largo), final] for _, codigo, largo, final in armar(numero)]
    bien = len(lineas) == len(esperadas)
    if not bien:
        print(f"Escribiste {len(lineas)} respuestas y en la conexión hay otra cantidad.")
    for lugar, (tuya, esperada) in enumerate(zip(lineas, esperadas), 1):
        if len(tuya) != 3 or not (tuya[0] + tuya[1]).isdecimal() or tuya[2] not in FINALES:
            print(f"Respuesta {lugar}: escribí tres datos separados por espacios, y al final completo o incompleto.")
            bien = False
            continue
        tuya[2] = FINALES[tuya[2]]
        for nombre, dado, correcto in zip(("el código", "los bytes", "si está completa"), tuya, esperada):
            if dado != correcto:
                print(f"Respuesta {lugar}: revisá {nombre}.")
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
