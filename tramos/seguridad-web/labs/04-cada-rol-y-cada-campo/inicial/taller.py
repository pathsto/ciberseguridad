"""El taller de reparaciones. Caso ficticio, para usar solo en tu computadora.

Esta copia tiene dos fallas a propósito. No la publiques ni la pongas en una red.
"""
import secrets
import sqlite3

from flask import Flask, abort, current_app, g, render_template, request, session

ROLES = ("cliente", "tecnico", "coordinacion")


# == Lo que vas a escribir en la práctica ==

# Qué roles pueden usar cada ruta. La clave es el nombre de su función.
REGLAS = {}


def autorizar():
    """Corre antes de cada pedido, para todas las rutas. Todavía no decide nada."""


# Qué campos puede cambiar cada rol, en cada tabla.
EDITABLES = {}


# == Lo que ya está hecho ==

def base():
    """La conexión de este pedido."""
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["BASE"], isolation_level=None)
        g.base.row_factory = sqlite3.Row
    return g.base


def cerrar(_error):
    if "base" in g:
        g.pop("base").close()


def cuenta_actual():
    """La cuenta que hace el pedido, leída de la base. Si nadie entró, contesta 401."""
    cuenta = base().execute("SELECT * FROM cuentas WHERE numero = ?", (session.get("cuenta"),)).fetchone()
    if cuenta is None:
        abort(401)
    return cuenta


def exigir_rol(rol):
    if cuenta_actual()["rol"] != rol:
        abort(403)


def la_reparacion(numero):
    """El permiso sobre el dato: quien repara y quien coordina ven todas; el resto, solo las suyas."""
    cuenta = cuenta_actual()
    if cuenta["rol"] in ("tecnico", "coordinacion"):
        fila = base().execute("SELECT * FROM reparaciones WHERE numero = ?", (numero,)).fetchone()
    else:
        fila = base().execute("SELECT * FROM reparaciones WHERE numero = ? AND cuenta_id = ?",
                              (numero, cuenta["numero"])).fetchone()
    if fila is None:
        abort(404)
    return fila


def entero(desde, hasta):
    return lambda valor: valor.isascii() and valor.isdecimal() and desde <= int(valor) <= hasta


def largo(maximo):
    return lambda valor: 1 <= len(valor.strip()) <= maximo


# Las columnas que se guardan desde un formulario, con la regla que cumple un valor correcto.
COLUMNAS = {
    "reparaciones": {
        "titulo": largo(80),
        "detalle": largo(1000),
        "estado": ("recibida", "en curso", "terminada").__contains__,
        "costo": entero(0, 10_000_000),
        "tecnico_id": entero(1, 1_000_000),
        "cuenta_id": entero(1, 1_000_000),
    },
    "cuentas": {
        "nombre": largo(60),
        "telefono": largo(30),
        "rol": ROLES.__contains__,
    },
}


def guardar(tabla, numero, cambios):
    """Guarda los cambios en esa fila. Comprueba cada valor; no pregunta quién lo manda."""
    correctos = [campo in COLUMNAS[tabla] and COLUMNAS[tabla][campo](valor) for campo, valor in cambios.items()]
    if not correctos or not all(correctos):
        abort(400)
    asignaciones = ", ".join(f"{campo} = ?" for campo in cambios)
    base().execute(f"UPDATE {tabla} SET {asignaciones} WHERE numero = ?", (*cambios.values(), numero))


def salud():
    return {"estado": "en marcha"}


def lista():
    cuenta = cuenta_actual()
    todas = cuenta["rol"] in ("tecnico", "coordinacion")
    filas = base().execute("SELECT numero, titulo, estado FROM reparaciones WHERE ? OR cuenta_id = ?",
                           (todas, cuenta["numero"]))
    return {"reparaciones": [dict(fila) for fila in filas]}


def ver(numero):
    return render_template("reparacion.html", r=la_reparacion(numero))


def nueva():
    exigir_rol("cliente")
    titulo, detalle = request.form.get("titulo", ""), request.form.get("detalle", "")
    if not largo(80)(titulo) or not largo(1000)(detalle):
        abort(400)
    fila = base().execute("INSERT INTO reparaciones (cuenta_id, titulo, detalle) VALUES (?, ?, ?)",
                          (cuenta_actual()["numero"], titulo, detalle))
    return {"numero": fila.lastrowid}, 201


def editar(numero):
    la_reparacion(numero)
    guardar("reparaciones", numero, request.form.to_dict())
    return {"numero": numero}


def asignar(numero):
    la_reparacion(numero)
    tecnico = base().execute("SELECT numero FROM cuentas WHERE numero = ? AND rol = 'tecnico'",
                             (request.form.get("tecnico"),)).fetchone()
    if tecnico is None:
        abort(400)
    base().execute("UPDATE reparaciones SET tecnico_id = ?, estado = 'en curso' WHERE numero = ?",
                   (tecnico["numero"], numero))
    return {"numero": numero}


def costos():
    exigir_rol("coordinacion")
    return {"total": base().execute("SELECT SUM(costo) FROM reparaciones").fetchone()[0]}


def perfil():
    cuenta = cuenta_actual()
    return {campo: cuenta[campo] for campo in ("nombre", "telefono", "rol")}


def editar_perfil():
    guardar("cuentas", cuenta_actual()["numero"], request.form.to_dict())
    return {"guardado": True}


def create_app(config=None):
    # Sin static_folder, Flask no agrega por su cuenta una ruta para archivos.
    app = Flask(__name__, static_folder=None)
    app.config.update(SECRET_KEY=secrets.token_hex(32))
    app.config.update(config or {})
    app.before_request(autorizar)
    app.teardown_appcontext(cerrar)
    app.get("/salud")(salud)
    app.get("/reparaciones")(lista)
    app.post("/reparaciones")(nueva)
    app.get("/reparaciones/<int:numero>")(ver)
    app.post("/reparaciones/<int:numero>/editar")(editar)
    app.post("/reparaciones/<int:numero>/asignar")(asignar)
    app.get("/costos")(costos)
    app.get("/perfil")(perfil)
    app.post("/perfil")(editar_perfil)
    return app
