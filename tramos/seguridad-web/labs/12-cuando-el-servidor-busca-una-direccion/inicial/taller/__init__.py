"""El taller de reparaciones. create_app arma la aplicación con la configuración que le den.

Flask se importa adentro: así explorar.py puede usar enlaces.py y red.py sin tenerlo.
"""


def create_app(config=None):
    from datetime import date

    from flask import Flask

    from . import base, ingreso, reparaciones, repuestos
    from .red import Red

    app = Flask(__name__)
    app.config.update(
        BASE="taller.db",
        RED=Red(),  # la red simulada: esta aplicación no se conecta a ningún lado
        HOY=date.today,
        COOKIE_SEGURA=True,
        MAX_CONTENT_LENGTH=64 * 1024,
    )
    app.config.update(config or {})
    app.teardown_appcontext(base.cerrar)
    app.register_blueprint(ingreso.rutas)
    app.register_blueprint(reparaciones.rutas)
    app.register_blueprint(repuestos.rutas)
    return app
