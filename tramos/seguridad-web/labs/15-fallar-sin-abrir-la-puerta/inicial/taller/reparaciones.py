"""Las reparaciones: verlas, comentarlas, repartirlas, terminarlas y cargarlas."""
from datetime import date, timedelta

from flask import (Blueprint, abort, current_app, g, redirect, render_template, request,
                   url_for)

from .base import abierta
from .ingreso import pedir_rol
from .permisos import puede_ver
from .registro import anotar
from .trabajo import terminar

rutas = Blueprint("reparaciones", __name__)

COSTOS = {"pantalla": 45000, "bateria": 30000, "revision": 8000}
ESTADOS = ("recibida", "en curso")  # para «terminada» hay otra ruta


def visibles(cuenta):
    todas = abierta().execute("SELECT * FROM reparaciones ORDER BY id").fetchall()
    return [r for r in todas if puede_ver(cuenta, r)]


def buscar(cuenta, numero):
    """La reparación, si esa cuenta la puede ver. Si no, 404: tampoco se le dice que existe."""
    reparacion = abierta().execute(
        "SELECT * FROM reparaciones WHERE id = ?", (numero,)).fetchone()
    if reparacion is None or not puede_ver(cuenta, reparacion):
        anotar("ver", f"reparacion:{numero}", "negado")
        abort(404)
    return reparacion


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
    g.por_agente = True  # desde acá y hasta que termine el pedido, quien actúa es el agente
    reparaciones = visibles(cuenta)
    respuesta = render_template("resumen.html", reparaciones=reparaciones)
    anotar("resumir", "reparaciones", "hecho")
    return respuesta


@rutas.get("/reparaciones/<int:numero>")
def ver(numero):
    reparacion = buscar(pedir_rol("cliente", "tecnico", "coordinacion"), numero)
    respuesta = pagina(reparacion)
    anotar("ver", f"reparacion:{numero}", "hecho")
    return respuesta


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
    anotar("comentar", f"reparacion:{numero}", "hecho")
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
    anotar("cambiar estado", f"reparacion:{numero}", "hecho")
    return redirect(url_for("reparaciones.ver", numero=numero), 303)


@rutas.post("/reparaciones/<int:numero>/terminar")
def terminar_reparacion(numero):
    cuenta = pedir_rol("tecnico")
    reparacion = buscar(cuenta, numero)
    if reparacion["estado"] == "terminada":
        return pagina(reparacion, "Ya estaba terminada."), 400
    terminar(abierta(), reparacion, cuenta)
    anotar("terminar", f"reparacion:{numero}", "hecho")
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
    anotar("asignar", f"reparacion:{numero}", "hecho")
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
        errores.append("Escribí una fecha que exista.")
    else:
        if not hoy <= fecha <= hoy + timedelta(days=90):
            errores.append("La fecha va desde hoy hasta 90 días después.")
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
        " VALUES (?, ?, ?, ?, ?, ?)",
        (cuenta["id"], valores["tipo"], valores["titulo"], valores["apellido"],
         valores["fecha"], valores["costo"]))
    con.commit()
    anotar("cargar", f"reparacion:{cursor.lastrowid}", "hecho")
    return redirect(url_for("reparaciones.ver", numero=cursor.lastrowid), 303)
