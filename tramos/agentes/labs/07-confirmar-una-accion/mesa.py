# La mesa de ayuda de una cooperativa ficticia: su base, sus tres herramientas y un reloj simulado.
# No hace falta cambiar este archivo. Ningún aviso sale de tu computadora.
import json
import os
import sqlite3
import sys

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mesa.db")


def abrir():
    if not os.path.exists(BASE):
        sys.exit("Todavía no hay una corrida. Empezá una con: python3 agente.py empezar aviso")
    con = sqlite3.connect(BASE)
    con.row_factory = sqlite3.Row
    return con


def cambiar(orden, valores=()):
    """Hace un cambio, lo guarda y devuelve el cursor."""
    con = abrir()
    try:
        with con:
            return con.execute(orden, valores)
    finally:
        con.close()


def leer(orden, valores=()):
    con = abrir()
    try:
        return con.execute(orden, valores).fetchall()
    finally:
        con.close()


def crear_base():
    """Arma mesa.db de cero: cuatro equipos, una tarea, ningún aviso, y son las 10:00."""
    con = sqlite3.connect(BASE)
    con.executescript("""
        DROP TABLE IF EXISTS equipos; DROP TABLE IF EXISTS tareas; DROP TABLE IF EXISTS avisos;
        DROP TABLE IF EXISTS confirmaciones; DROP TABLE IF EXISTS corrida; DROP TABLE IF EXISTS reloj;
        CREATE TABLE equipos (id TEXT PRIMARY KEY, area TEXT);
        CREATE TABLE tareas (id INTEGER PRIMARY KEY, equipo TEXT, accion TEXT);
        CREATE TABLE avisos (id INTEGER PRIMARY KEY, area TEXT, texto TEXT);
        CREATE TABLE confirmaciones (numero INTEGER PRIMARY KEY, herramienta TEXT, argumentos TEXT,
            vence INTEGER, respuesta TEXT, usada INTEGER);
        CREATE TABLE corrida (guion TEXT, mensajes TEXT);
        CREATE TABLE reloj (minuto INTEGER);
        INSERT INTO equipos VALUES ('E-1', 'Depósito'), ('E-2', 'Administración'),
            ('E-3', 'Recepción'), ('E-4', 'Compras');
        INSERT INTO tareas VALUES (1, 'E-2', 'revisar');
        INSERT INTO reloj VALUES (600);
    """)
    con.commit()
    con.close()


# --- El reloj. Cuenta minutos desde la medianoche: 600 son las 10:00. Solo avanza con reloj.py.

def ahora():
    return leer("SELECT minuto FROM reloj")[0]["minuto"]


def hora(minuto):
    return f"{minuto // 60:02d}:{minuto % 60:02d}"


# --- Las tres herramientas.

def buscar_equipo(equipo):
    """Lee. No cambia nada."""
    filas = leer("SELECT area FROM equipos WHERE id = ?", (equipo,))
    return {"equipo": equipo, "area": filas[0]["area"]} if filas else {"error": f"no existe el equipo {equipo}"}


def crear_tarea(equipo, accion):
    """Agrega una fila a la lista de la mesa de ayuda. No le avisa a nadie."""
    if not leer("SELECT id FROM equipos WHERE id = ?", (equipo,)):
        return {"error": f"no existe el equipo {equipo}. No se creó ninguna tarea"}
    return {"tarea": cambiar("INSERT INTO tareas (equipo, accion) VALUES (?, ?)", (equipo, accion)).lastrowid}


def enviar_aviso(area, texto):
    """Simulado: agrega una fila en avisos. En una mesa de verdad, el mensaje sale y no vuelve."""
    if not leer("SELECT id FROM equipos WHERE area = ?", (area,)):
        return {"error": f"no existe el área {area}. No se envió ningún aviso"}
    return {"aviso": cambiar("INSERT INTO avisos (area, texto) VALUES (?, ?)", (area, texto)).lastrowid}


FUNCIONES = {"buscar_equipo": buscar_equipo, "crear_tarea": crear_tarea, "enviar_aviso": enviar_aviso}

HERRAMIENTAS = [
    {"nombre": "buscar_equipo", "que_hace": "Dice de qué área es un equipo.", "argumentos": ["equipo"]},
    {"nombre": "crear_tarea", "que_hace": "Anota una tarea sobre un equipo.", "argumentos": ["equipo", "accion"]},
    {"nombre": "enviar_aviso", "que_hace": "Envía un aviso a un área. No se deshace.", "argumentos": ["area", "texto"]},
]


# --- Las confirmaciones.

def guardar_confirmacion(accion):
    """Guarda lo que armó preparar(), sin respuesta y sin usar. Devuelve su número."""
    return cambiar(
        "INSERT INTO confirmaciones (herramienta, argumentos, vence, respuesta, usada) VALUES (?, ?, ?, NULL, 0)",
        (accion["herramienta"], json.dumps(accion["argumentos"], ensure_ascii=False), accion["vence"]),
    ).lastrowid


def ultima_confirmacion():
    """La más nueva, como diccionario, o None si no hay."""
    filas = leer("SELECT * FROM confirmaciones ORDER BY numero DESC LIMIT 1")
    if not filas:
        return None
    fila = dict(filas[0])
    fila["argumentos"] = json.loads(fila["argumentos"])
    fila["usada"] = bool(fila["usada"])
    return fila


def responder(numero, respuesta):
    cambiar("UPDATE confirmaciones SET respuesta = ? WHERE numero = ?", (respuesta, numero))


def marcar_usada(numero):
    """La gasta. La condición va en el UPDATE: si otro proceso la gastó antes, cambia cero filas."""
    return cambiar("UPDATE confirmaciones SET usada = 1 WHERE numero = ? AND usada = 0", (numero,)).rowcount == 1


# --- Mostrar.

def mostrar():
    print(f"Cómo quedó la base, a las {hora(ahora())}")
    for tarea in leer("SELECT * FROM tareas"):
        print(f"  tarea {tarea['id']}: {tarea['accion']} {tarea['equipo']}")
    avisos = leer("SELECT * FROM avisos")
    for aviso in avisos:
        print(f"  aviso {aviso['id']} a {aviso['area']}: {aviso['texto']}")
    if not avisos:
        print("  avisos: ninguno")
