from flask import Flask, abort, render_template

from datos import ARREGLOS


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(config or {})

    # Write your two routes here: /arreglos and /arreglos/<number>.

    # Given route, to compare in part 5. It has a flaw on purpose.
    @app.get("/pegado/<int:numero>")
    def ver_pegado(numero):
        for arreglo in ARREGLOS:
            if arreglo["id"] == numero:
                return "<!doctype html>\n<p>" + arreglo["titulo"] + "</p>\n"
        abort(404)

    return app
