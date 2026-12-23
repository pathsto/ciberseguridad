"""La API: lo mismo que las páginas, para un programa. / The API: the same as the pages, for a program."""
from flask import abort, g, jsonify, request, url_for
from werkzeug.exceptions import HTTPException

from base import buscar_arreglo, cambiar_estado, guardar_arreglo
from permisos import pedir_arreglo, visibles
from reglas import ESTADOS, buscar_errores, limpiar


def agregar_api(app):
    @app.errorhandler(HTTPException)
    def contestar_error(error):
        """En la API, un error sale en JSON; en una página, queda como estaba.
        In the API an error comes out as JSON; on a page it stays as it was."""
        if not request.path.startswith("/api/"):
            return error
        respuesta = error.get_response()  # conserva el código y las cabeceras / keeps code and headers
        respuesta.data = app.json.dumps({"error": error.description})
        respuesta.content_type = "application/json"
        return respuesta

    # Escribí acá tus cuatro rutas. / Write your four routes here.
