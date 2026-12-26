from flask import Flask, abort, redirect, render_template, request

import base
from reglas import SECTORES, limpiar, revisar


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(DATABASE=base.ARCHIVO)
    app.config.update(config or {})
    app.teardown_appcontext(base.cerrar)

    @app.get("/arreglos")
    def ver_lista():
        return render_template("lista.html", arreglos=base.listar())

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        arreglo = base.buscar(numero)
        if arreglo is None:
            abort(404, description="Ese arreglo no está en la base.")
        return render_template("detalle.html", arreglo=arreglo)

    @app.get("/arreglos/nuevo")
    def ver_formulario():
        return render_template("nuevo.html", datos={}, errores={}, sectores=SECTORES)

    # Sin reglas: guarda lo que llegue. En la parte 4 la cambiás.
    # No rules: it saves whatever arrives. You change it in part 4.
    @app.post("/arreglos")
    def guardar():
        datos = {campo: request.form.get(campo) for campo in ("titulo", "detalle", "sector")}
        base.guardar(datos)
        return render_template("lista.html", arreglos=base.listar())

    return app
