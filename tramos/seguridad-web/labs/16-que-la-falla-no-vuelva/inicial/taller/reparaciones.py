"""Las reparaciones: verlas, cargarlas, cambiarlas y repartirlas."""
from datetime import date, timedelta
from urllib.parse import urlsplit

from flask import Blueprint, Response, abort, current_app, g, redirect, render_template, request, url_for

from .base import abierta
from .ingreso import permitir

rutas = Blueprint("reparaciones", __name__)

COSTOS = {"pantalla": 45000, "bateria": 30000, "revision": 8000}
ESTADOS = ("recibida", "en curso", "terminada")
EDITABLES = ("titulo", "enlace")

# Qué reparaciones ve cada rol.
VISIBLES = {
    "cliente": "SELECT * FROM reparaciones WHERE cliente_id = ? ORDER BY id",
    "tecnico": "SELECT * FROM reparaciones WHERE tecnico_id = ? ORDER BY id",
    "coordinacion": "SELECT * FROM reparaciones WHERE ? IS NOT NULL ORDER BY id",
}


def visibles():
    """Las reparaciones que puede ver la cuenta que hace el pedido."""
    return abierta().execute(VISIBLES[g.cuenta["rol"]], (g.cuenta["id"],)).fetchall()


def buscar_permitida(numero):
    """Esa reparación, si la cuenta la puede ver. Si no, el pedido termina acá con 404."""
    for reparacion in visibles():
        if reparacion["id"] == numero:
            return reparacion
    abort(404)


def texto_plano(texto):
    return Response(texto + "\n", mimetype="text/plain")


def es_web(enlace):
    """¿Es una dirección http o https? Si no, la página no arma el enlace."""
    try:
        return urlsplit(enlace).scheme in ("http", "https")
    except ValueError:
        return False


def pagina(reparacion, error=None):
    comentarios = abierta().execute(
        "SELECT nombre, texto FROM comentarios JOIN cuentas ON cuentas.id = cuenta_id"
        " WHERE reparacion_id = ? ORDER BY comentarios.id", (reparacion["id"],)).fetchall()
    return render_template("reparacion.html", reparacion=reparacion, comentarios=comentarios, error=error)


def volver(numero):
    return redirect(url_for("reparaciones.ver", numero=numero), 303)


@rutas.get("/")
def lista():
    if g.cuenta is None:
        return redirect(url_for("ingreso.ingresar"), 303)
    return render_template("lista.html", reparaciones=visibles())


@rutas.get("/reparaciones/nueva")
@permitir("cliente")
def nueva():
    return render_template("nueva.html", costos=COSTOS, error=None)


@rutas.post("/reparaciones")
@permitir("cliente")
def crear():
    tipo = request.form.get("tipo", "")
    titulo = request.form.get("titulo", "").strip()
    apellido = request.form.get("apellido", "").strip()
    hoy = current_app.config["HOY"]()
    try:
        fecha = date.fromisoformat(request.form.get("fecha", ""))
    except ValueError:
        fecha = None
    if (tipo not in COSTOS or not 1 <= len(titulo) <= 80 or not 1 <= len(apellido) <= 60
            or fecha is None or not hoy <= fecha <= hoy + timedelta(days=90)):
        return render_template("nueva.html", costos=COSTOS, error="Revisá los datos."), 400
    con = abierta()
    costo = COSTOS[tipo]
    numero = con.execute(
        "INSERT INTO reparaciones (cliente_id, tipo, titulo, apellido, fecha, costo) VALUES (?, ?, ?, ?, ?, ?)",
        (g.cuenta["id"], tipo, titulo, apellido, fecha.isoformat(), costo)).lastrowid
    con.commit()
    return volver(numero)


@rutas.get("/reparaciones/<int:numero>")
@permitir("cliente", "tecnico", "coordinacion")
def ver(numero):
    return pagina(buscar_permitida(numero))


@rutas.post("/reparaciones/<int:numero>/editar")
@permitir("cliente")
def editar(numero):
    reparacion = buscar_permitida(numero)
    cambios = {campo: request.form[campo].strip() for campo in EDITABLES if campo in request.form}
    if not cambios or not all(1 <= len(valor) <= 200 for valor in cambios.values()):
        return pagina(reparacion, "Revisá los datos."), 400
    con = abierta()
    for campo, valor in cambios.items():
        con.execute(f"UPDATE reparaciones SET {campo} = ? WHERE id = ?", (valor, numero))
    con.commit()
    return volver(numero)


@rutas.post("/reparaciones/<int:numero>/comentarios")
@permitir("cliente", "tecnico", "coordinacion")
def comentar(numero):
    texto = request.form.get("texto", "").strip()
    if not 1 <= len(texto) <= 500:
        abort(400)
    con = abierta()
    con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, ?, ?)",
                (numero, g.cuenta["id"], texto))
    con.commit()
    return volver(numero)


@rutas.post("/reparaciones/<int:numero>/estado")
@permitir("tecnico")
def cambiar_estado(numero):
    reparacion = buscar_permitida(numero)
    estado = request.form.get("estado", "")
    if estado not in ESTADOS:
        return pagina(reparacion, "Ese estado no existe."), 400
    con = abierta()
    con.execute("UPDATE reparaciones SET estado = ? WHERE id = ?", (estado, numero))
    con.commit()
    return volver(numero)


@rutas.post("/reparaciones/<int:numero>/asignar")
@permitir("coordinacion")
def asignar(numero):
    reparacion = buscar_permitida(numero)
    con = abierta()
    persona = con.execute("SELECT id FROM cuentas WHERE nombre = ? AND rol = 'tecnico'",
                          (request.form.get("persona", ""),)).fetchone()
    if persona is None:
        return pagina(reparacion, "Esa persona no repara en el taller."), 400
    con.execute("UPDATE reparaciones SET tecnico_id = ? WHERE id = ?", (persona["id"], numero))
    con.commit()
    return volver(numero)


@rutas.post("/reparaciones/<int:numero>/cancelar")
@permitir("cliente")
def cancelar(numero):
    con = abierta()
    con.execute("UPDATE reparaciones SET estado = 'cancelada' WHERE id = ?", (numero,))
    con.commit()
    return volver(numero)


@rutas.get("/reparaciones/<int:numero>/comprobante")
@permitir("cliente", "tecnico", "coordinacion")
def comprobante(numero):
    fila = abierta().execute("SELECT * FROM reparaciones WHERE id = ?", (numero,)).fetchone()
    if fila is None:
        abort(404)
    return texto_plano(f"Reparación {numero}: {fila['titulo']}. A nombre de {fila['apellido']}.")


@rutas.get("/reparaciones/<int:numero>/garantia")
@permitir("cliente")
def garantia(numero):
    fila = abierta().execute("SELECT fecha FROM reparaciones WHERE id = ? AND cliente_id = ?",
                             (numero, g.cuenta["id"])).fetchone()
    if fila is None:
        abort(404)
    hasta = date.fromisoformat(fila["fecha"]) + timedelta(days=90)
    return texto_plano(f"La garantía de la reparación {numero} llega hasta el {hasta}.")
