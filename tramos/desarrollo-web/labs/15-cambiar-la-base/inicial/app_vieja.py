"""La aplicación antes del cambio: no sabe que existe la prioridad.
The application before the change: it doesn't know that priority exists.

Tiene solo lo que hace falta para esta prueba: le faltan las cuentas y los permisos.
It has only what this test needs: accounts and permissions are missing.
"""
import sqlite3

from flask import Flask, current_app, g, redirect, render_template, request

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
            "SELECT id, titulo, sector, estado FROM arreglos ORDER BY id DESC"
        ).fetchall()
        return render_template("lista_vieja.html", arreglos=filas)

    @app.post("/arreglos")
    def cargar():
        titulo, detalle, sector = (request.form.get(c, "").strip() for c in ("titulo", "detalle", "sector"))
        if not (titulo and detalle and sector):
            return "Falta un dato.", 422
        conexion().execute(
            "INSERT INTO arreglos (titulo, detalle, sector, creado_por, creado_en)"
            " VALUES (?, ?, ?, ?, datetime('now'))",
            (titulo, detalle, sector, PERSONA),
        )
        conexion().commit()
        return redirect("/arreglos", code=303)

    return app
