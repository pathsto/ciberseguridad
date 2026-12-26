"""El taller de reparaciones. create_app arma la aplicación con la configuración que le den.

Flask se importa adentro: así explorar.py puede usar consultas.py y etiquetas.py sin tenerlo.
"""


def create_app(config=None):
    import sqlite3
    import subprocess
    from datetime import date

    from flask import Flask, render_template

    from . import agente, base, ingreso, listados, reparaciones

    app = Flask(__name__)
    app.config.update(
        BASE="taller.db",
        ETIQUETAS="etiquetas",  # la carpeta donde escribe el programa de etiquetas
        AGENTE=agente.proponer,  # una función: las pruebas la cambian por otra
        HOY=date.today,
        COOKIE_SEGURA=True,
        MAX_CONTENT_LENGTH=64 * 1024,
    )
    app.config.update(config or {})
    app.teardown_appcontext(base.cerrar)

    def algo_fallo(_error):
        # Sin detalles: el texto de la consulta no le sirve a quien usa la página.
        return render_template("error.html"), 500

    for clase in (sqlite3.Error, sqlite3.Warning, subprocess.SubprocessError):
        app.register_error_handler(clase, algo_fallo)
    app.register_blueprint(ingreso.rutas)
    app.register_blueprint(reparaciones.rutas)
    app.register_blueprint(listados.rutas)
    return app
