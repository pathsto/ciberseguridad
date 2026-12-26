"""El taller de reparaciones. create_app arma la aplicación con la configuración que le den."""
from datetime import date
from time import time

from flask import Flask, render_template

from . import base, fotos, ingreso, listados, reparaciones

MODULOS = (ingreso, reparaciones, listados, fotos)


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        BASE="taller.db",
        REGISTRO="registro.jsonl",
        HOY=date.today,  # funciones: las pruebas las cambian por un día y un reloj fijos
        AHORA=time,
        CONSULTAR=listados.sin_conexion,  # quién le pregunta un precio a un proveedor
        COOKIE_SEGURA=True,
        MAX_CONTENT_LENGTH=256 * 1024,
    )
    app.config.update(config or {})
    app.extensions["mensajes"] = []  # los correos simulados: (cuenta, código)
    app.jinja_env.tests["web"] = reparaciones.es_web
    app.teardown_appcontext(base.cerrar)
    for modulo in MODULOS:
        app.register_blueprint(modulo.rutas)

    @app.errorhandler(500)
    def algo_fallo(error):
        return render_template("aviso.html", texto="Algo falló y no pudimos terminar."), 500

    return app
