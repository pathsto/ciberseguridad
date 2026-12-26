import os
from datetime import datetime

from flask import Flask, abort, redirect, render_template, request
from werkzeug.security import check_password_hash

import base
import sesiones
from permisos import PUBLICA, RUTAS, SOBRE_UN_ARREGLO, puede

ESTADOS = ("nuevo", "en_curso", "cerrado")
NO_ESTA = "No hay un arreglo con ese número."


def pedir_arreglo(persona, accion, numero):
    """Trae un arreglo de la base. / Fetches a repair from the database."""
    # Parte 4: todavía no pregunta si esa persona puede. / Part 4: it doesn't ask yet whether that person may.
    encontrados = base.filas("SELECT * FROM arreglos WHERE id = ?", (numero,))
    if not encontrados:
        abort(404, description=NO_ESTA)
    return encontrados[0]


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.path.join(app.root_path, "arreglos.db")
    app.config.update(config or {})
    app.teardown_appcontext(base.cerrar)

    @app.before_request
    def controlar():
        # Parte 5: todavía no controla nada. / Part 5: it doesn't check anything yet.
        return None

    @app.get("/estado")
    def estado():
        return "en marcha\n"

    @app.route("/entrar", methods=["GET", "POST"])
    def entrar():
        if request.method == "GET":
            return render_template("entrar.html")
        cuentas = base.filas("SELECT id, hash_clave FROM personas WHERE usuario = ?",
                             (request.form.get("usuario", ""),))
        if not cuentas or not check_password_hash(cuentas[0]["hash_clave"], request.form.get("clave", "")):
            return render_template("entrar.html", error="El usuario o la contraseña no coinciden."), 422
        respuesta = redirect("/arreglos", 303)
        respuesta.set_cookie(sesiones.COOKIE, sesiones.abrir(cuentas[0]["id"]), httponly=True, samesite="Lax")
        return respuesta

    @app.post("/salir")
    def salir():
        sesiones.con_sesion()
        sesiones.cerrar()
        respuesta = redirect("/entrar", 303)
        respuesta.delete_cookie(sesiones.COOKIE)
        return respuesta

    @app.get("/arreglos")
    def ver_lista():
        persona = sesiones.con_sesion()
        arreglos = base.filas("SELECT * FROM arreglos ORDER BY creado_en DESC, id DESC")
        return render_template("lista.html", persona=persona, arreglos=arreglos)

    @app.get("/arreglos/nuevo")
    def ver_formulario():
        return render_template("nuevo.html", persona=sesiones.con_sesion(), datos={})

    @app.post("/arreglos")
    def cargar_arreglo():
        persona = sesiones.con_sesion()
        datos = {campo: request.form.get(campo, "").strip() for campo in ("titulo", "detalle", "sector")}
        if not all(datos.values()) or len(datos["titulo"]) > 80 or len(datos["detalle"]) > 500:
            return render_template("nuevo.html", persona=persona, datos=datos,
                                   error="Completá los tres campos: título hasta 80 letras, detalle hasta 500."), 422
        nuevo = base.guardar("INSERT INTO arreglos (titulo, detalle, sector, creado_por, creado_en)"
                             " VALUES (?, ?, ?, ?, ?)",
                             (*datos.values(), persona["id"], datetime.now().strftime("%Y-%m-%d %H:%M")))
        return redirect(f"/arreglos/{nuevo.lastrowid}", 303)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        persona = sesiones.con_sesion()
        arreglo = pedir_arreglo(persona, "ver", numero)
        return render_template("detalle.html", persona=persona, arreglo=arreglo)

    @app.post("/arreglos/<int:numero>/estado")
    def cambiar_estado(numero):
        persona = sesiones.con_sesion()
        pedir_arreglo(persona, "cambiar_estado", numero)
        nuevo = request.form.get("estado")
        if nuevo not in ESTADOS:
            abort(422, description="El estado es nuevo, en_curso o cerrado.")
        base.guardar("UPDATE arreglos SET estado = ? WHERE id = ?", (nuevo, numero))
        return redirect(f"/arreglos/{numero}", 303)

    return app
