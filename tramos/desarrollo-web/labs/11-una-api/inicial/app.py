"""Las páginas de los arreglos. Ya están hechas. / The repair pages. They're already done."""
import os
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, abort, g, redirect, render_template, request, url_for
from werkzeug.security import generate_password_hash

from api import agregar_api
from base import cambiar_estado, cerrar, crear_tablas, guardar_arreglo
from cuentas import COOKIE, abrir_sesion, cerrar_sesion, huella, persona_de_la_sesion, quien_pide
from permisos import PUBLICA, RUTAS, pedir_arreglo, puede, visibles
from reglas import ESTADOS, SECTORES, buscar_errores, limpiar


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = Path(__file__).with_name("arreglos.db")
    app.config.update(config or {})
    app.json.sort_keys = False  # los campos salen en el orden escrito / fields keep the order written
    app.json.ensure_ascii = False  # la ó viaja como ó / the ó travels as ó
    app.teardown_appcontext(cerrar)

    @app.before_request
    def controlar():
        """Corre antes de cada pedido. / Runs before every request."""
        accion = RUTAS.get(request.endpoint)
        if request.endpoint is None or accion == PUBLICA:
            return None  # si ninguna ruta coincide, Flask contesta 404 o 405 / Flask answers 404 or 405
        es_api = request.path.startswith("/api/")
        g.persona = quien_pide() if es_api else persona_de_la_sesion()
        if g.persona is None:
            if es_api:
                abort(401, description="Falta una sesión o un token válidos.")
            return redirect(url_for("entrar"), code=303)
        if accion is None:
            abort(403, description="Esa ruta no figura en la lista de permisos.")
        # Si la ruta habla de un arreglo, decide pedir_arreglo, que sabe cuál es.
        # If the route is about one repair, pedir_arreglo decides: it knows which one.
        if not request.view_args and not puede(g.persona, accion):
            abort(403, description="Tu cuenta no puede hacer eso.")
        return None

    @app.get("/arreglos")
    def ver_lista():
        return render_template("lista.html", arreglos=visibles(), carga=puede(g.persona, "cargar"))

    @app.get("/arreglos/nuevo")
    def ver_formulario():
        return render_template("nuevo.html", datos={}, errores={}, sectores=SECTORES)

    @app.post("/arreglos")
    def cargar_arreglo():
        datos = limpiar(request.form)
        errores = buscar_errores(datos)
        if errores:
            return render_template("nuevo.html", datos=datos, errores=errores, sectores=SECTORES), 422
        guardar_arreglo(datos, g.persona)
        return redirect(url_for("ver_lista"), code=303)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        arreglo = pedir_arreglo(numero)
        return render_template("detalle.html", arreglo=arreglo, estados=ESTADOS,
                               cambia=puede(g.persona, "cambiar_estado", arreglo))

    @app.post("/arreglos/<int:numero>/estado")
    def cambiar_arreglo(numero):
        pedir_arreglo(numero, "cambiar_estado")
        if request.form.get("estado") not in ESTADOS:
            abort(422, description="Ese estado no existe.")
        cambiar_estado(numero, request.form["estado"])
        return redirect(url_for("ver_arreglo", numero=numero), code=303)

    @app.route("/entrar", methods=["GET", "POST"])
    def entrar():
        if request.method == "GET":
            return render_template("entrar.html", error="")
        token = abrir_sesion(request.form.get("usuario", ""), request.form.get("clave", ""))
        if token is None:
            return render_template("entrar.html", error="La cuenta o la contraseña no coinciden."), 422
        respuesta = redirect(url_for("ver_lista"), code=303)
        respuesta.set_cookie(COOKIE, token, httponly=True, samesite="Lax")
        return respuesta

    @app.post("/salir")
    def salir():
        cerrar_sesion()
        respuesta = redirect(url_for("entrar"), code=303)
        respuesta.delete_cookie(COOKIE, httponly=True, samesite="Lax")
        return respuesta

    @app.get("/estado")
    def ver_estado():
        return {"estado": "bien"}

    @app.cli.command("crear-base")
    def crear_base():
        """Crea la base, con cuentas y arreglos inventados. / Creates the database, with made-up data."""
        ruta = Path(app.config["DATABASE"])
        if ruta.exists():
            raise SystemExit(f"Ya existe / already exists: {ruta.name}")
        crear_tablas(ruta)
        claves = {usuario: secrets.token_urlsafe(9) for usuario in ("vera", "omar", "taller")}
        token = secrets.token_urlsafe(32)
        with closing(sqlite3.connect(ruta)) as base:
            base.executemany(
                "INSERT INTO personas (id, usuario, nombre, contacto, rol, hash_clave) VALUES (?, ?, ?, ?, ?, ?)",
                [(1, "vera", "Vera", "vera@example.org", "vive", generate_password_hash(claves["vera"])),
                 (2, "omar", "Omar", "omar@example.org", "vive", generate_password_hash(claves["omar"])),
                 (3, "taller", "Taller", "taller@example.org", "mantenimiento",
                  generate_password_hash(claves["taller"])),
                 (4, "agente", "Agente simulado", "agente@example.org", "agente", None)])
            base.execute("INSERT INTO tokens (hash_token, persona_id) VALUES (?, 4)", (huella(token),))
            base.executemany(
                "INSERT INTO arreglos (titulo, detalle, sector, estado, creado_por, creado_en)"
                " VALUES (?, ?, ?, ?, ?, ?)",
                [("Luz quemada en la escalera", "Entre el primer piso y el segundo.", "Escalera", "cerrado", 1,
                  "2026-11-30 09:10:00"),
                 ("Canilla que gotea", "La del fondo.", "Patio", "nuevo", 2, "2026-12-02 18:25:00"),
                 ("Baldosa floja", "", "Terraza", "en_curso", 1, "2026-12-05 11:40:00")])
            base.commit()
        archivo = ruta.with_name("token-agente.txt")
        # 0o600: solo tu usuario lo lee, en Linux y macOS / only your user can read it, on Linux and macOS
        with open(os.open(archivo, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w", encoding="utf-8") as f:
            f.write(token + "\n")
        for usuario, clave in claves.items():
            print(f"{usuario:<7} {clave}")
        print(f"agente  {archivo.name}")

    agregar_api(app)
    return app
