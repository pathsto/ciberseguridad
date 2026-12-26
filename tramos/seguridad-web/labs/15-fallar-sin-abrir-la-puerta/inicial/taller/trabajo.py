"""Terminar una reparación: son tres cambios en la base."""


def terminar(con, reparacion, cuenta):
    """La marca como terminada, deja un comentario y descuenta el repuesto que se usó."""
    numero, tipo = reparacion["id"], reparacion["tipo"]
    con.execute("UPDATE reparaciones SET estado = 'terminada' WHERE id = ?", (numero,))
    con.commit()
    con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, ?, ?)",
                (numero, cuenta["id"], "Lista para retirar."))
    con.commit()
    # Una revisión no usa repuestos: no tiene fila en esa tabla y esto no cambia nada.
    con.execute("UPDATE repuestos SET cantidad = cantidad - 1 WHERE tipo = ?", (tipo,))
    con.commit()
