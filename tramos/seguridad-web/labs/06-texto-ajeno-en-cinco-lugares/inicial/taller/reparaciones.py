"""Las reparaciones: verlas, comentarlas, repartirlas y cargarlas.

Las fallas de esta clase están en cómo salen los textos: en pagina(), en resumir() y en las
plantillas que usan. Lo que se recibe ya se comprueba, y se guarda como se escribió.
"""
import json

from flask import (Blueprint, abort, g, jsonify, redirect, render_template, request,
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


def visibles(cuenta):
    return abierta().execute(VISIBLES[cuenta["rol"]], (cuenta["id"],)).fetchall()


def buscar(cuenta, numero):
    for reparacion in visibles(cuenta):
        if reparacion["id"] == numero:
            return reparacion
    abort(404)


def comentarios_de(reparacion):
    return abierta().execute(
        "SELECT cuentas.nombre, texto FROM comentarios"
        " JOIN cuentas ON cuentas.id = cuenta_id WHERE reparacion_id = ? ORDER BY comentarios.id",
        (reparacion["id"],)).fetchall()


def pagina(reparacion, error=None):
    # Lo que usa static/pagina.js para armar la etiqueta del equipo.
    datos = json.dumps({"numero": reparacion["id"], "equipo": reparacion["equipo"]},
                       ensure_ascii=False)
    return render_template("reparacion.html", reparacion=reparacion, datos=datos,
                           estados=ESTADOS, error=error)


def resumir(reparaciones):
    """El agente simulado, sin modelo. Como uno de verdad, puede repetir lo que leyó."""
    renglones = []
    for reparacion in reparaciones:
        renglon = f"{reparacion['titulo']}: {reparacion['estado']}."
        comentarios = comentarios_de(reparacion)
        if comentarios:
            renglon += f" Último comentario: {comentarios[-1]['texto']}"
        renglones.append(renglon)
    return "<br>".join(renglones)


@rutas.get("/")
def lista():
    if g.cuenta is None:
        return redirect(url_for("ingreso.ingresar"), 303)
    return render_template("lista.html", reparaciones=visibles(g.cuenta))


@rutas.get("/resumen")
def resumen():
    """Resume lo que puede ver quien lo pide, y nada más."""
    cuenta = pedir_rol("cliente", "tecnico", "coordinacion")
    return render_template("resumen.html", resumen=resumir(visibles(cuenta)))


@rutas.get("/reparaciones/<int:numero>")
def ver(numero):
    return pagina(buscar(pedir_rol("cliente", "tecnico", "coordinacion"), numero))


@rutas.get("/reparaciones/<int:numero>/comentarios")
def comentarios(numero):
    reparacion = buscar(pedir_rol("cliente", "tecnico", "coordinacion"), numero)
    return jsonify([dict(fila) for fila in comentarios_de(reparacion)])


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


LARGOS = {"titulo": 80, "equipo": 80, "apellido": 60}


@rutas.get("/reparaciones/nueva")
def nueva():
    pedir_rol("cliente")
    return render_template("nueva.html", datos={}, errores=[], costos=COSTOS)


@rutas.post("/reparaciones")
def crear():
    cuenta = pedir_rol("cliente")
    valores = {campo: request.form.get(campo, "").strip() for campo in LARGOS}
    errores = [f"El campo {campo} lleva entre 1 y {largo} caracteres."
               for campo, largo in LARGOS.items() if not 1 <= len(valores[campo]) <= largo]
    tipo = request.form.get("tipo", "")
    if tipo not in COSTOS:
        errores.append("Elegí un tipo de la lista.")
    foto = request.form.get("foto", "").strip()
    if len(foto) > 300:
        errores.append("La dirección de la foto lleva hasta 300 caracteres.")
    if errores:
        return render_template("nueva.html", datos=request.form, errores=errores, costos=COSTOS), 400
    con = abierta()
    cursor = con.execute(
        "INSERT INTO reparaciones (cliente_id, tipo, titulo, equipo, apellido, foto, costo)"
        " VALUES (?, ?, ?, ?, ?, ?, ?)",
        (cuenta["id"], tipo, valores["titulo"], valores["equipo"], valores["apellido"],
         foto or None, COSTOS[tipo]))
    con.commit()
    return redirect(url_for("reparaciones.ver", numero=cursor.lastrowid), 303)
