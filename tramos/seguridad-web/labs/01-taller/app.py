"""El taller de reparaciones. Caso ficticio, para usar solo en tu computadora."""
import secrets
import time
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request
from werkzeug.security import generate_password_hash

import agente
import informes
from apoyo import (
    CARPETA, MEDIA_HORA, abrir_sesion, antes, anotar_fallo, buscar, cerrar, conectar, crear_base,
    cuenta_con_clave, debe_esperar, despues, exigir_rol, huella, quien_entro, visibles,
)

MISMA_RESPUESTA = "Si esa cuenta existe, le dejamos un enlace en sus mensajes."


def texto(campo, largo):
    """Un campo del formulario, sin espacios de más. Si falta, sobra o está vacío, 400."""
    valor = request.form.get(campo, "").strip()
    if not 1 <= len(valor) <= largo:
        abort(400)
    return valor


def ver(reparacion, resumen=None):
    """La página de una reparación, con sus comentarios."""
    cuenta = quien_entro()
    comentarios = conectar().execute(
        "SELECT m.texto, c.nombre AS de FROM comentarios m JOIN cuentas c ON c.id = m.cuenta"
        " WHERE m.reparacion = ? ORDER BY m.id", (reparacion["numero"],),
    ).fetchall()
    if resumen:
        resumen = agente.resumir(reparacion, comentarios)
    correo = reparacion["correo"] if cuenta["rol"] != "tecnico" else None
    return render_template(
        "reparacion.html", r=reparacion, comentarios=comentarios, cuenta=cuenta, correo=correo, resumen=resumen
    )


def create_app(config=None):
    app = Flask(__name__, template_folder="plantillas", static_folder=None)
    app.config.update(
        BASE=str(CARPETA / "trabajo" / "taller.db"),
        REGISTRO=str(CARPETA / "trabajo" / "registro.jsonl"),
        MENSAJES=str(CARPETA / "trabajo" / "mensajes.txt"),
        TRUSTED_HOSTS=["127.0.0.1"],
        MAX_CONTENT_LENGTH=16 * 1024,
        # Las únicas rutas que se pueden pedir sin haber entrado.
        PUBLICAS={"entrar", "recuperar", "restablecer", "salud"},
        HASH_DE_NADIE=generate_password_hash(secrets.token_urlsafe()),
        FALLOS={},
    )
    app.config.update(config or {})
    if not Path(app.config["BASE"]).exists():
        crear_base(app.config["BASE"])
    app.before_request(antes)
    app.after_request(despues)
    app.teardown_appcontext(cerrar)

    @app.get("/")
    def lista():
        cuenta = quien_entro()
        return render_template("lista.html", cuenta=cuenta, reparaciones=visibles(cuenta))

    @app.route("/entrar", methods=["GET", "POST"])
    def entrar():
        if request.method == "GET":
            return render_template("entrar.html")
        nombre = texto("nombre", 40)
        if debe_esperar(nombre):
            return render_template("entrar.html", aviso="Demasiados intentos. Probá en un minuto."), 429
        cuenta = cuenta_con_clave(nombre, request.form.get("clave", ""))
        if cuenta is None:
            anotar_fallo(nombre)
            return render_template("entrar.html", aviso="El nombre o la contraseña no coinciden."), 401
        app.config["FALLOS"].pop(nombre, None)
        respuesta = redirect("/")
        # Sin secure porque el laboratorio usa http en 127.0.0.1. En un sitio de verdad va siempre.
        respuesta.set_cookie("sesion", abrir_sesion(cuenta["id"]), httponly=True, samesite="Lax")
        return respuesta

    @app.post("/salir")
    def salir():
        conectar().execute("DELETE FROM sesiones WHERE huella = ?", (huella(request.cookies["sesion"]),))
        conectar().commit()
        respuesta = redirect("/entrar")
        respuesta.delete_cookie("sesion")
        return respuesta

    @app.route("/recuperar", methods=["GET", "POST"])
    def recuperar():
        if request.method == "GET":
            return render_template("recuperar.html")
        cuenta = conectar().execute(
            "SELECT id, correo FROM cuentas WHERE nombre = ?", (texto("nombre", 40),)
        ).fetchone()
        if cuenta:
            token = secrets.token_urlsafe(32)
            conectar().execute(
                "INSERT INTO restablecimientos (huella, cuenta, vence) VALUES (?, ?, ?)",
                (huella(token), cuenta["id"], int(time.time()) + MEDIA_HORA),
            )
            conectar().commit()
            # En lugar de mandar un correo, lo escribe en un archivo.
            with open(app.config["MENSAJES"], "a", encoding="utf-8") as mensajes:
                mensajes.write(f"{cuenta['correo']}: http://127.0.0.1:8018/restablecer/{token}\n")
        return render_template("recuperar.html", aviso=MISMA_RESPUESTA)

    @app.route("/restablecer/<token>", methods=["GET", "POST"])
    def restablecer(token):
        pase = conectar().execute(
            "SELECT cuenta FROM restablecimientos WHERE huella = ? AND usado = 0 AND vence > ?",
            (huella(token), int(time.time())),
        ).fetchone()
        if pase is None:
            abort(404)
        if request.method == "GET":
            return render_template("restablecer.html")
        clave = request.form.get("clave", "")
        if not 15 <= len(clave) <= 200:
            return render_template("restablecer.html", aviso="Usá entre 15 y 200 caracteres."), 400
        usado = conectar().execute(
            "UPDATE restablecimientos SET usado = 1 WHERE huella = ? AND usado = 0", (huella(token),)
        )
        if usado.rowcount != 1:
            abort(404)
        conectar().execute(
            "UPDATE cuentas SET hash = ? WHERE id = ?", (generate_password_hash(clave), pase["cuenta"])
        )
        conectar().execute("DELETE FROM sesiones WHERE cuenta = ?", (pase["cuenta"],))
        conectar().commit()
        return redirect("/entrar")

    @app.route("/reparaciones/nueva", methods=["GET", "POST"])
    def nueva():
        exigir_rol("cliente")
        if request.method == "GET":
            return render_template("nueva.html")
        fila = conectar().execute(
            "INSERT INTO reparaciones (cliente, titulo, detalle) VALUES (?, ?, ?)",
            (quien_entro()["id"], texto("titulo", 80), texto("detalle", 1000)),
        )
        conectar().commit()
        return redirect(f"/reparaciones/{fila.lastrowid}")

    @app.get("/reparaciones/<int:numero>")
    def reparacion(numero):
        return ver(buscar(numero))

    @app.post("/reparaciones/<int:numero>/comentar")
    def comentar(numero):
        buscar(numero)
        conectar().execute(
            "INSERT INTO comentarios (reparacion, cuenta, texto) VALUES (?, ?, ?)",
            (numero, quien_entro()["id"], texto("texto", 500)),
        )
        conectar().commit()
        return redirect(f"/reparaciones/{numero}")

    @app.post("/reparaciones/<int:numero>/tomar")
    def tomar(numero):
        exigir_rol("tecnico")
        buscar(numero)
        fila = conectar().execute(
            "UPDATE reparaciones SET tecnico = ?, estado = 'en curso' WHERE numero = ? AND tecnico IS NULL",
            (quien_entro()["id"], numero),
        )
        conectar().commit()
        if fila.rowcount != 1:
            abort(409)
        return redirect(f"/reparaciones/{numero}")

    @app.post("/reparaciones/<int:numero>/asignar")
    def asignar(numero):
        exigir_rol("coordinacion")
        buscar(numero)
        persona = conectar().execute(
            "SELECT id FROM cuentas WHERE nombre = ? AND rol = 'tecnico'", (texto("tecnico", 40),)
        ).fetchone()
        costo = request.form.get("costo", type=int)
        if persona is None or costo is None or not 0 <= costo <= 10_000_000:
            abort(400)
        conectar().execute(
            "UPDATE reparaciones SET tecnico = ?, costo = ?, estado = 'en curso' WHERE numero = ?",
            (persona["id"], costo, numero),
        )
        conectar().commit()
        return redirect(f"/reparaciones/{numero}")

    @app.post("/reparaciones/<int:numero>/estado")
    def estado(numero):
        exigir_rol("tecnico")
        buscar(numero)
        nuevo = texto("estado", 20)
        if nuevo not in ("en curso", "lista"):
            abort(400)
        fila = conectar().execute(
            "UPDATE reparaciones SET estado = ? WHERE numero = ? AND tecnico = ?",
            (nuevo, numero, quien_entro()["id"]),
        )
        conectar().commit()
        if fila.rowcount != 1:
            abort(403)
        return redirect(f"/reparaciones/{numero}")

    @app.post("/reparaciones/<int:numero>/resumir")
    def resumir(numero):
        return ver(buscar(numero), resumen=True)

    informes.agregar(app)
    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=8018, debug=False)
