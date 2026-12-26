"""Las cabeceras de seguridad que salen con cada respuesta."""


def instalar(app):
    @app.after_request
    def poner(respuesta):
        respuesta.headers["Content-Security-Policy"] = (
            "default-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'")
        respuesta.headers["X-Content-Type-Options"] = "nosniff"
        respuesta.headers["Referrer-Policy"] = "same-origin"
        return respuesta
