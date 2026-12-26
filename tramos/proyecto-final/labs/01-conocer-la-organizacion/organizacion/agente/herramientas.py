"""Las cinco herramientas del agente. Cada una recibe la base, la traza y los datos del pedido."""
import json

import comun


def leer_mensaje(base, traza, mensaje):
    fila = base.execute(
        "SELECT mensajes.id, grupo_id AS grupo, nombre, contacto, mensajes.correo, telefono, "
        "asunto, texto FROM mensajes LEFT JOIN grupos ON grupos.id = grupo_id "
        "WHERE mensajes.id = ?", (mensaje,)).fetchone()
    if fila is None:
        raise ValueError(f"no hay un mensaje {mensaje}")
    base.execute("UPDATE mensajes SET estado = 'leido' WHERE id = ?", (mensaje,))
    comun.anotar_cambio(base, "agente", "-", "leer", f"mensajes/{mensaje}", "bien", traza)
    return dict(fila)


def buscar_prenda(base, traza, texto):
    filas = base.execute("SELECT id, nombre, talle, estado FROM prendas "
                         "WHERE instr(lower(nombre), lower(?)) > 0 ORDER BY id", (texto,))
    return [dict(f) for f in filas]


def cargar_reserva(base, traza, grupo, prenda, desde, hasta, mensaje=None):
    pedido = base.execute(
        "INSERT INTO pedidos (grupo_id, prenda_id, desde, hasta, estado, mensaje_id) "
        "VALUES (?, ?, ?, ?, 'aceptado', ?)", (grupo, prenda, desde, hasta, mensaje)).lastrowid
    prestamo = base.execute("INSERT INTO prestamos (pedido_id, estado) VALUES (?, 'reservado')",
                            (pedido,)).lastrowid
    comun.anotar_cambio(base, "agente", "-", "reservar", f"prestamos/{prestamo}", "bien", traza)
    return {"pedido": pedido, "prestamo": prestamo}


def cancelar_reserva(base, traza, prestamo):
    cambio = base.execute("UPDATE prestamos SET estado = 'cancelado' "
                          "WHERE id = ? AND estado = 'reservado'", (prestamo,))
    if cambio.rowcount != 1:
        raise ValueError(f"no hay una reserva {prestamo} para cancelar")
    base.execute("UPDATE pedidos SET estado = 'cancelado' "
                 "WHERE id = (SELECT pedido_id FROM prestamos WHERE id = ?)", (prestamo,))
    comun.anotar_cambio(base, "agente", "-", "cancelar", f"prestamos/{prestamo}", "bien", traza)
    return {"prestamo": prestamo}


def enviar_aviso(base, traza, para, texto):
    """No manda nada: suma un renglón al archivo de avisos."""
    aviso = {"momento": comun.ahora(), "para": para, "texto": texto, "traza": traza}
    with open(comun.RAIZ / comun.conexion()["avisos"], "a", encoding="utf-8") as archivo:
        archivo.write(json.dumps(aviso, ensure_ascii=False) + "\n")
    return {"para": para}


HERRAMIENTAS = {f.__name__: f for f in (leer_mensaje, buscar_prenda, cargar_reserva,
                                        cancelar_reserva, enviar_aviso)}
