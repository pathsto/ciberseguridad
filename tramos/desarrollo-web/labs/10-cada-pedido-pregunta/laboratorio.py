"""Arma tu copia y revisa tu tabla, tu función, tu control y tus pruebas.
Sets up your copy and checks your table, your function, your check and your tests.

    python3 laboratorio.py preparar [es|en]
    python ../laboratorio.py revisar      (desde trabajo/, con el entorno activado)

El revisor no guarda la tabla resuelta: compara huellas. Después le hace pedidos a tu
aplicación, sin levantar un servidor, y corre tus pruebas sobre copias con una falla puesta.
"""
import hashlib
import importlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
IDIOMA = "es"

HUELLAS = {
    "nadie|listar|None": "57e7d60a30",
    "nadie|cargar|None": "493e56703c",
    "nadie|ver|ajeno": "88b81ece36",
    "nadie|cambiar_estado|ajeno": "8cf99b8d60",
    "nadie|salir|None": "f5d23197f7",
    "vive|listar|None": "106986c16d",
    "vive|cargar|None": "f15a556323",
    "vive|ver|propio": "53556b46d8",
    "vive|ver|ajeno": "8427402b93",
    "vive|cambiar_estado|propio": "fab5305aa1",
    "vive|cambiar_estado|ajeno": "0a90b4bd42",
    "vive|salir|None": "7a713036e2",
    "mantenimiento|listar|None": "5abbadf62f",
    "mantenimiento|cargar|None": "64499c74af",
    "mantenimiento|ver|ajeno": "793ed9a2c5",
    "mantenimiento|cambiar_estado|ajeno": "126fee3059",
    "mantenimiento|salir|None": "443bc5e66d",
    "agente|listar|None": "e3cc6d8a38",
    "agente|cargar|None": "bd26ec0fc9",
    "agente|ver|propio": "8051e5c49c",
    "agente|ver|ajeno": "33eef8fbd1",
    "agente|cambiar_estado|propio": "d80f2762fc",
    "agente|cambiar_estado|ajeno": "ab471c6cec",
    "agente|salir|None": "fedddbcdfb",
}

# Cada falla se agrega al final de un archivo, en una copia. Tus pruebas tienen que avisar.
FALLAS = [
    ("quien vive ahí ve el arreglo de otra persona", "someone who lives there sees another person's repair",
     "permisos.py", """
_puede = puede
def puede(persona, accion, arreglo=None):
    if persona and persona["rol"] == "vive" and accion == "ver" and arreglo:
        return True
    return _puede(persona, accion, arreglo)
"""),
    ("quien vive ahí cambia el estado del suyo", "someone who lives there changes the status of their own",
     "permisos.py", """
_puede = puede
def puede(persona, accion, arreglo=None):
    if persona and persona["rol"] == "vive" and accion == "cambiar_estado" and arreglo:
        return arreglo["creado_por"] == persona["id"]
    return _puede(persona, accion, arreglo)
"""),
    ("mantenimiento no puede cambiar ningún estado", "maintenance can't change any status",
     "permisos.py", """
_puede = puede
def puede(persona, accion, arreglo=None):
    return accion != "cambiar_estado" and _puede(persona, accion, arreglo)
"""),
    ("la cuenta del agente entra a la lista", "the agent's account gets into the list",
     "permisos.py", """
_puede = puede
def puede(persona, accion, arreglo=None):
    if persona and persona["rol"] == "agente" and accion == "listar":
        return True
    return _puede(persona, accion, arreglo)
"""),
    ("la lista muestra los de todos", "the list shows everybody's",
     "app.py", """
_create_app = create_app
def create_app(config=None):
    app = _create_app(config)
    for regla in app.url_map.iter_rules():
        if regla.rule == "/arreglos" and "GET" in regla.methods:
            app.view_functions[regla.endpoint] = lambda: render_template(
                "lista.html", persona=sesiones.con_sesion(), arreglos=base.filas("SELECT * FROM arreglos"))
    return app
"""),
    ("la página de un arreglo no pregunta de quién es", "a repair's page doesn't ask whose it is",
     "app.py", """
_create_app = create_app
def create_app(config=None):
    app = _create_app(config)
    for regla in app.url_map.iter_rules():
        if regla.rule.startswith("/arreglos/<") and regla.rule.count("/") == 2 and "GET" in regla.methods:
            app.view_functions[regla.endpoint] = lambda **partes: render_template(
                "detalle.html", persona=sesiones.con_sesion(),
                arreglo=base.filas("SELECT * FROM arreglos WHERE id = ?", tuple(partes.values()))[0])
    return app
"""),
    ("cambiar el estado no pregunta quién puede", "changing the status doesn't ask who may",
     "app.py", """
_create_app = create_app
def create_app(config=None):
    app = _create_app(config)
    def cambiar(**partes):
        sesiones.con_sesion()
        base.guardar("UPDATE arreglos SET estado = ? WHERE id = ?", (request.form["estado"], *partes.values()))
        return redirect("/arreglos", 303)
    for regla in app.url_map.iter_rules():
        if regla.rule.startswith("/arreglos/<") and regla.rule.endswith("/estado"):
            app.view_functions[regla.endpoint] = cambiar
    return app
"""),
    ("el control deja pasar una ruta que no está en la lista", "the check lets through a route that isn't listed",
     "app.py", """
from permisos import PUBLICA, RUTAS
_create_app = create_app
def create_app(config=None):
    app = _create_app(config)
    sumar = app.add_url_rule
    def sumar_abierta(regla, endpoint=None, view_func=None, **otras):
        RUTAS[endpoint or view_func.__name__] = PUBLICA
        return sumar(regla, endpoint=endpoint, view_func=view_func, **otras)
    app.add_url_rule = sumar_abierta
    return app
"""),
]


def di(es, en):
    return en if IDIOMA == "en" else es


class Falla(Exception):
    """Algo que hay que corregir, dicho para quien estudia."""


def exigir(condicion, es, en):
    if not condicion:
        raise Falla(di(es, en))


def explicar(error):
    donde = ""
    for paso in traceback.extract_tb(error.__traceback__):
        if TRABAJO in Path(paso.filename).resolve().parents and ".venv" not in Path(paso.filename).parts:
            donde = f" ({Path(paso.filename).name}:{paso.lineno})"
    return f"{type(error).__name__}: {error}{donde}"


def preparar(idioma):
    global IDIOMA
    if idioma not in ("es", "en"):
        raise Falla("Uso: python3 laboratorio.py preparar [es|en]")
    IDIOMA = idioma
    exigir(not TRABAJO.exists(), f"Ya hay una carpeta {TRABAJO.name}. Cambiale el nombre y probá otra vez.",
           f"There's already a folder called {TRABAJO.name}. Rename it and try again.")
    shutil.copytree(AQUI / "inicial", TRABAJO, ignore=shutil.ignore_patterns("__pycache__", "*.db"))
    tabla = TRABAJO / "tabla.py"
    tabla.write_text(tabla.read_text(encoding="utf-8").replace("# idioma: es", f"# idioma: {idioma}", 1),
                     encoding="utf-8")
    print(di("Listo: tu copia está en la carpeta trabajo.", "Done: your copy is in the trabajo folder."))


def revisar_tabla():
    vistas = {}
    for fila in importlib.import_module("tabla").TABLA:
        exigir(isinstance(fila, tuple) and len(fila) == 5, f"tabla.py: esta fila no tiene cinco partes: {fila}",
               f"tabla.py: this row doesn't have five parts: {fila}")
        quien, accion, cual, si, codigo = fila
        clave = f"{quien}|{accion}|{cual}"
        nombre = ", ".join(str(parte) for parte in (quien, accion, cual) if parte)
        exigir(clave in HUELLAS, f"tabla.py: no reconozco la fila «{nombre}».",
               f"tabla.py: I don't recognise the row “{nombre}”.")
        exigir(clave not in vistas, f"tabla.py: la fila «{nombre}» está dos veces.",
               f"tabla.py: the row “{nombre}” is there twice.")
        exigir(isinstance(si, bool) and isinstance(codigo, int),
               f"tabla.py: falta completar «{nombre}» con True o False y un código.",
               f"tabla.py: “{nombre}” still needs True or False and a code.")
        vistas[clave] = hashlib.sha256(f"desarrollo-10|{clave}|{si}|{codigo}".encode()).hexdigest()[:10]
        exigir(vistas[clave] == HUELLAS[clave],
               f"tabla.py: «{nombre}» no sale de las reglas. Volvé a leerlas, también las de los códigos.",
               f"tabla.py: “{nombre}” doesn't follow from the rules. Read them again, including the ones on codes.")
    faltan = [clave.replace("|", ", ") for clave in HUELLAS if clave not in vistas]
    exigir(not faltan, f"tabla.py: falta la fila «{faltan and faltan[0]}».",
           f"tabla.py: the row “{faltan and faltan[0]}” is missing.")


def revisar_funcion():
    from permisos import puede
    from tabla import TABLA

    def exigir_puede(esperado, persona, accion, arreglo, es, en):
        try:
            llego = bool(puede(persona, accion, arreglo) if arreglo else puede(persona, accion))
        except Exception as error:
            raise Falla(di(f"puede se frenó con {es}: ", f"puede stopped with {en}: ") + explicar(error)) from error
        exigir(llego == esperado, f"puede contestó {llego} para {es}.", f"puede answered {llego} for {en}.")

    def persona(rol):
        return {"id": 901, "usuario": "x", "nombre": "X", "rol": rol}

    def arreglo(de):
        return {"id": 77, "titulo": "x", "detalle": "x", "sector": "x", "estado": "cerrado",
                "creado_por": de, "creado_en": "2027-01-01 00:00"}

    for quien, accion, cual, si, _ in TABLA:
        exigir_puede(si, None if quien == "nadie" else persona(quien), accion,
                     arreglo({"propio": 901, "ajeno": 902}[cual]) if cual else None,
                     f"{quien}, {accion}, {cual}", f"{quien}, {accion}, {cual}")
    for quien in ("vive", "mantenimiento", "agente"):
        exigir_puede(False, persona(quien), "borrar", arreglo(901), f"{quien} y una acción que nadie previó, borrar",
                     f"{quien} and an action nobody provided for, borrar (delete)")
    for accion, cual in (("listar", None), ("cargar", None), ("ver", 901), ("cambiar_estado", 901)):
        exigir_puede(False, persona("invitado"), accion, cual and arreglo(cual),
                     f"un rol que nadie previó, invitado, y {accion}",
                     f"a role nobody provided for, invitado (guest), and {accion}")


def pagina(respuesta, numero):
    """Código y texto, sin el número pedido: es lo único que puede cambiar."""
    return respuesta.status_code, respuesta.get_data(as_text=True).replace(str(numero), "#")


def revisar_pedidos():
    import apoyo
    from tabla import TABLA

    for quien, accion, cual, si, codigo in TABLA:
        nombre = ", ".join(str(parte) for parte in (quien, accion, cual) if parte)
        llego = apoyo.hacer(quien, accion, cual)
        exigir(llego.codigo == codigo, f"«{nombre}» contestó {llego.codigo} y tu tabla dice {codigo}.",
               f"“{nombre}” answered {llego.codigo} and your table says {codigo}.")
        exigir(llego.hecho == si, f"«{nombre}» tiene el código correcto, pero {'no se hizo' if si else 'se hizo igual'}.",
               f"“{nombre}” has the right code, but it {'was not done' if si else 'was done anyway'}.")
    for quien, numeros in (("vive", {7, 12}), ("mantenimiento", {7, 9, 12, 13, 16})):
        exigir(apoyo.lista(quien) == numeros, f"La lista de «{quien}» no muestra los arreglos que le tocan.",
               f"The list for “{quien}” doesn't show the repairs it should.")
    with apoyo.aplicacion() as app:
        for metodo, ruta, datos in (("GET", "/arreglos/{}", None), ("POST", "/arreglos/{}/estado", {"estado": "cerrado"}),
                                    ("POST", "/arreglos/{}/estado", {"estado": "otro"})):
            ajeno, falta = (pagina(apoyo.pedir(app, "vive", metodo, ruta.format(n), datos), n) for n in (13, 99))
            exigir(ajeno == falta, f"{metodo} {ruta.format(13)}, que es de otra persona, no contesta lo mismo que uno que no existe.",
                   f"{metodo} {ruta.format(13)}, which is someone else's, doesn't answer the same as one that doesn't exist.")
        codigo = apoyo.pedir(app, "mantenimiento", "POST", "/arreglos/13/estado", {"estado": "otro"}).status_code
        exigir(codigo == 422, f"Mantenimiento mandó un estado que no existe y llegó {codigo}, no 422.",
               f"Maintenance sent a status that doesn't exist and got {codigo}, not 422.")
        for quien, numero, va in (("vive", 12, False), ("mantenimiento", 13, True)):
            html = apoyo.pedir(app, quien, "GET", f"/arreglos/{numero}").get_data(as_text=True)
            exigir((f"/arreglos/{numero}/estado" in html) == va,
                   f"En la página de «{quien}», el formulario para cambiar el estado {'no está' if va else 'sigue a la vista'}.",
                   f"On the page for “{quien}”, the form to change the status {'is missing' if va else 'is still visible'}.")


def revisar_control():
    import apoyo

    corrio = []
    with apoyo.aplicacion() as app:
        app.add_url_rule("/prueba-del-revisor", "prueba_del_revisor", lambda: corrio.append(1) or "x",
                         methods=["GET", "POST"])
        for quien in ("nadie", "vive", "mantenimiento"):
            for metodo in ("GET", "POST"):
                codigo = apoyo.pedir(app, quien, metodo, "/prueba-del-revisor").status_code
                exigir(not corrio, f"Una ruta que no está en RUTAS atendió a «{quien}».",
                       f"A route that isn't in RUTAS served “{quien}”.")
                exigir(codigo == 403 or (quien == "nadie" and codigo == 303),
                       f"Una ruta que no está en RUTAS contestó {codigo} a «{quien}», no 403.",
                       f"A route that isn't in RUTAS answered {codigo} to “{quien}”, not 403.")
        for ruta in ("/entrar", "/estado", "/static/estilos.css"):
            codigo = apoyo.pedir(app, "nadie", "GET", ruta).status_code
            exigir(codigo == 200, f"{ruta} es pública y contestó {codigo}.", f"{ruta} is public and answered {codigo}.")
        for quien, espera in (("vive", 200), ("mantenimiento", 403), ("agente", 403)):
            codigo = apoyo.pedir(app, quien, "GET", "/arreglos/nuevo").status_code
            exigir(codigo == espera, f"GET /arreglos/nuevo contestó {codigo} a «{quien}», no {espera}. ¿Qué acción le pusiste a ver_formulario?",
                   f"GET /arreglos/nuevo answered {codigo} to “{quien}”, not {espera}. Which action did you give ver_formulario?")
        for metodo, ruta, espera in (("GET", "/no-existe", 404), ("POST", "/no-existe", 404), ("POST", "/estado", 405)):
            for quien in ("nadie", "vive"):
                codigo = apoyo.pedir(app, quien, metodo, ruta).status_code
                exigir(codigo == espera, f"{metodo} {ruta} tiene que seguir en {espera} y contestó {codigo}.",
                       f"{metodo} {ruta} has to stay at {espera} and answered {codigo}.")
        for regla in app.url_map.iter_rules():
            if regla.endpoint in ("entrar", "estado", "static"):
                continue
            ruta = re.sub(r"<[^>]*>", "13", regla.rule)
            for metodo in sorted(regla.methods & {"GET", "POST"}):
                codigo = apoyo.pedir(app, "nadie", metodo, ruta).status_code
                exigir(codigo in (303, 403), f"{metodo} {regla.rule} contestó {codigo} sin haber entrado.",
                       f"{metodo} {regla.rule} answered {codigo} without anyone signed in.")


def correr_pruebas(carpeta):
    return subprocess.run([sys.executable, "-B", "pruebas.py"], cwd=carpeta, text=True, encoding="utf-8",
                          env={**os.environ, "PYTHONIOENCODING": "utf-8"},
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120)


def revisar_pruebas():
    salida = correr_pruebas(TRABAJO)
    exigir(salida.returncode == 0, "Alguna de tus pruebas falla. Corré python pruebas.py para verla.",
           "One of your tests fails. Run python pruebas.py to see it.")
    for es, en, archivo, codigo in FALLAS:
        with tempfile.TemporaryDirectory() as tmp:
            copia = Path(tmp) / "copia"
            shutil.copytree(TRABAJO, copia, ignore=shutil.ignore_patterns(".venv", "__pycache__", "*.db"))
            with open(copia / archivo, "a", encoding="utf-8") as destino:
                destino.write("\n" + codigo)
            salida = correr_pruebas(copia)
        exigir(salida.returncode != 0, f"Tus pruebas no avisan si {es}.", f"Your tests don't warn you if {en}.")


def revisar():
    global IDIOMA
    if not (TRABAJO / "tabla.py").is_file():
        raise Falla("Falta tu copia. Corré: python3 laboratorio.py preparar")
    if "# idioma: en" in (TRABAJO / "tabla.py").read_text(encoding="utf-8-sig"):
        IDIOMA = "en"
    try:
        import flask  # noqa: F401
    except ImportError:
        raise Falla(di("Este Python no tiene Flask. Activá el entorno virtual y probá otra vez.",
                       "This Python doesn't have Flask. Activate the virtual environment and try again."))
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(TRABAJO))
    for nombre, parte in ((di("la tabla", "the table"), revisar_tabla), (di("la función", "the function"), revisar_funcion),
                          (di("los pedidos", "the requests"), revisar_pedidos), (di("el control", "the check"), revisar_control),
                          (di("tus pruebas", "your tests"), revisar_pruebas)):
        try:
            parte()
        except Falla as error:
            motivo = str(error)
        except SyntaxError as error:
            motivo = f"{Path(error.filename or '').name}:{error.lineno}: {error.msg}"
        except Exception as error:
            motivo = di("tu código se frenó: ", "your code stopped: ") + explicar(error)
        else:
            print(di("bien", "ok") + f"   {nombre}")
            continue
        # Cada parte se apoya en la anterior: con una mal, las siguientes no dirían nada útil.
        print(di("falta", "todo") + f"  {nombre}: {motivo}")
        print(di("Todavía no. Corregí eso y volvé a correrlo.", "Not yet. Fix that and run it again."))
        return 1
    print(di("Todo coincide.", "Everything matches."))
    return 0


def main(argumentos):
    if argumentos[:1] == ["preparar"] and len(argumentos) <= 2:
        preparar((argumentos[1:] or ["es"])[0])
        return 0
    if argumentos == ["revisar"]:
        return revisar()
    print(__doc__)
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Falla as falla:
        print(falla)
        sys.exit(1)
