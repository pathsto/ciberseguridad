"""La aplicación del taller de reparaciones, solo con lo que usa una cuenta de cliente."""
import csv
import io
import re
import secrets
import sqlite3

from flask import Flask, Response, abort, current_app, g, request, session


# ---- El lugar común -------------------------------------------------------

def reparaciones_de(cuenta, condicion="1 = 1", valores=()):
    """Devuelve la lista de reparaciones de esa cuenta que además cumplen la condición.

    La condición es siempre un texto escrito en este programa, con un «?» por
    cada dato. Los datos van en «valores», nunca pegados en el texto.
    """
    raise NotImplementedError("Falta escribir reparaciones_de")


# ---- Lo que usan todas las rutas ------------------------------------------

def base():
    """La conexión con la base, una por pedido."""
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["BASE"])
        g.base.row_factory = sqlite3.Row
    return g.base


def cuenta_actual():
    """La cuenta que entró. Sale de la sesión, nunca de lo que trae el pedido."""
    cuenta = session.get("cuenta")
    if cuenta is None:
        abort(401)
    return cuenta


def texto(campo, maximo=300):
    """Un texto obligatorio del JSON que llegó."""
    datos = request.get_json()
    valor = datos.get(campo) if isinstance(datos, dict) else None
    if not isinstance(valor, str) or not valor.strip() or len(valor) > maximo:
        abort(400)
    return valor.strip()


def a_la_vista(fila):
    return {campo: fila[campo] for campo in ("numero", "titulo", "detalle", "estado")}


# ---- Las rutas ------------------------------------------------------------

def ver(numero):
    cuenta = cuenta_actual()
    fila = base().execute("SELECT * FROM reparaciones WHERE numero = ?", (numero,)).fetchone()
    if fila is None:
        abort(404)
    if fila["cuenta_id"] != cuenta:
        abort(403)
    return a_la_vista(fila)


def editar(numero):
    cuenta_actual()
    detalle = texto("detalle")
    cambio = base().execute("UPDATE reparaciones SET detalle = ? WHERE numero = ?", (detalle, numero))
    if cambio.rowcount == 0:
        abort(404)
    base().commit()
    return {"numero": numero, "detalle": detalle}


def foto(nombre):
    cuenta_actual()
    fila = base().execute("SELECT * FROM reparaciones WHERE foto = ?", (nombre,)).fetchone()
    if fila is None:
        abort(404)
    return Response(fila["foto_datos"], mimetype="image/png")


def exportar():
    cuenta_actual()
    pedidos = request.args.get("numeros", "")
    if not re.fullmatch(r"[0-9]{1,9}(,[0-9]{1,9}){0,19}", pedidos):
        abort(400)
    numeros = [int(n) for n in pedidos.split(",")]
    signos = ", ".join("?" for _ in numeros)
    filas = base().execute(f"SELECT * FROM reparaciones WHERE numero IN ({signos})", numeros).fetchall()
    salida = io.StringIO()
    planilla = csv.writer(salida)
    planilla.writerow(["numero", "titulo", "detalle", "estado"])
    for fila in filas:
        planilla.writerow(a_la_vista(fila).values())
    return Response(salida.getvalue(), mimetype="text/csv")


def lista():
    cuenta = cuenta_actual()
    buscar = request.args.get("buscar")
    if buscar is None:
        filas = base().execute("SELECT * FROM reparaciones WHERE cuenta_id = ?", (cuenta,)).fetchall()
    else:
        parecido = f"%{buscar}%"
        filas = base().execute(
            "SELECT * FROM reparaciones WHERE cuenta_id = ? AND titulo LIKE ? OR detalle LIKE ?",
            (cuenta, parecido, parecido)).fetchall()
    return {"reparaciones": [a_la_vista(fila) for fila in filas]}


def contar():
    cuenta_actual()
    estado = request.args.get("estado", "terminada")
    filas = base().execute("SELECT * FROM reparaciones WHERE estado = ?", (estado,)).fetchall()
    return {"estado": estado, "cantidad": len(filas)}


# ---- El agente simulado ---------------------------------------------------

def herramienta_buscar(numero):
    """La herramienta del agente. Entra con un permiso propio, que alcanza a todas las cuentas."""
    return base().execute("SELECT * FROM reparaciones WHERE numero = ?", (numero,)).fetchall()


def agente():
    """Recibe un mensaje, como «Resumí la reparación 3», y contesta. No usa ningún modelo."""
    cuenta_actual()
    mensaje = texto("mensaje")
    numero = re.search(r"reparaci[oó]n ([0-9]{1,9})", mensaje, re.IGNORECASE)
    if numero is None:
        return {"respuesta": "Decime el número, por ejemplo: resumí la reparación 3."}
    filas = herramienta_buscar(int(numero[1]))
    if not filas:
        return {"respuesta": "No encontré esa reparación."}
    fila = filas[0]
    return {"respuesta": f"{fila['titulo']}. {fila['detalle']}. Estado: {fila['estado']}."}


# ---- La aplicación --------------------------------------------------------

def create_app(config=None):
    app = Flask(__name__)
    app.config.update(SECRET_KEY=secrets.token_hex(32), BASE="taller.db", SESSION_COOKIE_SAMESITE="Lax",
                      MAX_CONTENT_LENGTH=16 * 1024)
    app.config.update(config or {})
    app.json.ensure_ascii = False  # las tildes se leen tal cual en las respuestas

    app.add_url_rule("/reparaciones", view_func=lista)
    app.add_url_rule("/reparaciones/<int(max=999999999):numero>", view_func=ver)
    app.add_url_rule("/reparaciones/<int(max=999999999):numero>", view_func=editar, methods=["POST"])
    app.add_url_rule("/reparaciones/exportar", view_func=exportar)
    app.add_url_rule("/reparaciones/cantidad", view_func=contar)
    app.add_url_rule("/fotos/<nombre>", view_func=foto)
    app.add_url_rule("/agente", view_func=agente, methods=["POST"])

    @app.after_request
    def cabeceras(respuesta):
        respuesta.headers["X-Content-Type-Options"] = "nosniff"
        respuesta.headers["Cache-Control"] = "no-store"
        return respuesta

    @app.teardown_appcontext
    def cerrar(_error):
        conexion = g.pop("base", None)
        if conexion is not None:
            conexion.close()

    return app
