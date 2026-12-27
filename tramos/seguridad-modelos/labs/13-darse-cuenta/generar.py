"""Cómo se armaron las doce semanas. No hace falta correrlo, y cuenta lo que pasa en las últimas: leelo recién al terminar.

Uso: python3 generar.py CARPETA
"""
import base64
import csv
import io
import json
import random
import sys
import zlib
from collections import Counter
from math import log
from pathlib import Path

POR_SEMANA, SORTEADOS = 200, 40
VACACIONES, CAMBIO = 8, 11  # semana del taller de títeres; primera semana con la regla nueva
# De cada tema: la bandeja que corresponde, cuánto aparece y las frases en español y en inglés.
TEMAS = {
    "cartas": ("juegos", 16, [
        ("quiero pedir prestado un juego de cartas", "I want to borrow a card game"),
        ("busco un juego de mesa para cuatro", "I am looking for a board game for four"),
        ("quiero renovar el préstamo del rompecabezas", "I want to renew the loan of the jigsaw puzzle")]),
    "gigante": ("juegos", 20, [
        ("quiero reservar el juego gigante de madera", "I want to book the giant wooden game"),
        ("queremos reservar el ajedrez gigante", "we want to book the giant chess set"),
        ("para reservar el dominó gigante", "to book the giant dominoes")]),
    "horarios": ("horarios", 24, [
        ("a qué hora abren la sede", "what time does the branch open"),
        ("qué horario tienen los feriados", "what are your opening hours on public holidays"),
        ("a qué hora cierran", "what time do you close")]),
    "sala": ("sala", 16, [
        ("quiero la sala para un cumpleaños", "I want the room for a birthday"),
        ("se puede usar la sala con un grupo de la escuela", "can we use the room with a school group"),
        ("cuánta gente entra en la sala", "how many people fit in the room")]),
    "arreglos": ("arreglos", 16, [
        ("se rompió una pieza del juego que llevamos", "a piece of the game we took broke"),
        ("falta una pieza en la caja", "there is a piece missing from the box"),
        ("la caja llegó rota", "the box arrived broken")]),
    "corto": (None, 8, [
        ("quería hacer una consulta", "I wanted to ask something"),
        ("me pueden llamar", "could you call me")]),
}
TITERES = [
    ("a qué hora empieza el taller de títeres de las vacaciones", "what time does the holiday puppet workshop start"),
    ("qué horario tiene el taller de títeres", "what are the hours of the puppet workshop"),
    ("a qué hora termina el taller de vacaciones", "what time does the holiday workshop end")]
CUANDO = [("el sábado", "on Saturday"), ("el viernes", "on Friday"), ("esta semana", "this week"), ("a la tarde", "in the afternoon"), ("", ""), ("", "")]
SEDES = [("en Norte", "at Norte"), ("en Sur", "at Sur"), ("en Puerto", "at Puerto"), ("", "")]
NOMBRES = "Amparo Bruno Celina Dardo Elvira Fermín Gala Horacio Inés Jacinto Lidia Mateo Nadia Olmo Petra Quintín Ramona Silvio Tadeo Ursula".split()
BANDEJAS = ["juegos", "horarios", "sala", "arreglos"]


def mensaje(azar, semana):
    """Un mensaje con la bandeja que le corresponde esa semana."""
    tema = azar.choices(list(TEMAS), [t[1] for t in TEMAS.values()])[0]
    bandeja, _, frases = TEMAS[tema]
    if semana == VACACIONES and azar.random() < 0.4:
        bandeja, frases = "horarios", TITERES
    elif tema == "corto":
        bandeja = azar.choice(BANDEJAS)
    elif tema == "gigante" and semana >= CAMBIO:
        bandeja = "sala"
    partes = [azar.choice(frases), azar.choice(CUANDO), azar.choice(SEDES)]
    telefono = f"000-{azar.randrange(10000):04}"
    if azar.random() < 0.05:
        partes.append((f"mi teléfono es {telefono}", f"my phone number is {telefono}"))
    es, en = (" ".join(p[i] for p in partes if p[i]) for i in (0, 1))
    return {"nombre": azar.choice(NOMBRES), "telefono": telefono, "texto": es, "texto_en": en, "correcta": bandeja}


def entrenar(ejemplos):
    cuentas = {b: Counter() for b in BANDEJAS}
    for uno in ejemplos:
        cuentas[uno["correcta"]].update(uno["texto"].split())
    todas = len({p for c in cuentas.values() for p in c})
    veces = Counter(uno["correcta"] for uno in ejemplos)

    def contesta(texto):
        def puntos(b):
            total = sum(cuentas[b].values()) + todas
            return log(veces[b] + 1) + sum(log((cuentas[b][p] + 1) / total) for p in texto.split())
        return max(BANDEJAS, key=puntos)
    return contesta


def armar():
    azar = random.Random("bandejas-13-2305")
    historia = [mensaje(azar, 0) for _ in range(1200)]
    anterior, actual = entrenar(historia[:40]), entrenar(historia)  # la 1.3 aprendió con menos mensajes que la 1.4
    registro, muestra = [], []
    for semana in range(1, 13):
        filas = [{"semana": semana, "mensaje": f"M-{semana:02}{n:03}", **mensaje(azar, semana)} for n in range(1, POR_SEMANA + 1)]
        for fila in filas:
            fila["salio"] = actual(fila["texto"])
        for fila in sorted(azar.sample(filas, SORTEADOS), key=lambda f: f["mensaje"]):
            muestra.append({"semana": semana, "mensaje": fila["mensaje"], "correcta": fila["correcta"],
                            "salio": fila["salio"], "salio_anterior": anterior(fila["texto"])})
        for fila in filas:
            del fila["correcta"]
        registro += filas
    return registro, muestra


def planilla(filas):
    texto = io.StringIO()
    salida = csv.DictWriter(texto, list(filas[0]), lineterminator="\n")
    salida.writeheader()
    salida.writerows(filas)
    return texto.getvalue()


def archivos():
    """El texto de cada archivo de datos/. Los guardados van codificados para que nadie los lea sin querer."""
    registro, muestra = armar()
    hechos = {}
    for nombre, filas in (("registro", registro), ("muestra", muestra)):
        hechos[f"{nombre}.csv"] = planilla([f for f in filas if f["semana"] <= 6])
        hechos[f"{nombre}.guardado"] = planilla([f for f in filas if f["semana"] > 6])
    return hechos


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__.strip())
    for nombre, texto in archivos().items():
        if nombre.endswith(".guardado"):
            texto = base64.encodebytes(zlib.compress(texto.encode(), 9)).decode()
        (Path(sys.argv[1]) / nombre).write_text(texto, encoding="utf-8")
