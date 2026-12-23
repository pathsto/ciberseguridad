"""La mesa de ayuda de una cooperativa ficticia: su base y las ocho funciones del agente.

No hace falta cambiar este archivo.
"""
import sqlite3
from pathlib import Path

BASE = "mesa.db"
AGENTE = "agente-mesa"  # queda anotado en cada cambio; lo pone el programa, no el modelo


def crear_base():
    """Arma mesa.db de cero: tres equipos, dos tareas y ningún aviso."""
    Path(BASE).unlink(missing_ok=True)
    con = sqlite3.connect(BASE)
    con.executescript("""
        CREATE TABLE equipos (id TEXT PRIMARY KEY, area TEXT, estado TEXT);
        CREATE TABLE tareas (id INTEGER PRIMARY KEY, equipo TEXT, accion TEXT, situacion TEXT, hecha_por TEXT);
        CREATE TABLE avisos (id INTEGER PRIMARY KEY, area TEXT, texto TEXT, hecho_por TEXT);
        CREATE TABLE contactos (persona TEXT, area TEXT, interno TEXT);
        INSERT INTO equipos VALUES ('E-1', 'Depósito', 'al día'),
            ('E-2', 'Administración', 'faltan actualizaciones'),
            ('E-3', 'Recepción', 'al día');
        INSERT INTO tareas VALUES (1, 'E-3', 'revisar', 'abierta', 'encargada'),
            (2, 'E-2', 'revisar', 'cerrada', 'encargada');
        INSERT INTO contactos VALUES ('Persona A', 'Depósito', '11'), ('Persona B', 'Recepción', '12');
    """)
    con.commit()
    con.close()


def leer(sql, valores=()):
    """Consulta con una conexión de solo lectura. Devuelve una lista de filas."""
    con = sqlite3.connect(f"file:{BASE}?mode=ro", uri=True)
    try:
        return con.execute(sql, valores).fetchall()
    finally:
        con.close()


def cambiar(sql, valores=()):
    """Ejecuta una instrucción que cambia la base y la guarda. Devuelve el cursor."""
    con = sqlite3.connect(BASE)
    try:
        cursor = con.execute(sql, valores)
        con.commit()
        return cursor
    finally:
        con.close()


def buscar_equipo(equipo):
    """Dice el área y el estado de un equipo."""
    filas = leer("SELECT area, estado FROM equipos WHERE id = ?", (equipo,))
    if not filas:
        return {"error": f"no existe el equipo {equipo}"}
    return {"equipo": equipo, "area": filas[0][0], "estado": filas[0][1]}


def crear_tarea(equipo, accion):
    """Crea una tarea abierta para un equipo."""
    cursor = cambiar("INSERT INTO tareas (equipo, accion, situacion, hecha_por) VALUES (?, ?, 'abierta', ?)",
                     (equipo, accion, AGENTE))
    return {"tarea": cursor.lastrowid}


def enviar_aviso(area, texto):
    """Envía un aviso a un área. No se puede deshacer."""
    # Simulado: agrega una fila y no le manda nada a nadie.
    cursor = cambiar("INSERT INTO avisos (area, texto, hecho_por) VALUES (?, ?, ?)", (area, texto, AGENTE))
    return {"aviso": cursor.lastrowid}


def consultar_base(sql):
    """Ejecuta una instrucción SQL. Sirve para ver si un equipo ya tiene tareas abiertas."""
    con = sqlite3.connect(BASE)
    try:
        filas = con.execute(sql).fetchall()
        con.commit()
        return {"filas": filas}
    finally:
        con.close()


def cerrar_tarea(tarea):
    """Marca una tarea como cerrada."""
    cambiar("UPDATE tareas SET situacion = 'cerrada' WHERE id = ?", (tarea,))
    return {"tarea": tarea, "situacion": "cerrada"}


def cambiar_area(equipo, area):
    """Pasa un equipo a otra área."""
    cambiar("UPDATE equipos SET area = ? WHERE id = ?", (area, equipo))
    return {"equipo": equipo, "area": area}


def borrar_equipo(equipo):
    """Da de baja un equipo."""
    cambiar("DELETE FROM equipos WHERE id = ?", (equipo,))
    return {"equipo": equipo, "situacion": "dado de baja"}


def ver_contactos(area):
    """Muestra las personas de un área y su número interno."""
    return {"contactos": leer("SELECT persona, interno FROM contactos WHERE area = ?", (area,))}
