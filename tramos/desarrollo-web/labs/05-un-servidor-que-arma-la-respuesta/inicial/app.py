from flask import Flask, abort, render_template

from datos import ARREGLOS


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(config or {})

    # Escribí acá tus dos rutas: /arreglos y /arreglos/<número>.

    # Ruta dada, para comparar en la parte 5. Tiene un defecto a propósito.
    @app.get("/pegado/<int:numero>")
    def ver_pegado(numero):
        for arreglo in ARREGLOS:
            if arreglo["id"] == numero:
                return "<!doctype html>\n<p>" + arreglo["titulo"] + "</p>\n"
        abort(404)

    return app
