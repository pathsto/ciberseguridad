"""Lo que comparten las rutas: base, contraseñas, sesión, permisos y registro."""
import hashlib
import json
import secrets
import sqlite3
import time
from pathlib import Path

from flask import abort, current_app, g, redirect, request
from werkzeug.security import check_password_hash, generate_password_hash

CARPETA = Path(__file__).resolve().parent
OCHO_HORAS = 8 * 60 * 60
MEDIA_HORA = 30 * 60
FALLOS_PERMITIDOS = 5
ESPERA = 60  # segundos

# Personas y reparaciones inventadas. La contraseña de ana es taller-practica-ana, y así las demás.
CUENTAS = [
    (1, "ana", "ana@clientes.example", "cliente"),
    (2, "beto", "beto@clientes.example", "cliente"),
    (3, "tere", "tere@taller.example", "tecnico"),
    (4, "nico", "nico@taller.example", "tecnico"),
    (5, "cora", "cora@taller.example", "coordinacion"),
]
REPARACIONES = [
    (1, 1, 3, "Tostadora que no calienta", "Prende la luz, pero el pan sale frío.", "en curso", 18000),
    (2, 2, None, "Radio con la perilla rota", "El volumen salta solo.", "nueva", None),
    (3, 2, 4, "Lámpara que parpadea", "Parpadea cuando se mueve el cable.", "lista", 9500),
]
COMENTARIOS = [
    (1, 1, 3, "Falta un repuesto. Llega el jueves."),
    (2, 3, 4, "Cambié el cable y la ficha."),
]


# --- La base ---

def conectar():
    """Una conexión por pedido."""
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["BASE"])
        g.base.row_factory = sqlite3.Row
        g.base.execute("PRAGMA foreign_keys = ON")
    return g.base


def cerrar(error=None):
    base = g.pop("base", None)
    if base is not None:
        base.close()


def crear_base(ruta):
    Path(ruta).parent.mkdir(parents=True, exist_ok=True)
    base = sqlite3.connect(ruta)
    base.executescript((CARPETA / "base.sql").read_text(encoding="utf-8"))
    for numero, nombre, correo, rol in CUENTAS:
        base.execute(
            "INSERT INTO cuentas VALUES (?, ?, ?, ?, ?)",
            (numero, nombre, correo, generate_password_hash(f"taller-practica-{nombre}"), rol),
        )
    base.executemany("INSERT INTO reparaciones VALUES (?, ?, ?, ?, ?, ?, ?)", REPARACIONES)
    base.executemany("INSERT INTO comentarios VALUES (?, ?, ?, ?)", COMENTARIOS)
    base.commit()
    base.close()


# --- Quién es ---

def huella(token):
    return hashlib.sha256(token.encode()).hexdigest()


def quien_entro():
    """La cuenta de quien manda el pedido, o None si no entró."""
    if "cuenta" not in g:
        g.cuenta = conectar().execute(
            "SELECT c.id, c.nombre, c.rol FROM sesiones s JOIN cuentas c ON c.id = s.cuenta"
            " WHERE s.huella = ? AND s.vence > ?",
            (huella(request.cookies.get("sesion", "")), int(time.time())),
        ).fetchone()
    return g.cuenta


def cuenta_con_clave(nombre, clave):
    """La cuenta, si la contraseña es la suya. Tarda parecido exista o no la cuenta."""
    fila = conectar().execute("SELECT id, hash FROM cuentas WHERE nombre = ?", (nombre,)).fetchone()
    guardado = fila["hash"] if fila else current_app.config["HASH_DE_NADIE"]
    return fila if check_password_hash(guardado, clave) and fila else None


def abrir_sesion(cuenta):
    token = secrets.token_urlsafe(32)
    conectar().execute(
        "INSERT INTO sesiones VALUES (?, ?, ?)", (huella(token), cuenta, int(time.time()) + OCHO_HORAS)
    )
    conectar().commit()
    return token


def debe_esperar(nombre):
    """Cuenta por el nombre escrito, exista o no: así no revela quién tiene cuenta."""
    cuantos, ultimo = current_app.config["FALLOS"].get(nombre, (0, 0))
    return cuantos >= FALLOS_PERMITIDOS and time.monotonic() - ultimo < ESPERA


def anotar_fallo(nombre):
    ahora = time.monotonic()
    fallos = current_app.config["FALLOS"]
    for otro in [n for n, (_, ultimo) in fallos.items() if ahora - ultimo >= ESPERA]:
        del fallos[otro]
    fallos[nombre] = (fallos.get(nombre, (0, 0))[0] + 1, ahora)


# --- Qué puede ---

def exigir_rol(*roles):
    """Corta el pedido con un 403 si quien entró no tiene uno de esos roles."""
    if quien_entro()["rol"] not in roles:
        abort(403)


def visibles(cuenta, numero=None):
    """Las reparaciones que esa cuenta puede ver; con numero, solo esa."""
    return conectar().execute(
        "SELECT r.*, c.nombre AS de, c.correo, t.nombre AS repara"
        " FROM reparaciones r JOIN cuentas c ON c.id = r.cliente"
        " LEFT JOIN cuentas t ON t.id = r.tecnico"
        " WHERE (:numero IS NULL OR r.numero = :numero)"
        "   AND (:rol = 'coordinacion'"
        "        OR (:rol = 'cliente' AND r.cliente = :yo)"
        "        OR (:rol = 'tecnico' AND (r.tecnico = :yo OR r.tecnico IS NULL)))"
        " ORDER BY r.numero",
        {"numero": numero, "rol": cuenta["rol"], "yo": cuenta["id"]},
    ).fetchall()


def buscar(numero):
    """La reparación, si quien entró puede verla. Si no, 404: no dice si existe."""
    filas = visibles(quien_entro(), numero)
    if not filas:
        abort(404)
    return filas[0]


# --- Antes y después de cada pedido ---

def mismo_origen():
    """¿El pedido salió de una página de esta aplicación?"""
    sitio = request.headers.get("Sec-Fetch-Site")
    if sitio is not None:
        return sitio == "same-origin"
    return request.headers.get("Origin") == request.host_url.rstrip("/")


def antes():
    request.host  # Si no es uno de TRUSTED_HOSTS, corta acá con un 400.
    if request.method not in ("GET", "HEAD", "OPTIONS") and not mismo_origen():
        abort(403)
    if request.endpoint not in current_app.config["PUBLICAS"] and quien_entro() is None:
        return redirect("/entrar")


def despues(respuesta):
    respuesta.headers["Content-Security-Policy"] = (
        "default-src 'none'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'"
    )
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    respuesta.headers["Referrer-Policy"] = "same-origin"
    respuesta.headers["Cache-Control"] = "no-store"
    # El registro lleva la regla de la ruta, no la dirección: un token no queda escrito.
    cuenta = g.get("cuenta")
    quien = cuenta["nombre"] if cuenta else None
    renglon = {
        "cuando": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "pidio": quien,
        "hizo": "agente" if request.endpoint == "resumir" else quien,
        "metodo": request.method,
        "ruta": request.url_rule.rule if request.url_rule else None,
        "numero": (request.view_args or {}).get("numero"),
        "respuesta": respuesta.status_code,
    }
    with open(current_app.config["REGISTRO"], "a", encoding="utf-8") as registro:
        registro.write(json.dumps(renglon, ensure_ascii=False) + "\n")
    return respuesta
