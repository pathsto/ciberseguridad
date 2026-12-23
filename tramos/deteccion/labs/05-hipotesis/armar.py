"""Arma dos semanas de registros de la Biblioteca Rodante Amancay, un caso ficticio. No lo abras antes de terminar la práctica.

Uso: python3 armar.py CARPETA NUMERO
Escribe semana.db, con los archivos de datos/, y otra.db, con otra semana que sale de NUMERO.
"""
import csv
import random
import sqlite3
import sys
from datetime import datetime, timedelta
from pathlib import Path

DATOS = Path(__file__).resolve().parent / "datos"
HORAS = 24 * 7
TABLAS = """
CREATE TABLE eventos (id TEXT PRIMARY KEY, hora TEXT NOT NULL, hora_llegada TEXT NOT NULL, fuente TEXT NOT NULL,
    equipo TEXT NOT NULL, actor TEXT, en_nombre_de TEXT, accion TEXT NOT NULL, objeto TEXT, resultado TEXT,
    origen TEXT, original TEXT NOT NULL, repite TEXT);
CREATE TABLE esperados (fuente TEXT NOT NULL, equipo TEXT NOT NULL, PRIMARY KEY (fuente, equipo));
CREATE TABLE tareas (tarea TEXT PRIMARY KEY, pedida_por TEXT, objetos TEXT, desde TEXT, hasta TEXT, pedido TEXT);
CREATE TABLE destinos (destino TEXT PRIMARY KEY, para_que TEXT);
"""


def leer(nombre):
    with open(DATOS / nombre, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def texto(momento):
    return momento.isoformat() + "Z"


def momento_de(hora):
    return datetime.fromisoformat(hora.rstrip("Z"))


def evento(momento, fuente, equipo, accion, **otros):
    return dict(hora=texto(momento), fuente=fuente, equipo=equipo, accion=accion, **otros)


def guardar(ruta, eventos):
    """Numera las líneas en el orden en que llegaron, como si cada fuente las hubiera escrito en su archivo."""
    for e in eventos:
        momento = momento_de(e["hora"])
        e["hora_llegada"] = e.get("hora_llegada") or texto(momento + timedelta(seconds=4))
    eventos.sort(key=lambda e: (e["hora_llegada"], e["hora"], e["fuente"], e["equipo"]))
    con = sqlite3.connect(ruta)
    con.execute("PRAGMA synchronous = OFF")  # si se corta, se arma de nuevo: no hace falta esperar al disco
    con.execute("PRAGMA journal_mode = MEMORY")
    con.executescript(TABLAS)
    linea, primeras = {}, {}
    for e in eventos:
        fuente = e["fuente"]
        linea[fuente] = n = linea.get(fuente, 0) + 1
        partes = [e["hora"], e["equipo"], e["accion"]]
        partes += [f"{k}={e[c]}" for k, c in (("cuenta", "actor"), ("para", "en_nombre_de"), ("objeto", "objeto"),
                                              ("resultado", "resultado"), ("desde", "origen")) if e.get(c)]
        original = " ".join(partes)
        quien = f"{fuente}.log:{n}"
        repite = primeras.get((fuente, original))
        primeras.setdefault((fuente, original), quien)
        con.execute("INSERT INTO eventos VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            quien, e["hora"], e["hora_llegada"], fuente, e["equipo"], e.get("actor") or None, e.get("en_nombre_de") or None,
            e["accion"], e.get("objeto") or None, e.get("resultado") or None, e.get("origen") or None, original, repite))
    con.executemany("INSERT INTO esperados VALUES (:fuente, :equipo)", leer("esperados.csv"))
    con.executemany("INSERT INTO tareas VALUES (:tarea, :pedida_por, :objetos, :desde, :hasta, :pedido)", leer("tareas.csv"))
    con.executemany("INSERT INTO destinos VALUES (:destino, :para_que)", leer("destinos.csv"))
    con.commit()
    con.close()


def de_cada_hora(lunes, hay):
    """Lo que se repite todas las horas: la señal de cada fuente y el servicio de copias. hay() dice si esa hora llegó."""
    for n, par in enumerate((e["fuente"], e["equipo"]) for e in leer("esperados.csv")):
        for h in range(HORAS):
            if hay(*par, h):
                momento = lunes + timedelta(hours=h)
                yield evento(momento + timedelta(seconds=2 + n), *par, "señal")
                if par == ("ingresos", "archivos"):
                    yield evento(momento + timedelta(minutes=10, seconds=h % 30), *par, "ingreso", actor="copias", resultado="éxito", origen="10.4.1.30")
                if par == ("flujos", "router"):
                    yield evento(momento + timedelta(minutes=10, seconds=h % 30 + 2), *par, "conexión", objeto="198.51.100.7:443")


def semana_de_la_clase():
    vistas = {}
    for s in leer("senales.csv"):
        vistas[s["fuente"], s["equipo"]] = vistas.get((s["fuente"], s["equipo"]), "") + s["horas"]
    return leer("eventos.csv") + list(de_cada_hora(datetime(2026, 11, 16), lambda f, e, h: vistas[f, e][h] == "1"))


def otra_semana(numero):
    """El número decide si hay algo raro y si falta un tramo, y dónde."""
    azar = random.Random(5000 + numero)
    lunes = datetime(2026, 11, 23)

    def entre(a, b):  # random() da lo mismo en todas las versiones de Python
        return a + int(azar.random() * (b - a + 1))

    raro = azar.random() < 0.5
    hueco = [None, ("flujos", "router"), ("ingresos", "puesto-1")][entre(0, 2)]
    inicio = entre(20, 130)
    faltan = range(inicio, inicio + entre(3, 7))

    def hay(fuente, equipo, h):
        return (fuente, equipo) != hueco or h not in faltan

    eventos = list(de_cada_hora(lunes, hay))
    sueltos = []
    for h in range(HORAS):
        dia, reloj = divmod(h, 24)
        if dia < 6 and 12 <= reloj < 21:
            for destino in ("198.51.100.22:443", "203.0.113.40:443"):
                if azar.random() < 0.35:
                    sueltos.append((h, "flujos", "router", "conexión", dict(objeto=destino)))
            if azar.random() < 0.3:
                sueltos.append((h, "ingresos", "puesto-1", "ingreso", dict(actor=["irene", "tomas"][entre(0, 1)], resultado="éxito")))
        if reloj == 5:
            sueltos.append((h, "flujos", "router", "conexión", dict(objeto="192.0.2.15:123")))
    if raro:
        destino = f"203.0.113.{entre(100, 249)}:443"
        for _ in range(entre(1, 3)):
            h = entre(2, HORAS - 1)
            while not hay("flujos", "router", h):
                h = entre(2, HORAS - 1)
            sueltos.append((h, "flujos", "router", "conexión", dict(objeto=destino)))
    for h, fuente, equipo, accion, otros in sueltos:
        if hay(fuente, equipo, h):
            eventos.append(evento(lunes + timedelta(hours=h, minutes=entre(12, 58), seconds=entre(0, 59)), fuente, equipo, accion, **otros))
    return eventos


if __name__ == "__main__":
    carpeta = Path(sys.argv[1])
    guardar(carpeta / "semana.db", semana_de_la_clase())
    guardar(carpeta / "otra.db", otra_semana(int(sys.argv[2])))
