"""La aplicación de los arreglos. / The repairs application."""
from datetime import datetime

from flask import Flask, abort, redirect, render_template, request
from werkzeug.security import check_password_hash

import base
import sesiones


def create_app(config):
    app = Flask(__name__)
    app.config.update(config)
    app.teardown_appcontext(base.cerrar)

    @app.get("/estado")
    def estado():
        # Parte 3: contesta lo mismo aunque la base no esté. / Part 3: same answer even if the database isn't there.
        return "en marcha\n"

    @app.route("/entrar", methods=["GET", "POST"])
    def entrar():
        if request.method == "GET":
            return render_template("entrar.html")
        cuentas = base.filas("SELECT id, hash_clave FROM personas WHERE usuario = ?",
                             (request.form.get("usuario", ""),))
        if not cuentas or not check_password_hash(cuentas[0]["hash_clave"], request.form.get("clave", "")):
            return render_template("entrar.html", error="La cuenta o la contraseña no coinciden."), 422
        respuesta = redirect("/arreglos", 303)
        # Parte 2: secure está fijo. / Part 2: secure is fixed.
        respuesta.set_cookie(sesiones.COOKIE, sesiones.abrir(cuentas[0]["id"]),
                             secure=False, httponly=True, samesite="Lax")
        return respuesta

    @app.post("/salir")
    def salir():
        sesiones.cerrar()
        respuesta = redirect("/entrar", 303)
        respuesta.delete_cookie(sesiones.COOKIE)
        return respuesta

    @app.get("/arreglos")
    def ver_lista():
        persona = sesiones.con_sesion()
        arreglos = base.filas("SELECT * FROM arreglos WHERE ? = 'mantenimiento' OR creado_por = ?"
                              " ORDER BY creado_en DESC, id DESC", (persona["rol"], persona["id"]))
        return render_template("lista.html", persona=persona, arreglos=arreglos)

    @app.get("/arreglos/nuevo")
    def formulario():
        return render_template("nuevo.html", persona=sesiones.con_sesion(), datos={})

    @app.post("/arreglos")
    def crear():
        persona = sesiones.con_sesion()
        datos = {campo: request.form.get(campo, "").strip() for campo in ("titulo", "detalle", "sector")}
        if not all(datos.values()) or len(datos["titulo"]) > 80 or len(datos["detalle"]) > 500:
            return render_template("nuevo.html", persona=persona, datos=datos,
                                   error="Completá los tres campos: título hasta 80 letras, detalle hasta 500."), 422
        base.guardar("INSERT INTO arreglos (titulo, detalle, sector, creado_por, creado_en) VALUES (?, ?, ?, ?, ?)",
                     (*datos.values(), persona["id"], datetime.now().strftime("%Y-%m-%d %H:%M")))
        return redirect("/arreglos", 303)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        persona = sesiones.con_sesion()
        arreglos = base.filas("SELECT * FROM arreglos WHERE id = ? AND (? = 'mantenimiento' OR creado_por = ?)",
                              (numero, persona["rol"], persona["id"]))
        if not arreglos:
            abort(404, description="No hay un arreglo con ese número.")
        return render_template("detalle.html", persona=persona, arreglo=arreglos[0])

    return app
