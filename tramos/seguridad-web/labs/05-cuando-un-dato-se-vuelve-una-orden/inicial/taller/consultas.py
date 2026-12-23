"""Las cuatro listas que puede pedir un cliente. Todas tienen que mostrar solo lo suyo.

Cada función recibe la conexión y la cuenta de quien pide, y devuelve las filas. Si una
función lanza ValueError, la página contesta 400.
"""

DE_LA_CUENTA = "SELECT id, titulo, apellido, fecha, costo FROM reparaciones WHERE cliente_id = ?"


def buscar(con, cuenta_id, apellido):
    """Las reparaciones a nombre de ese apellido."""
    return con.execute(
        DE_LA_CUENTA + " AND apellido = '" + apellido + "' ORDER BY id", (cuenta_id,)).fetchall()


def ordenar(con, cuenta_id, orden):
    """Todas, en el orden que se eligió en la pantalla: fecha, titulo o costo."""
    return con.execute(DE_LA_CUENTA + " ORDER BY " + orden, (cuenta_id,)).fetchall()


def guardar_filtro(con, cuenta_id, texto):
    """Guarda un texto para volver a buscarlo en los títulos, y devuelve su número."""
    cursor = con.execute(
        "INSERT INTO filtros (cuenta_id, texto) VALUES (?, ?)", (cuenta_id, texto))
    con.commit()
    return cursor.lastrowid


def aplicar_filtro(con, cuenta_id, filtro_id):
    """Las reparaciones con ese texto en el título. None si el filtro no es de esa cuenta."""
    filtro = con.execute(
        "SELECT texto FROM filtros WHERE id = ? AND cuenta_id = ?",
        (filtro_id, cuenta_id)).fetchone()
    if filtro is None:
        return None
    return con.execute(
        DE_LA_CUENTA + " AND titulo LIKE '%" + filtro["texto"] + "%' ORDER BY id",
        (cuenta_id,)).fetchall()


def filtrar_con_agente(con, cuenta_id, propuesta):
    """Las que cumplen lo que propuso el agente: {"campo": ..., "operador": ..., "valor": ...}."""
    condicion = f"{propuesta['campo']} {propuesta['operador']} '{propuesta['valor']}'"
    return con.execute(
        DE_LA_CUENTA + " AND " + condicion + " ORDER BY id", (cuenta_id,)).fetchall()
