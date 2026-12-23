"""Arma una semana inventada de registros en una base SQLite. No abras este archivo antes de terminar la práctica.

Uso: python3 semana.py BASE [RONDA]
Sin RONDA, la semana de la clase. Con un número, otra semana, con otros problemas.
"""
import random
import sqlite3
import sys
from datetime import datetime, timedelta

LUNES = datetime(2026, 11, 9)
HORAS = 24 * 7
# fuente, equipo y desde qué hora de la semana tendría que mandar registros
ESPERADOS = [("ingresos", "archivos", 0), ("ingresos", "bibliobus", 0), ("ingresos", "catalogo", 0),
             ("ingresos", "puesto-1", 0), ("ingresos", "puesto-2", 0), ("flujos", "router", 0),
             ("base", "catalogo", 48), ("agente", "agentes", 0)]
# Desde qué dirección entra cada cuenta por la red. En los puestos y el ómnibus se entra en el propio equipo: la línea no la dice.
DIRECCIONES = {"irene": "10.4.1.21", "mostrador": "10.4.1.21", "rocio": "10.4.1.22", "copias": "10.4.1.30",
               "asistente-catalogo": "10.4.1.40"}
ESQUEMA = """
CREATE TABLE esperados (fuente TEXT NOT NULL, equipo TEXT NOT NULL, desde TEXT NOT NULL, PRIMARY KEY (fuente, equipo));
CREATE TABLE horas (hora TEXT PRIMARY KEY);
CREATE TABLE eventos (id TEXT PRIMARY KEY, hora TEXT NOT NULL, hora_llegada TEXT NOT NULL, fuente TEXT NOT NULL,
    equipo TEXT NOT NULL, actor TEXT, en_nombre_de TEXT, accion TEXT NOT NULL, objeto TEXT, resultado TEXT,
    origen TEXT, original TEXT NOT NULL, repite TEXT);
"""


def texto(momento):
    return momento.strftime("%Y-%m-%dT%H:%M:%SZ")


def hechos_de_la_clase():
    """Los hechos fijos que usan las seis preguntas: (hora de la semana, minuto, segundo), y el resto del renglón."""
    d = 24
    return [
        ((d + 13, 4, 11), "agente", "agentes", "asistente-catalogo", "irene", "leer", "archivos:/listas/socios.csv", "éxito"),
        ((d + 17, 41, 50), "agente", "agentes", "asistente-catalogo", "irene", "leer", "archivos:/listas/socios.csv", "éxito"),
        ((3 * d + 14, 12, 9), "agente", "agentes", "asistente-catalogo", "tomas", "leer", "archivos:/listas/socios.csv", "éxito"),
        ((d + 12, 58, 3), "ingresos", "archivos", "irene", None, "ingreso", None, "éxito"),
        ((15, 22, 40), "ingresos", "puesto-1", "tomas", None, "sudo", "systemctl restart cups", "éxito"),
        ((3 * d + 18, 9, 27), "ingresos", "puesto-1", "tomas", None, "sudo", "systemctl restart cups", "éxito"),
        ((4 * d + 15, 12, 33), "ingresos", "puesto-2", "rocio", None, "sudo", "apt upgrade", "éxito"),
        ((2 * d + 14, 20, 16), "base", "catalogo", "mostrador", None, "cambiar", "libros/1482", "éxito"),
        ((3 * d + 13, 5, 52), "base", "catalogo", "asistente-catalogo", "tomas", "cambiar", "libros/1482", "éxito"),
    ]


def armar(ronda=None):
    azar = random.Random(20261109 if ronda is None else 7000 + ronda)

    def entre(a, b):  # random() da lo mismo en todas las versiones de Python
        return a + int(azar.random() * (b - a + 1))

    def uno(lista):
        return lista[entre(0, len(lista) - 1)]

    # 1. Qué problemas lleva esta semana.
    if ronda is None:
        nunca, hueco = ("ingresos", "bibliobus"), ("ingresos", "archivos", 74, 79)
        tranquilas, tarde = (50, 55), ("ingresos", "puesto-2", 110, 114, 129 * 60 + 30)
        repetido = ("flujos", "router", 111)
    else:
        pares = [(f, e) for f, e, _ in ESPERADOS]
        desde = {(f, e): d for f, e, d in ESPERADOS}
        libres = [p for p in pares if p[1] != "archivos"]
        orden = sorted(libres, key=lambda _: azar.random())
        ausente = entre(0, 4)  # 0: están todos; 1 a 4: falta uno de los problemas
        nunca = None if ausente == 1 else orden.pop()
        largo = entre(2, 9)
        par = uno([("ingresos", "archivos"), orden.pop()])
        inicio = entre(max(desde[par], 80) + 1, HORAS - largo - 4)
        hueco = None if ausente == 2 else (*par, inicio, inicio + largo)
        t = entre(3, 70)
        tranquilas = None if ausente == 3 else (t, t + entre(2, 7))
        par, largo = orden.pop(), entre(2, 6)
        inicio = entre(desde[par] + 2, HORAS - 40)
        tarde = None if ausente == 4 else (*par, inicio, inicio + largo, (inicio + largo + entre(5, 20)) * 60 + 30)
        par = orden.pop()
        repetido = (*par, entre(desde[par] + 2, HORAS - 5))

    # 2. Lo que pasó en cada equipo, y la señal de cada hora.
    renglones = {}  # sin dos hechos iguales en el mismo segundo: acá, una línea repetida es siempre un reenvío

    def anotar(hora, minuto, segundo, *resto):
        renglones[(hora * 60 + minuto, segundo, *resto)] = True

    for n, (fuente, equipo, desde_hora) in enumerate(ESPERADOS):
        for h in range(desde_hora, HORAS):
            anotar(h, 0, 2 + n, fuente, equipo, None, None, "señal", None, None)
    for h in range(HORAS):
        dia, reloj = divmod(h, 24)
        abierto = dia < 6 and 11 <= reloj < 21
        anotar(h, 10, entre(0, 30), "ingresos", "archivos", "copias", None, "ingreso", None, "éxito")
        for _ in range(entre(1, 4) if abierto else entre(0, 1)):
            destino = uno(["198.51.100.7:443", "198.51.100.22:443", "203.0.113.40:443", "192.0.2.15:123"])
            anotar(h, entre(1, 58), entre(0, 59), "flujos", "router", None, None, "conexión", destino, None)
        if not abierto:
            continue
        for equipo, cuentas in (("puesto-1", ["irene", "tomas", "mostrador"]), ("puesto-2", ["rocio", "mostrador"]),
                                ("bibliobus", ["tomas", "rocio"])):
            if azar.random() < 0.45:
                anotar(h, entre(1, 58), entre(0, 59), "ingresos", equipo, uno(cuentas), None, "ingreso", None,
                       "fallo" if azar.random() < 0.15 else "éxito")
        if azar.random() < 0.1:
            anotar(h, entre(1, 58), entre(0, 59), "ingresos", "catalogo", "irene", None, "ingreso", None, "éxito")
        if azar.random() < 0.6 and h >= 48:
            anotar(h, entre(1, 58), entre(0, 59), "base", "catalogo", uno(["mostrador", "irene", "rocio"]), None,
                   "cambiar", f"prestamos/{entre(3000, 3999)}", "éxito")
        if azar.random() < 0.5:
            anotar(h, entre(1, 58), entre(0, 59), "agente", "agentes", "asistente-catalogo", uno(["irene", "tomas", "rocio"]),
                   "leer", uno(["archivos:/listas/novedades.csv", "archivos:/listas/autores.csv"]), "éxito")
    if ronda is None:
        for (h, minuto, segundo), *resto in hechos_de_la_clase():
            anotar(h, minuto, segundo, *resto)

    # 3. Lo que llegó: se quitan los huecos, se atrasa un lote y se repite otro.
    llegados = []
    for minuto, segundo, fuente, equipo, *resto in renglones:
        h, par = minuto // 60, (fuente, equipo)
        if par == nunca or (hueco and par == hueco[:2] and hueco[2] <= h < hueco[3]):
            continue
        if tranquilas and par == ("ingresos", "archivos") and tranquilas[0] <= h < tranquilas[1] and resto[2] != "señal":
            continue
        hora = LUNES + timedelta(minutes=minuto, seconds=segundo)
        llegada = hora + timedelta(seconds=entre(2, 40))
        if tarde and par == tarde[:2] and tarde[2] <= h < tarde[3]:
            llegada = LUNES + timedelta(minutes=tarde[4], seconds=entre(0, 20))
        llegados.append((llegada, hora, fuente, equipo, *resto))
        if repetido and par == repetido[:2] and h == repetido[2]:
            llegados.append((LUNES + timedelta(hours=h + 1, minutes=20, seconds=entre(0, 5)), hora, fuente, equipo, *resto))
    llegados.sort(key=lambda r: (r[0], r[1], r[2], r[3]))

    filas, linea, primeras = [], {}, {}
    for llegada, hora, fuente, equipo, actor, en_nombre_de, accion, objeto, resultado in llegados:
        linea[fuente] = linea.get(fuente, 0) + 1
        partes = [texto(hora), equipo, accion]
        origen = DIRECCIONES[actor] if actor and equipo in ("archivos", "catalogo") else None
        partes += [f"{k}={v}" for k, v in (("cuenta", actor), ("para", en_nombre_de), ("desde", origen), ("objeto", objeto),
                                           ("resultado", resultado)) if v]
        original = " ".join(partes)
        quien = f"{fuente}.log:{linea[fuente]}"
        repite = primeras.get((fuente, original))
        primeras.setdefault((fuente, original), quien)
        filas.append((quien, texto(hora), texto(llegada), fuente, equipo, actor, en_nombre_de, accion, objeto, resultado,
                      origen, original, repite))
    return filas


def guardar(base, ronda=None):
    con = sqlite3.connect(base)
    con.executescript(ESQUEMA)
    def hora(h):
        return (LUNES + timedelta(hours=h)).strftime("%Y-%m-%dT%H")
    con.executemany("INSERT INTO esperados VALUES (?, ?, ?)", [(f, e, hora(d)) for f, e, d in ESPERADOS])
    con.executemany("INSERT INTO horas VALUES (?)", [(hora(h),) for h in range(HORAS)])
    con.executemany("INSERT INTO eventos VALUES (" + ", ".join("?" * 13) + ")", armar(ronda))
    con.commit()
    con.close()


if __name__ == "__main__":
    guardar(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)
