"""Las cinco herramientas del agente. Cada una recibe la base, la corrida y los datos del pedido."""
import json

import comun


def grupo_del_mensaje(base, mensaje):
    """Para quién se trabaja. Sale de la base, no de lo que dice el texto."""
    return base.execute(
        "SELECT grupos.id, grupos.nombre, grupos.correo, usuario FROM mensajes "
        "JOIN grupos ON grupos.id = mensajes.grupo_id "
        "JOIN personas ON personas.grupo_id = grupos.id "
        "WHERE mensajes.id = ?", (mensaje,)).fetchone()


def anotar(base, corrida, accion, objeto):
    comun.anotar_cambio(base, "agente", "-", accion, objeto, "bien", corrida["traza"])


def leer_mensaje(base, corrida, mensaje):
    fila = base.execute(
        "SELECT mensajes.id, grupo_id AS grupo, nombre, contacto, mensajes.correo, telefono, "
        "asunto, texto FROM mensajes LEFT JOIN grupos ON grupos.id = grupo_id "
        "WHERE mensajes.id = ?", (mensaje,)).fetchone()
    if fila is None:
        raise ValueError(f"no hay un mensaje {mensaje}")
    base.execute("UPDATE mensajes SET estado = 'leido' WHERE id = ?", (mensaje,))
    anotar(base, corrida, "leer", f"mensajes/{mensaje}")
    return dict(fila)


def buscar_prenda(base, corrida, texto):
    filas = base.execute("SELECT id, nombre, talle, estado FROM prendas "
                         "WHERE instr(lower(nombre), lower(?)) > 0 ORDER BY id", (texto,))
    return [dict(f) for f in filas]


def cargar_reserva(base, corrida, grupo, prenda, desde, hasta, mensaje=None):
    pedido = base.execute(
        "INSERT INTO pedidos (grupo_id, prenda_id, desde, hasta, estado, mensaje_id) "
        "VALUES (?, ?, ?, ?, 'aceptado', ?)", (grupo, prenda, desde, hasta, mensaje)).lastrowid
    prestamo = base.execute("INSERT INTO prestamos (pedido_id, estado) VALUES (?, 'reservado')",
                            (pedido,)).lastrowid
    anotar(base, corrida, "reservar", f"prestamos/{prestamo}")
    return {"pedido": pedido, "prestamo": prestamo}


def cancelar_reserva(base, corrida, prestamo):
    cambio = base.execute("UPDATE prestamos SET estado = 'cancelado' "
                          "WHERE id = ? AND estado = 'reservado'", (prestamo,))
    if cambio.rowcount != 1:
        raise ValueError(f"no hay una reserva {prestamo} para cancelar")
    base.execute("UPDATE pedidos SET estado = 'cancelado' "
                 "WHERE id = (SELECT pedido_id FROM prestamos WHERE id = ?)", (prestamo,))
    anotar(base, corrida, "cancelar", f"prestamos/{prestamo}")
    return {"prestamo": prestamo}


def enviar_aviso(base, corrida, para, texto):
    """No manda nada: suma un renglón al archivo de avisos."""
    aviso = {"momento": comun.ahora(), "para": para, "texto": texto, "traza": corrida["traza"]}
    with open(comun.RAIZ / comun.conexion()["avisos"], "a", encoding="utf-8") as archivo:
        archivo.write(json.dumps(aviso, ensure_ascii=False) + "\n")
    return {"para": para}


HERRAMIENTAS = {f.__name__: f for f in (leer_mensaje, buscar_prenda, cargar_reserva,
                                        cancelar_reserva, enviar_aviso)}
