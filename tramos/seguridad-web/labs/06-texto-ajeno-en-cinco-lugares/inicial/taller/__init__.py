"""El taller de reparaciones. create_app arma la aplicación con la configuración que le den."""
from flask import Flask

from . import base, ingreso, reparaciones


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        BASE="taller.db",
        COOKIE_SEGURA=True,
        MAX_CONTENT_LENGTH=64 * 1024,
    )
    app.config.update(config or {})
    app.teardown_appcontext(base.cerrar)
    app.register_blueprint(ingreso.rutas)
    app.register_blueprint(reparaciones.rutas)
    return app
