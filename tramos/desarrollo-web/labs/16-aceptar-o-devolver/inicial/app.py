"""Las rutas: qué función atiende cada pedido. / The routes: which function handles each request."""
import os

from flask import Flask, abort, g, redirect, render_template, request, url_for

import base
import permisos
import reglas
import sesiones


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.path.join(app.root_path, "arreglos.db")
    app.config.update(config or {})
    base.registrar(app)

    @app.before_request
    def controlar():
        """Corre antes de cada pedido. / Runs before every request."""
        if request.endpoint is None or request.endpoint in permisos.PUBLICAS:
            return None  # si ninguna ruta coincide, Flask contesta 404 / if no route matches, Flask answers 404
        g.persona = sesiones.persona()
        if g.persona is None:
            return redirect(url_for("entrar"), code=303)
        accion = permisos.ACCIONES.get(request.endpoint)
        if accion is None:
            abort(403, description="Esa ruta no figura en la lista de permisos.")
        # Una ruta con número habla de un arreglo: acá no se sabe cuál. Pregunta la función.
        # A route with a number is about one repair: here we don't know which. The function asks.
        if not request.view_args and not permisos.puede(g.persona, accion):
            abort(403, description="Tu cuenta no puede hacer eso.")
        return None

    @app.get("/arreglos")
    def ver_lista():
        return render_template("lista.html", arreglos=permisos.visibles(),
                               carga=permisos.puede(g.persona, "cargar"))

    @app.get("/arreglos/nuevo")
    def ver_formulario():
        return render_template("nuevo.html", datos={}, errores={}, sectores=reglas.SECTORES)

    @app.post("/arreglos")
    def cargar_arreglo():
        datos = reglas.limpiar(request.form)
        errores = reglas.buscar_errores(datos)
        if errores:
            pagina = render_template("nuevo.html", datos=datos, errores=errores, sectores=reglas.SECTORES)
            return pagina, 422
        base.guardar(datos, g.persona["id"])
        return redirect(url_for("ver_lista"), code=303)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        arreglo = permisos.pedir_arreglo(numero)
        return render_template("detalle.html", arreglo=arreglo, estados=reglas.ESTADOS,
                               cambia=permisos.puede(g.persona, "cambiar", arreglo))

    @app.post("/arreglos/<int:numero>/estado")
    def cambiar_arreglo(numero):
        permisos.pedir_arreglo(numero, "cambiar")
        estado = request.form.get("estado", "")
        if estado not in reglas.ESTADOS:
            abort(422, description="Ese estado no existe.")
        base.cambiar_estado(numero, estado)
        return redirect(url_for("ver_arreglo", numero=numero), code=303)

    @app.route("/entrar", methods=["GET", "POST"])
    def entrar():
        if request.method == "GET":
            return render_template("entrar.html", aviso="")
        token = sesiones.entrar(request.form.get("usuario", ""), request.form.get("clave", ""))
        if token is None:
            return render_template("entrar.html", aviso="La cuenta o la contraseña no coinciden."), 422
        respuesta = redirect(url_for("ver_lista"), code=303)
        respuesta.set_cookie(sesiones.COOKIE, token, httponly=True, samesite="Lax")
        return respuesta

    @app.post("/salir")
    def salir():
        sesiones.cerrar()
        respuesta = redirect(url_for("entrar"), code=303)
        respuesta.delete_cookie(sesiones.COOKIE, httponly=True, samesite="Lax")
        return respuesta

    @app.get("/estado")
    def ver_estado():
        return {"estado": "bien"}

    return app
