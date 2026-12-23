"""Dos rutas que se sumaron después, para trabajos de la oficina."""
from flask import jsonify

from apoyo import conectar


def exportar():
    filas = conectar().execute(
        "SELECT r.numero, c.nombre AS cliente, c.correo, r.titulo, r.estado, r.costo"
        " FROM reparaciones r JOIN cuentas c ON c.id = r.cliente ORDER BY r.numero"
    ).fetchall()
    return jsonify([dict(fila) for fila in filas])


def salud():
    conectar().execute("SELECT 1 FROM cuentas LIMIT 1").fetchone()
    return jsonify(base="responde")


def agregar(app):
    app.add_url_rule("/exportar", view_func=exportar)
    app.add_url_rule("/salud", view_func=salud)
