"""La aplicación del taller de reparaciones, solo con los archivos que suben las cuentas de clientes."""
import pathlib
import secrets
import sqlite3

from flask import Flask, abort, current_app, g, request, send_file, send_from_directory, session

# Lo que el taller decidió recibir: extensión → (tipo, primeros bytes). Falta usarlo.
PERMITIDOS = {
    ".png": ("image/png", b"\x89PNG\r\n\x1a\n"),
    ".jpg": ("image/jpeg", b"\xff\xd8\xff"),
    ".jpeg": ("image/jpeg", b"\xff\xd8\xff"),
    ".pdf": ("application/pdf", b"%PDF-"),
}
IMAGENES = {"image/png", "image/jpeg"}
# La terminación del nombre con el que se descarga cada tipo.
TERMINACION = {"image/png": ".png", "image/jpeg": ".jpg", "application/pdf": ".pdf"}

# Los límites que el taller decidió, en bytes y en archivos. Falta usarlos.
MAXIMO_POR_PEDIDO = 2_000_000
CUPO_BYTES = 5_000_000
CUPO_ARCHIVOS = 10


# ---- Lo que escribís vos --------------------------------------------------

def tipo_permitido(nombre, contenido):
    """Devuelve el tipo de la lista que le toca al archivo, o None si no se acepta."""
    raise NotImplementedError("Falta escribir tipo_permitido")


# ---- Lo que ya está hecho -------------------------------------------------

def base():
    """La conexión con la base, una por pedido."""
    if "base" not in g:
        g.base = sqlite3.connect(lugar("taller.db"))
        g.base.row_factory = sqlite3.Row
    return g.base


def cuenta_actual():
    """La cuenta que entró. Sale de la sesión, nunca de lo que trae el pedido."""
    cuenta = session.get("cuenta")
    if cuenta is None:
        abort(401)
    return cuenta


def reparacion_de(cuenta, numero):
    """La reparación con ese número, solo si es de esa cuenta. Si no, None."""
    return base().execute(
        "SELECT * FROM reparaciones WHERE numero = ? AND cuenta_id = ?", (numero, cuenta)).fetchone()


def lugar(ruta):
    """Dónde queda esa ruta dentro de la carpeta de la aplicación."""
    return pathlib.Path(current_app.config["CARPETA"]).resolve() / ruta


def anotar(reparacion, cuenta, nombre, tipo, tamano, guardado):
    """Anota el archivo en la base y devuelve su número."""
    fila = base().execute(
        "INSERT INTO archivos (reparacion, cuenta_id, nombre, tipo, tamano, guardado) VALUES (?, ?, ?, ?, ?, ?)",
        (reparacion, cuenta, nombre, tipo, tamano, guardado))
    base().commit()
    return fila.lastrowid


def usado_por(cuenta):
    """Cuántos archivos subió esa cuenta y cuántos bytes suman."""
    return base().execute(
        "SELECT COUNT(*) AS archivos, COALESCE(SUM(tamano), 0) AS bytes FROM archivos WHERE cuenta_id = ?",
        (cuenta,)).fetchone()


# ---- Las rutas ------------------------------------------------------------

def subir(numero):
    """Recibe un archivo para una reparación y lo guarda."""
    cuenta = cuenta_actual()
    archivo = request.files.get("archivo")
    if archivo is None or not archivo.filename:
        abort(400)
    contenido = archivo.read()
    guardado = "publica/fotos/" + archivo.filename
    lugar(guardado).write_bytes(contenido)
    return {"archivo": anotar(numero, cuenta, archivo.filename, archivo.mimetype, len(contenido), guardado)}, 201


def devolver(numero):
    """Devuelve un archivo por su número."""
    cuenta_actual()
    fila = base().execute("SELECT * FROM archivos WHERE numero = ?", (numero,)).fetchone()
    if fila is None:
        abort(404)
    return send_file(lugar(fila["guardado"]), mimetype=fila["tipo"])


def publico(ruta):
    """Lo que ve cualquiera, sin entrar: el logo del taller."""
    return send_from_directory(lugar("publica"), ruta)


# ---- La aplicación --------------------------------------------------------

def create_app(config=None):
    app = Flask(__name__, static_folder=None)
    app.config.update(SECRET_KEY=secrets.token_hex(32), CARPETA="trabajo/taller", SESSION_COOKIE_SAMESITE="Lax",
                      TRUSTED_HOSTS=["localhost", "127.0.0.1"])
    app.config.update(config or {})

    app.add_url_rule("/reparaciones/<int(max=999999999):numero>/archivos", view_func=subir, methods=["POST"])
    app.add_url_rule("/archivos/<int(max=999999999):numero>", view_func=devolver)
    app.add_url_rule("/publico/<path:ruta>", view_func=publico)

    @app.after_request
    def cabeceras(respuesta):
        respuesta.headers["Cache-Control"] = "no-store"
        return respuesta

    @app.teardown_appcontext
    def cerrar(_error):
        conexion = g.pop("base", None)
        if conexion is not None:
            conexion.close()

    return app
