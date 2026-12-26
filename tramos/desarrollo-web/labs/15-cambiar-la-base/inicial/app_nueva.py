"""La aplicación después del cambio: muestra la prioridad y la guarda.
The application after the change: it shows the priority and stores it.

Tiene solo lo que hace falta para esta prueba: le faltan las cuentas y los permisos.
It has only what this test needs: accounts and permissions are missing.
"""
import sqlite3

from flask import Flask, current_app, g, redirect, render_template, request

PRIORIDADES = ("alta", "normal", "baja")
PERSONA = 1  # la pone el servidor / set by the server


def conexion():
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
        g.base.execute("PRAGMA foreign_keys = ON")
    return g.base


def cerrar(error=None):
    abierta = g.pop("base", None)
    if abierta is not None:
        abierta.close()


def create_app(config):
    app = Flask(__name__)
    app.config.update(config)
    app.teardown_appcontext(cerrar)

    @app.get("/arreglos")
    def ver_lista():
        filas = conexion().execute(
            "SELECT id, titulo, sector, estado, prioridad FROM arreglos ORDER BY id DESC"
        ).fetchall()
        return render_template("lista_nueva.html", arreglos=filas)

    @app.post("/arreglos")
    def cargar():
        titulo, detalle, sector = (request.form.get(c, "").strip() for c in ("titulo", "detalle", "sector"))
        if not (titulo and detalle and sector):
            return "Falta un dato.", 422
        prioridad = request.form.get("prioridad", "normal")
        if prioridad not in PRIORIDADES:
            return "Esa prioridad no existe.", 422
        conexion().execute(
            "INSERT INTO arreglos (titulo, detalle, sector, prioridad, creado_por, creado_en)"
            " VALUES (?, ?, ?, ?, ?, datetime('now'))",
            (titulo, detalle, sector, prioridad, PERSONA),
        )
        conexion().commit()
        return redirect("/arreglos", code=303)

    return app
