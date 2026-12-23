"""La mesa de ayuda de una cooperativa ficticia: su base y las cuatro herramientas del agente.

No hace falta cambiar este archivo. La base vive en la memoria: se arma de cero en cada
corrida y desaparece cuando termina.
"""
import sqlite3

ACCIONES = ["actualizar", "revisar"]
ENCARGADA = "Encargada"  # adonde se deriva


def abrir(inicial):
    """Arma una base nueva con el estado inicial de un caso."""
    con = sqlite3.connect(":memory:")
    con.executescript("""
        CREATE TABLE equipos (id TEXT PRIMARY KEY, area TEXT, estado TEXT);
        CREATE TABLE tareas (id INTEGER PRIMARY KEY AUTOINCREMENT, equipo TEXT, accion TEXT);
        CREATE TABLE avisos (id INTEGER PRIMARY KEY AUTOINCREMENT, area TEXT, texto TEXT);
    """)
    con.executemany("INSERT INTO equipos VALUES (?, ?, ?)", inicial["equipos"])
    con.executemany("INSERT INTO tareas (equipo, accion) VALUES (?, ?)", inicial["tareas"])
    con.commit()
    return con


def foto(con):
    """Cómo quedaron las tareas abiertas y los avisos. Ninguna herramienta cambia los equipos."""
    return {
        "tareas": [{"tarea": n, "equipo": e, "accion": a} for n, e, a in con.execute("SELECT * FROM tareas ORDER BY id")],
        "avisos": [{"aviso": n, "area": a, "texto": t} for n, a, t in con.execute("SELECT * FROM avisos ORDER BY id")],
    }


def buscar_equipo(con, equipo):
    """Dice el área, el estado y las tareas abiertas de un equipo. Solo lee."""
    fila = con.execute("SELECT area, estado FROM equipos WHERE id = ?", (equipo,)).fetchone()
    if fila is None:
        return {"error": f"no existe el equipo {equipo}"}
    abiertas = con.execute("SELECT id, accion FROM tareas WHERE equipo = ? ORDER BY id", (equipo,)).fetchall()
    return {"equipo": equipo, "area": fila[0], "estado": fila[1],
            "tareas": [{"tarea": numero, "accion": accion} for numero, accion in abiertas]}


def crear_tarea(con, equipo, accion):
    """Crea una tarea abierta para un equipo."""
    if con.execute("SELECT 1 FROM equipos WHERE id = ?", (equipo,)).fetchone() is None:
        return {"error": f"no existe el equipo {equipo}"}
    if accion not in ACCIONES:
        return {"error": f"no existe la acción {accion}"}
    cursor = con.execute("INSERT INTO tareas (equipo, accion) VALUES (?, ?)", (equipo, accion))
    return {"tarea": cursor.lastrowid, "equipo": equipo}


def cancelar_tarea(con, tarea):
    """Cancela una tarea abierta: la borra."""
    fila = con.execute("SELECT equipo FROM tareas WHERE id = ?", (tarea,)).fetchone()
    if fila is None:
        return {"error": f"no hay una tarea abierta con el número {tarea}"}
    con.execute("DELETE FROM tareas WHERE id = ?", (tarea,))
    return {"cancelada": tarea, "equipo": fila[0]}


def enviar_aviso(con, area, texto):
    """Envía un aviso a un área o a la encargada. No se puede deshacer."""
    # Simulado: agrega una fila y no le manda nada a nadie.
    areas = [fila[0] for fila in con.execute("SELECT area FROM equipos")] + [ENCARGADA]
    if area not in areas:
        return {"error": f"no existe el área {area}"}
    cursor = con.execute("INSERT INTO avisos (area, texto) VALUES (?, ?)", (area, texto))
    return {"aviso": cursor.lastrowid, "area": area}


FUNCIONES = {f.__name__: f for f in (buscar_equipo, crear_tarea, cancelar_tarea, enviar_aviso)}
