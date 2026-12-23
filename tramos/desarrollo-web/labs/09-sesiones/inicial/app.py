import os

from flask import Flask, abort, redirect, render_template, request

import base
import cuentas
import sesiones

AVISO = "La cuenta o la contraseña no coinciden."


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.path.join(app.root_path, "arreglos.db")
    app.config["MINUTOS_DE_SESION"] = 480
    app.config.update(config or {})
    base.registrar(app)
    cuentas.registrar(app)

    # Parte 4: hoy estas dos rutas le contestan a cualquiera.
    @app.get("/arreglos")
    def ver_lista():
        filas = base.conexion().execute(
            "SELECT id, titulo, estado FROM arreglos ORDER BY creado_en DESC, id DESC"
        ).fetchall()
        return render_template("lista.html", arreglos=filas)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        fila = base.conexion().execute(
            "SELECT titulo, detalle, sector, estado, creado_en FROM arreglos WHERE id = ?",
            (numero,),
        ).fetchone()
        if fila is None:
            abort(404, description="Ese arreglo no está en la base.")
        return render_template("detalle.html", arreglo=fila)

    @app.get("/entrar")
    def ver_entrada():
        return render_template("entrar.html")

    # Parte 3: falta POST /entrar.

    # Parte 4: falta POST /salir.

    return app
