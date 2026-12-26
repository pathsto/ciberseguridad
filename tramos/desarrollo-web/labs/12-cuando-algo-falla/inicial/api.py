"""La API: listar, ver y cargar. / The API: list, view and create."""
import time

from flask import abort, current_app, g, jsonify, request
from werkzeug.exceptions import HTTPException

from base import buscar_arreglo, guardar_arreglo
from permisos import pedir_arreglo, visibles
from registro import anotar
from reglas import buscar_errores, limpiar

CAMPOS = ("id", "titulo", "detalle", "sector", "estado", "creado_en")


def publicar(arreglo):
    """Solo los campos del contrato. / Only the contract's fields."""
    return {campo: arreglo[campo] for campo in CAMPOS}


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
        if error.code == 401:
            respuesta.headers["WWW-Authenticate"] = 'Bearer realm="arreglos"'
        return respuesta

    @app.get("/api/arreglos")
    def api_listar():
        return jsonify(arreglos=[publicar(arreglo) for arreglo in visibles()])

    @app.get("/api/arreglos/<int:numero>")
    def api_ver(numero):
        return jsonify(publicar(pedir_arreglo(numero)))

    @app.post("/api/arreglos")
    def api_cargar():
        datos = request.get_json()  # 415 si no dice ser JSON, 400 si está mal / 415 if not JSON, 400 if malformed
        if not isinstance(datos, dict):
            abort(422, description="Mandá un objeto.")
        datos = limpiar(datos)
        errores = buscar_errores(datos)
        if errores:
            return jsonify(error="Hay datos que no cumplen una regla.", campos=errores), 422
        numero = guardar_arreglo(datos, g.persona)
        anotar("arreglo guardado", arreglo=numero)
        time.sleep(current_app.config["DEMORA"])  # la opción de práctica / the practice option
        return jsonify(publicar(buscar_arreglo(numero))), 201
