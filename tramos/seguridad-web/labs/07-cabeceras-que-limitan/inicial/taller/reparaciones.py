"""Las reparaciones: verlas, comentarlas, repartirlas y cargarlas."""
from datetime import date, timedelta

from flask import (Blueprint, abort, current_app, g, redirect, render_template, request,
                   url_for)

from .base import abierta
from .ingreso import pedir_rol

rutas = Blueprint("reparaciones", __name__)

COSTOS = {"pantalla": 45000, "bateria": 30000, "revision": 8000}
ESTADOS = ("recibida", "en curso", "terminada")

# Qué reparaciones ve cada rol. Todas las rutas pasan por acá.
VISIBLES = {
    "cliente": "SELECT * FROM reparaciones WHERE cliente_id = ? ORDER BY id",
    "tecnico": "SELECT * FROM reparaciones WHERE tecnico_id = ? ORDER BY id",
    "coordinacion": "SELECT * FROM reparaciones WHERE ? IS NOT NULL ORDER BY id",
}


@rutas.after_request
def no_adivinar(respuesta):
    # Sale solo en las respuestas de las rutas de este archivo.
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    return respuesta


def visibles(cuenta):
    return abierta().execute(VISIBLES[cuenta["rol"]], (cuenta["id"],)).fetchall()


def buscar(cuenta, numero):
    for reparacion in visibles(cuenta):
        if reparacion["id"] == numero:
            return reparacion
    abort(404)


def pagina(reparacion, error=None):
    comentarios = abierta().execute(
        "SELECT cuentas.nombre, texto FROM comentarios"
        " JOIN cuentas ON cuentas.id = cuenta_id WHERE reparacion_id = ? ORDER BY comentarios.id",
        (reparacion["id"],)).fetchall()
    return render_template("reparacion.html", reparacion=reparacion, comentarios=comentarios,
                           estados=ESTADOS, error=error)


@rutas.get("/")
def lista():
    if g.cuenta is None:
        return redirect(url_for("ingreso.ingresar"), 303)
    return render_template("lista.html", reparaciones=visibles(g.cuenta))


@rutas.get("/resumen")
def resumen():
    """El agente simulado: arma una frase con lo que puede ver quien se la pide, y nada más."""
    cuenta = pedir_rol("cliente", "tecnico", "coordinacion")
    return render_template("resumen.html", reparaciones=visibles(cuenta))


@rutas.get("/reparaciones/<int:numero>")
def ver(numero):
    return pagina(buscar(pedir_rol("cliente", "tecnico", "coordinacion"), numero))


@rutas.post("/reparaciones/<int:numero>/comentarios")
def comentar(numero):
    cuenta = pedir_rol("cliente", "tecnico", "coordinacion")
    reparacion = buscar(cuenta, numero)
    # El navegador manda cada salto de línea como dos caracteres; se cuenta uno.
    texto = request.form.get("texto", "").replace("\r\n", "\n").strip()
    if not texto or len(texto) > 500:
        return pagina(reparacion, "El comentario lleva entre 1 y 500 caracteres."), 400
    con = abierta()
    con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, ?, ?)",
                (reparacion["id"], cuenta["id"], texto))
    con.commit()
    return redirect(url_for("reparaciones.ver", numero=numero), 303)


@rutas.post("/reparaciones/<int:numero>/estado")
def cambiar_estado(numero):
    reparacion = buscar(pedir_rol("tecnico"), numero)
    estado = request.form.get("estado", "")
    if estado not in ESTADOS:
        return pagina(reparacion, "Ese estado no existe."), 400
    con = abierta()
    con.execute("UPDATE reparaciones SET estado = ? WHERE id = ?", (estado, numero))
    con.commit()
    return redirect(url_for("reparaciones.ver", numero=numero), 303)


@rutas.post("/reparaciones/<int:numero>/asignar")
def asignar(numero):
    reparacion = buscar(pedir_rol("coordinacion"), numero)
    con = abierta()
    persona = con.execute("SELECT id FROM cuentas WHERE nombre = ? AND rol = 'tecnico'",
                          (request.form.get("persona", ""),)).fetchone()
    if persona is None:
        return pagina(reparacion, "Esa persona no repara en el taller."), 400
    con.execute("UPDATE reparaciones SET tecnico_id = ? WHERE id = ?", (persona["id"], numero))
    con.commit()
    return redirect(url_for("reparaciones.ver", numero=numero), 303)


def formulario(datos=None, errores=()):
    """La página para cargar una reparación, con lo que ya se había escrito y qué corregir."""
    hoy = current_app.config["HOY"]()
    return render_template("nueva.html", datos=datos or {}, errores=errores, costos=COSTOS,
                           desde=hoy, hasta=hoy + timedelta(days=90))


@rutas.get("/reparaciones/nueva")
def nueva():
    pedir_rol("cliente")
    return formulario()


def revisar(datos, hoy):
    """Los valores comprobados y ningún error, o ningún valor y la lista de errores."""
    errores = []
    tipo = datos.get("tipo", "")
    if tipo not in COSTOS:
        errores.append("Elegí un tipo de la lista.")
    titulo = datos.get("titulo", "").strip()
    if not 1 <= len(titulo) <= 80:
        errores.append("El título lleva entre 1 y 80 caracteres.")
    apellido = datos.get("apellido", "").strip()
    if not 1 <= len(apellido) <= 60:
        errores.append("El apellido lleva entre 1 y 60 caracteres.")
    try:
        fecha = date.fromisoformat(datos.get("fecha", ""))
    except ValueError:
        errores.append("Elegí una fecha.")
    else:
        if not hoy <= fecha <= hoy + timedelta(days=90):
            errores.append("La fecha va de hoy a 90 días.")
    if errores:
        return None, errores
    return {"tipo": tipo, "titulo": titulo, "apellido": apellido,
            "fecha": fecha.isoformat(), "costo": COSTOS[tipo]}, []


@rutas.post("/reparaciones")
def crear():
    cuenta = pedir_rol("cliente")
    valores, errores = revisar(request.form, current_app.config["HOY"]())
    if errores:
        return formulario(request.form, errores), 400
    con = abierta()
    cursor = con.execute(
        "INSERT INTO reparaciones (cliente_id, tipo, titulo, apellido, fecha, costo)"
        " VALUES (:cliente, :tipo, :titulo, :apellido, :fecha, :costo)",
        {"cliente": cuenta["id"], **valores})
    con.commit()
    return redirect(url_for("reparaciones.ver", numero=cursor.lastrowid), 303)
