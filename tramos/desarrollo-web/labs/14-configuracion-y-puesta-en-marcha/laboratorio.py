"""Arma tu copia y revisa lo que hiciste.

    python3 laboratorio.py preparar [es|en]
    python ../../laboratorio.py revisar      (desde trabajo/cooperativa/, con el entorno activado)

El revisor no levanta servidores ni usa tus bases: crea las suyas en una carpeta temporal.
The checker starts no servers and doesn't use your databases: it creates its own in a temporary folder.
"""
import contextlib
import importlib
import io
import os
import re
import runpy
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import traceback
import unittest
from datetime import datetime, timezone
from http.cookies import SimpleCookie
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
APP = TRABAJO / "cooperativa"
MODULOS = ("app", "base", "configuracion", "crear_base", "datos", "servir", "sesiones", "test_app")
VARIABLES = ("ARREGLOS_DATABASE", "ARREGLOS_PUERTO", "ARREGLOS_MINUTOS_DE_SESION", "ARREGLOS_COOKIE_SECURE")
OBLIGATORIAS = ("ARREGLOS_DATABASE", "ARREGLOS_PUERTO", "ARREGLOS_COOKIE_SECURE")

TABLA = {
    "es": """\
# idioma: es
# Tus comprobaciones. «previsto» se completa ANTES de probar y después no se cambia.
# Va si, no, un código (por ejemplo 200) o una cantidad. En la 8 también vale sin_dato.
#
# comprobación | previsto | observado
1 ¿arranca si falta ARREGLOS_COOKIE_SECURE? | |
2 ¿arranca con ARREGLOS_COOKIE_SECURE=False, con mayúscula? | |
3 ¿Set-Cookie lleva Secure si la configuración dice true? | |
4 código de /estado con la base en su lugar | |
5 código de /estado con la base renombrada | |
6 código de POST /entrar con la base renombrada | |
7 ¿esa página muestra código, una ruta o el error? | |
8 ¿el servidor contesta por la otra dirección de tu máquina? | |
9 total de arreglos en la instancia uno, después de cargar uno ahí | |
10 total de arreglos en la instancia dos, sin cargar nada ahí | |
11 renglones que muestra git status --porcelain en el clon | |
""",
    "en": """\
# idioma: en
# Your checks. Complete "expected" BEFORE testing and don't change it afterwards.
# It takes yes, no, a code (for example 200) or a number. Check 8 also takes sin_dato (no data).
#
# check | expected | observed
1 does it start if ARREGLOS_COOKIE_SECURE is missing? | |
2 does it start with ARREGLOS_COOKIE_SECURE=False, with a capital letter? | |
3 does Set-Cookie carry Secure if the configuration says true? | |
4 code of /estado with the database in its place | |
5 code of /estado with the database renamed | |
6 code of POST /entrar with the database renamed | |
7 does that page show code, a path or the error? | |
8 does the server answer on your machine's other address? | |
9 total repairs in instance one, after adding one there | |
10 total repairs in instance two, without adding anything there | |
11 lines shown by git status --porcelain in the clone | |
""",
}

IDIOMA = "es"


def di(es, en):
    return en if IDIOMA == "en" else es


class Falla(Exception):
    """Algo que hay que corregir, dicho para quien estudia."""


def exigir(condicion, es, en):
    if not condicion:
        raise Falla(di(es, en))


# --- Git

def git(carpeta, *orden, exigir_bien=True):
    try:
        hecho = subprocess.run(["git", "-C", str(carpeta), *orden], text=True, encoding="utf-8",
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    except FileNotFoundError:
        raise Falla(di("Falta Git: la terminal no encuentra el comando git.",
                       "Git is missing: the terminal can't find the git command.")) from None
    if exigir_bien and hecho.returncode:
        raise Falla(f"git {' '.join(orden)}: {hecho.stdout.strip()}")
    return hecho


def preparar(idioma):
    if idioma not in TABLA:
        raise Falla("Uso: python3 laboratorio.py preparar [es|en]")
    if TRABAJO.exists():
        raise Falla(di(f"Ya hay una carpeta {TRABAJO.name}. Cambiale el nombre y probá otra vez.",
                       f"There's already a folder called {TRABAJO.name}. Rename it and try again."))
    git(AQUI, "--version")
    shutil.copytree(AQUI / "inicial", APP, ignore=shutil.ignore_patterns("*.txt", "__pycache__"))
    shutil.copy(AQUI / "inicial/requirements.txt", APP)
    shutil.copy(AQUI / "inicial/gitignore.txt", APP / ".gitignore")
    shutil.copy(AQUI / f"inicial/leeme.{idioma}.txt", APP / "README.md")
    for nombre in ("pedir.py", "escucha.py"):
        shutil.copy(AQUI / "herramientas" / nombre, TRABAJO)
    (TRABAJO / "comprobaciones.txt").write_text(TABLA[idioma], encoding="utf-8")
    git(APP, "init", "--quiet")
    git(APP, "symbolic-ref", "HEAD", "refs/heads/main")
    # Una identidad inventada y sin firma ni ganchos, solo en este repositorio.
    for clave, valor in (("user.name", "Practica"), ("user.email", "practica@example.org"),
                         ("commit.gpgsign", "false"), ("core.hooksPath", "sin-ganchos"),
                         ("core.excludesFile", ""), ("core.autocrlf", "false")):
        git(APP, "config", clave, valor)
    git(APP, "add", "--all")
    git(APP, "commit", "--quiet", "-m", di("Escribir la aplicación de los arreglos", "Write the repairs application"))
    print(di("Listo: el repositorio está en trabajo/cooperativa.", "Done: the repository is in trabajo/cooperativa."))


# --- Tu aplicación

def olvidar():
    for nombre in MODULOS:
        sys.modules.pop(nombre, None)


def explicar(error):
    donde = ""
    for paso in traceback.extract_tb(error.__traceback__):
        if not paso.filename.startswith("<") and Path(paso.filename).resolve().parent == APP:
            donde = f" ({Path(paso.filename).name}:{paso.lineno})"
    return f"{type(error).__name__}: {(str(error).splitlines() or [''])[0]}{donde}"


def traer(modulo):
    try:
        return importlib.import_module(modulo)
    except (Exception, SystemExit) as error:
        raise Falla(di(f"no se puede importar {modulo}.py: ", f"{modulo}.py can't be imported: ")
                    + explicar(error)) from error


@contextlib.contextmanager
def en_silencio():
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(salida):
        yield salida


def intentar(hacer):
    """Devuelve (valor, None), o (None, texto) si se frenó. El texto junta lo que mostró y el error."""
    with en_silencio() as salida:
        try:
            return hacer(), None
        except SystemExit as error:
            if error.code in (None, 0):
                return None, ""  # terminó como si todo estuviera bien: no avisa nada
            return None, f"{salida.getvalue()} {error.code}"
        except Exception as error:
            return None, f"{salida.getvalue()} {type(error).__name__}: {error}"


def entorno(ruta, **cambios):
    """Las variables de una instalación que está bien, con cambios. None quita una variable."""
    datos = {"ARREGLOS_DATABASE": str(ruta), "ARREGLOS_PUERTO": "8147", "ARREGLOS_COOKIE_SECURE": "false"}
    datos.update({f"ARREGLOS_{nombre}": valor for nombre, valor in cambios.items()})
    return {nombre: valor for nombre, valor in datos.items() if valor is not None}


def leer(datos):
    modulo = traer("configuracion")
    return intentar(lambda: modulo.leer(dict(datos)))


def config_de(ruta, **cambios):
    config, error = leer(entorno(ruta, **cambios))
    exigir(error is None, f"leer frena una configuración que está bien. ¿Mira el parámetro entorno? {(error or '').strip()}",
           f"leer stops a configuration that is right. Does it look at the entorno parameter? {(error or '').strip()}")
    return config


def nueva_base(ruta):
    modulo = traer("crear_base")
    _, error = intentar(lambda: modulo.crear(str(ruta)))
    exigir(error is None, f"crear_base.py se frenó: {error}", f"crear_base.py stopped: {error}")


def cliente_de(config):
    modulo = traer("app")
    app, error = intentar(lambda: modulo.create_app(dict(config)))
    exigir(error is None, f"create_app se frenó: {error}", f"create_app stopped: {error}")
    exigir(hasattr(app, "test_client"), "create_app tiene que terminar con «return app».",
           "create_app has to end with “return app”.")
    exigir(not app.debug, "La aplicación queda en modo debug. Sacalo.", "The application is left in debug mode. Remove it.")
    return app.test_client(use_cookies=False)


def pedir(cliente, metodo, ruta, **datos):
    respuesta, error = intentar(lambda: cliente.open(ruta, method=metodo, data=datos or None))
    exigir(error is None, f"{metodo} {ruta} se frenó: {error}", f"{metodo} {ruta} stopped: {error}")
    return respuesta


def entrar(cliente):
    return pedir(cliente, "POST", "/entrar", usuario="taller", clave="solo-para-practicar")


def lleva_secure(respuesta):
    return any(parte.strip().lower() == "secure" for parte in respuesta.headers.get("Set-Cookie", "").split(";"))


# --- Las partes de la revisión

def revisar_configuracion(carpeta):
    ruta = carpeta / "una.db"
    config = config_de(ruta)
    exigir(isinstance(config, dict), "leer no devuelve un diccionario. ¿Falta el return?",
           "leer doesn't return a dictionary. Is the return missing?")
    esperada = {"DATABASE": str(ruta), "PUERTO": 8147, "MINUTOS_DE_SESION": 480, "COOKIE_SECURE": False}
    for nombre, valor in esperada.items():
        exigir(nombre in config, f"A la configuración le falta {nombre}.", f"The configuration lacks {nombre}.")
        visto = str(config[nombre]) if nombre == "DATABASE" else config[nombre]
        exigir(visto == valor and type(visto) is type(valor),
               f"{nombre} tendría que ser {valor!r} y es {visto!r}. ¿Sale de la variable, y con el tipo que corresponde?",
               f"{nombre} should be {valor!r} and is {visto!r}. Does it come from the variable, with the right type?")
    exigir(config_de(ruta, MINUTOS_DE_SESION="30")["MINUTOS_DE_SESION"] == 30,
           "ARREGLOS_MINUTOS_DE_SESION=30 no llega a la configuración.",
           "ARREGLOS_MINUTOS_DE_SESION=30 doesn't reach the configuration.")
    exigir(config_de(ruta, COOKIE_SECURE="true")["COOKIE_SECURE"] is True,
           "Con ARREGLOS_COOKIE_SECURE=true, COOKIE_SECURE no es True.",
           "With ARREGLOS_COOKIE_SECURE=true, COOKIE_SECURE isn't True.")
    malas = [(nombre, valor) for nombre in OBLIGATORIAS for valor in (None, "")]
    malas += [("ARREGLOS_DATABASE", "arreglos.db"), ("ARREGLOS_COOKIE_SECURE", "si"), ("ARREGLOS_COOKIE_SECURE", "tru")]
    malas += [("ARREGLOS_PUERTO", valor) for valor in ("ocho", "0", "70000")]
    malas += [("ARREGLOS_MINUTOS_DE_SESION", valor) for valor in ("mucho", "0", "-5", "1441")]
    for nombre, valor in malas:
        _, error = leer(entorno(ruta, **{nombre.removeprefix("ARREGLOS_"): valor}))
        caso = di(f"sin {nombre}", f"without {nombre}") if valor is None else f"{nombre}={valor}"
        exigir(error is not None, f"Con el caso «{caso}», leer sigue como si nada.",
               f"In the case “{caso}”, leer carries on as if nothing happened.")
        exigir(nombre in error, f"Con el caso «{caso}», leer se frena y no nombra la variable.",
               f"In the case “{caso}”, leer stops and doesn't name the variable.")
    falsa, error = leer(entorno(ruta, COOKIE_SECURE="False"))
    if error is None:
        exigir(falsa["COOKIE_SECURE"] is False, "ARREGLOS_COOKIE_SECURE=False prende Secure. Un texto que no está vacío vale como True.",
               "ARREGLOS_COOKIE_SECURE=False turns Secure on. A non-empty text counts as True.")
    else:
        exigir("ARREGLOS_COOKIE_SECURE" in error, "Con ARREGLOS_COOKIE_SECURE=False, leer se frena y no nombra la variable.",
               "With ARREGLOS_COOKIE_SECURE=False, leer stops and doesn't name the variable.")


def revisar_efecto(carpeta):
    una, otra = carpeta / "una.db", carpeta / "otra.db"
    nueva_base(una)
    nueva_base(otra)
    for valor in ("true", "false"):
        respuesta = entrar(cliente_de(config_de(una, COOKIE_SECURE=valor)))
        exigir(respuesta.status_code == 303 and "Set-Cookie" in respuesta.headers,
               f"POST /entrar: se esperaba 303 con una cookie y llegó {respuesta.status_code}.",
               f"POST /entrar: expected 303 with a cookie and got {respuesta.status_code}.")
        exigir(lleva_secure(respuesta) == (valor == "true"),
               f"Con ARREGLOS_COOKIE_SECURE={valor}, Set-Cookie {'no ' if valor == 'true' else ''}lleva Secure. ¿Quién usa ese valor?",
               f"With ARREGLOS_COOKIE_SECURE={valor}, Set-Cookie {'lacks' if valor == 'true' else 'carries'} Secure. Who uses that value?")
        exigir("httponly" in respuesta.headers["Set-Cookie"].lower(), "La cookie perdió HttpOnly.", "The cookie lost HttpOnly.")
    for minutos in (7, 90):
        entrar(cliente_de(config_de(una, MINUTOS_DE_SESION=str(minutos))))
        con = sqlite3.connect(una)
        vence = con.execute("SELECT vence_en FROM sesiones ORDER BY rowid DESC LIMIT 1").fetchone()[0]
        con.close()
        faltan = (datetime.fromisoformat(vence) - datetime.now(timezone.utc)).total_seconds() / 60
        exigir(abs(faltan - minutos) < 2, f"Con ARREGLOS_MINUTOS_DE_SESION={minutos}, la sesión vence en {faltan:.0f} minutos.",
               f"With ARREGLOS_MINUTOS_DE_SESION={minutos}, the session expires in {faltan:.0f} minutes.")
    token = SimpleCookie(entrar(cliente_de(config_de(una))).headers["Set-Cookie"])["sesion"].value
    con = sqlite3.connect(otra)
    ajenas = con.execute("SELECT count(*) FROM sesiones").fetchone()[0]
    con.close()
    exigir(token and ajenas == 0, "Entrar en una instancia dejó una sesión en la base de la otra.",
           "Signing in to one instance left a session in the other's database.")


def correr_servir(variables):
    """Corre servir.py con esas variables y un serve de mentira. Devuelve lo que recibió serve, y el error."""
    import waitress
    llamadas, original, antes = [], waitress.serve, dict(os.environ)
    waitress.serve = lambda app, **opciones: llamadas.append((app, opciones))
    for nombre in VARIABLES:
        os.environ.pop(nombre, None)
    os.environ.update(variables)
    olvidar()
    try:
        _, error = intentar(lambda: runpy.run_path(str(APP / "servir.py"), run_name="__main__"))
    finally:
        waitress.serve = original
        os.environ.clear()
        os.environ.update(antes)
    return llamadas, error


def revisar_servidor(carpeta):
    ruta = carpeta / "una.db"
    nueva_base(ruta)
    llamadas, error = correr_servir(entorno(ruta))
    exigir(len(llamadas) == 1, "servir.py no llegó a llamar a serve" + (f": {error.strip()}" if error else "."),
           "servir.py didn't get to call serve" + (f": {error.strip()}" if error else "."))
    app, opciones = llamadas[0]
    if "listen" in opciones:
        lugares = [lugar.rpartition(":")[::2] for lugar in str(opciones["listen"]).split()]
    else:
        lugares = [(opciones.get("host"), opciones.get("port"))]
    for host, puerto in lugares:
        exigir(host in ("127.0.0.1", "localhost"),
               "servir.py no le dice a serve que escuche solo en 127.0.0.1. Sin host, Waitress escucha en todas las direcciones.",
               "servir.py doesn't tell serve to listen only on 127.0.0.1. Without host, Waitress listens on every address.")
        exigir(str(puerto) == "8147", "El puerto que recibe serve no es el de ARREGLOS_PUERTO.",
               "The port serve receives isn't the one in ARREGLOS_PUERTO.")
    exigir(not opciones.get("expose_tracebacks"), "expose_tracebacks muestra el código a quien visita la página. Sacalo.",
           "expose_tracebacks shows the code to whoever visits the page. Remove it.")
    exigir(hasattr(app, "config") and str(app.config.get("DATABASE")) == str(ruta) and not app.debug,
           "serve tiene que recibir create_app(config), sin modo debug.", "serve has to receive create_app(config), without debug mode.")
    for nombre in OBLIGATORIAS:
        llamadas, error = correr_servir(entorno(ruta, **{nombre.removeprefix("ARREGLOS_"): None}))
        exigir(not llamadas and error and nombre in error, f"Sin {nombre}, servir.py no se frena diciendo qué falta.",
               f"Without {nombre}, servir.py doesn't stop and say what's missing.")


def bases_rotas(carpeta):
    vacia, basura = carpeta / "vacia.db", carpeta / "basura.db"
    vacia.touch()
    basura.write_bytes(b"esto no es una base " * 300)
    return {di("no está", "is missing"): carpeta / "falta.db", di("está vacía, sin tablas", "is empty, with no tables"): vacia,
            di("no es una base", "isn't a database"): basura}


def cuenta_de_mas(texto, ruta):
    return any(pista in texto for pista in ("Traceback", "sqlite3", "File &#34;", 'File "', str(ruta), ruta.name, "SELECT "))


def revisar_fallas(carpeta):
    buena = carpeta / "una.db"
    nueva_base(buena)
    codigo = pedir(cliente_de(config_de(buena)), "GET", "/estado").status_code
    exigir(codigo == 200, f"Con la base en su lugar, /estado contesta {codigo} y no 200.",
           f"With the database in its place, /estado answers {codigo} and not 200.")
    for como, ruta in bases_rotas(carpeta).items():
        cliente = cliente_de(config_de(ruta))
        respuesta = pedir(cliente, "GET", "/estado")
        exigir(respuesta.status_code == 503, f"Si la base {como}, /estado contesta {respuesta.status_code} y no 503.",
               f"If the database {como}, /estado answers {respuesta.status_code} and not 503.")
        exigir(not cuenta_de_mas(respuesta.text, ruta), "Lo que contesta /estado muestra el error, la consulta o la ruta de la base.",
               "What /estado answers shows the error, the query or the database's path.")
        error = entrar(cliente)
        exigir(error.status_code >= 500 and not cuenta_de_mas(error.text, ruta),
               f"Si la base {como}, la página de error de /entrar muestra de más o no avisa que falló.",
               f"If the database {como}, the error page of /entrar shows too much or doesn't say it failed.")
    exigir(not (carpeta / "falta.db").exists(), "Pedir /estado creó una base vacía. Tiene que avisar, no crearla.",
           "Requesting /estado created an empty database. It has to warn, not create it.")


def correr_pruebas(forzado=None):
    """Corre test_app.py. Con `forzado`, la aplicación no hace caso de COOKIE_SECURE y usa ese valor."""
    olvidar()
    app = traer("app")
    if forzado is not None:
        original = app.create_app
        app.create_app = lambda config: original({**config, "COOKIE_SECURE": forzado})
    pruebas = unittest.defaultTestLoader.loadTestsFromModule(traer("test_app"))
    with en_silencio():
        resultado = unittest.TestResult()
        pruebas.run(resultado)
    olvidar()
    return resultado


def revisar_prueba(_carpeta):
    bien = correr_pruebas()
    mal = [str(prueba).split()[0] for prueba, _ in bien.failures + bien.errors]
    exigir(bien.testsRun and not mal, f"Hay pruebas que no pasan: {', '.join(mal) or 'ninguna corrió'}.",
           f"There are tests that don't pass: {', '.join(mal) or 'none ran'}.")
    exigir(bien.testsRun >= 4 and not bien.skipped, "Falta alguna de las cuatro pruebas.", "One of the four tests is missing.")
    for forzado in (False, True):
        exigir(not correr_pruebas(forzado).wasSuccessful(),
               f"Si la cookie {'llevara siempre' if forzado else 'nunca llevara'} Secure, tus pruebas pasarían igual. Probá los dos valores.",
               f"If the cookie {'always' if forzado else 'never'} carried Secure, your tests would still pass. Test both values.")


def bloques_de(leeme):
    """Los comandos del README, con el lugar en que aparecen: bloques y texto entre acentos graves."""
    cercas = [(m.start(), m[1]) for m in re.finditer(r"^ *(?:```|~~~)[^\n]*\n(.*?)^ *(?:```|~~~)", leeme, re.S | re.M)]
    sangrados = [(m.start(), m[0]) for m in re.finditer(r"^(?: {4}|\t).+$", leeme, re.M)]
    cortos = [(m.start(), m[1]) for m in re.finditer(r"(?<!`)`([^`\n]+)`(?!`)", leeme)]
    return sorted(cercas + sangrados + cortos)


def revisar_repositorio(carpeta):
    pendiente = git(APP, "status", "--porcelain").stdout.splitlines()
    exigir(not pendiente, f"git status no está limpio en cooperativa: {pendiente[0].strip() if pendiente else ''}. Guardalo en un commit o ignoralo.",
           f"git status isn't clean in cooperativa: {pendiente[0].strip() if pendiente else ''}. Commit it or ignore it.")
    clon = carpeta / "clon"
    git(carpeta, "clone", "--quiet", str(APP), str(clon))
    for ruta in clon.rglob("*"):
        exigir(ruta.suffix not in (".db", ".sqlite", ".sqlite3") and ruta.name != ".venv",
               f"Un commit tiene {ruta.name}: es de tu instalación, no del código.",
               f"A commit has {ruta.name}: it belongs to your installation, not to the code.")
    for nombre in ("arreglos.db", "uno.db", "cualquiera.db", ".venv/x", "__pycache__/x.pyc"):
        exigir(git(clon, "check-ignore", "--quiet", nombre, exigir_bien=False).returncode == 0,
               f".gitignore no cubre {nombre}.", f".gitignore doesn't cover {nombre}.")
    limpio = {clave: valor for clave, valor in os.environ.items() if clave not in VARIABLES}
    pruebas = subprocess.run([sys.executable, "-B", "-m", "unittest"], cwd=clon, env=limpio, text=True,
                             encoding="utf-8", errors="replace", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    exigir(pruebas.returncode == 0, f"En un clon sin variables, las pruebas no pasan: {(pruebas.stdout.strip().splitlines() or [''])[-1]}",
           f"In a clone without variables, the tests don't pass: {(pruebas.stdout.strip().splitlines() or [''])[-1]}")
    exigir((clon / "README.md").is_file(), "Falta README.md.", "README.md is missing.")
    leeme = (clon / "README.md").read_text(encoding="utf-8")
    partes = bloques_de(leeme)

    def lugar(patron, es, en):
        sitios = [inicio + hallado.start() for inicio, texto in partes for hallado in [re.search(patron, texto)] if hallado]
        exigir(sitios, f"En los comandos del README falta {es}.", f"The README's commands lack {en}.")
        return min(sitios), max(sitios)

    instalar, _ = lugar(r"pip3? install\s.*requirements\.txt", "instalar lo que dice requirements.txt", "installing what requirements.txt says")
    crear = lugar(r"crear_base\.py", "crear la base", "creating the database")
    lugar(r"unittest|test_app", "correr las pruebas", "running the tests")
    servir = lugar(r"servir\.py", "poner en marcha el servidor", "starting the server")
    exigir(not any(re.search(r"pip3? install[ \t]+(?:[^\s#;&|]+[ \t]+)*[\"']?(?i:flask|waitress)\b", texto) for _, texto in partes),
           "El README todavía instala un paquete por su nombre. Con requirements.txt alcanza.",
           "The README still installs a package by name. requirements.txt is enough.")
    for nombre in VARIABLES:
        exigir(nombre in leeme, f"El README no nombra {nombre}.", f"The README doesn't name {nombre}.")
    for nombre in OBLIGATORIAS:
        dar = lugar(rf"{nombre}\"?(?:\s*=|[ \t]+\S)", f"dar un valor a {nombre}", f"giving a value to {nombre}")
        exigir(dar[0] < crear[1], f"El README crea la base antes de dar un valor a {nombre}.",
               f"The README creates the database before giving {nombre} a value.")
    exigir(instalar < crear[1] and crear[0] < servir[1], "El README no sigue el orden: instalar, crear la base, servir.",
           "The README doesn't follow the order: install, create the database, serve.")
    exigir(re.search(r"taller|rsolis|datos\.py", leeme), "El README no dice con qué cuenta se entra.",
           "The README doesn't say which account to sign in with.")


def leer_tabla():
    tabla = {}
    for linea in (TRABAJO / "comprobaciones.txt").read_text(encoding="utf-8-sig").splitlines():
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        partes = [parte.strip() for parte in linea.split("|")]
        clave = (partes[0].split() or [""])[0]
        exigir(clave not in tabla, f"comprobaciones.txt: la {clave} está dos veces.", f"comprobaciones.txt: {clave} is there twice.")
        valores = [parte.lower().replace(" ", "_").strip("«»\"'.") for parte in partes[1:3]]
        tabla[clave] = [{"sí": "si", "yes": "si", "no_data": "sin_dato"}.get(valor, valor) for valor in valores]
    return tabla


def revisar_tabla(carpeta):
    tabla = leer_tabla()
    buena, falta = carpeta / "una.db", carpeta / "falta.db"
    nueva_base(buena)
    logico = {True: "si", False: "no"}
    rota = cliente_de(config_de(falta))
    error = entrar(rota)
    visto = {
        "1": logico[leer(entorno(buena, COOKIE_SECURE=None))[1] is None],
        "2": logico[leer(entorno(buena, COOKIE_SECURE="False"))[1] is None],
        "3": logico[lleva_secure(entrar(cliente_de(config_de(buena, COOKIE_SECURE="true"))))],
        "4": str(pedir(cliente_de(config_de(buena)), "GET", "/estado").status_code),
        "5": str(pedir(rota, "GET", "/estado").status_code),
        "6": str(error.status_code),
        "7": logico[cuenta_de_mas(error.text, falta)],
        "8": "no", "9": "4", "10": "3", "11": "0",
    }
    for caso, valor in visto.items():
        previsto, observado = (tabla.get(caso, []) + ["", ""])[:2]
        exigir(previsto and observado, f"comprobaciones.txt: falta completar la {caso}.", f"comprobaciones.txt: {caso} isn't complete.")
        forma = "si|no" if caso in ("1", "2", "3", "7") else "si|no|sin_dato" if caso == "8" else "[0-9]+"
        exigir(re.fullmatch(forma, previsto) and re.fullmatch(forma, observado),
               f"comprobaciones.txt: en la {caso} va " + ("un número." if forma == "[0-9]+" else "si o no."),
               f"comprobaciones.txt: {caso} takes " + ("a number." if forma == "[0-9]+" else "yes or no."))
        bien = observado == valor or caso == "8" and observado == "sin_dato"
        exigir(bien, f"comprobaciones.txt: en la {caso}, «observado» no es lo que se espera de tu aplicación. Repetila.",
               f"comprobaciones.txt: in {caso}, “observed” isn't what's expected of your application. Repeat it.")


def revisar():
    if not (APP / "app.py").is_file() or not (TRABAJO / "comprobaciones.txt").is_file():
        raise Falla("Falta tu copia. Corré: python3 laboratorio.py preparar")
    global IDIOMA
    if "# idioma: en" in (TRABAJO / "comprobaciones.txt").read_text(encoding="utf-8-sig"):
        IDIOMA = "en"
    try:
        import flask  # noqa: F401
        import waitress  # noqa: F401
    except ImportError as error:
        raise Falla(di(f"Este Python no tiene {error.name}. Activá el entorno virtual de cooperativa y probá otra vez.",
                       f"This Python doesn't have {error.name}. Activate cooperativa's virtual environment and try again.")) from None
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(APP))
    bien = True
    partes = [
        (di("la configuración", "the configuration"), revisar_configuracion),
        (di("lo que hace cada valor", "what each value does"), revisar_efecto),
        (di("el servidor", "the server"), revisar_servidor),
        (di("cuando la base falla", "when the database fails"), revisar_fallas),
        (di("tu prueba", "your test"), revisar_prueba),
        (di("el repositorio y el README", "the repository and the README"), revisar_repositorio),
        (di("tu tabla", "your table"), revisar_tabla),
    ]
    for nombre, parte in partes:
        olvidar()
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as carpeta:
            try:
                parte(Path(carpeta).resolve())
                print(di("bien", "ok") + f"   {nombre}")
            except Falla as error:
                bien = False
                print(di("falta", "todo") + f"  {nombre}: {error}")
    print(di("Todo coincide.", "Everything matches.") if bien else di("Todavía no.", "Not yet."))
    return 0 if bien else 1


def main(argumentos):
    global IDIOMA
    if argumentos[:1] == ["preparar"] and len(argumentos) <= 2:
        IDIOMA = (argumentos[1:] or ["es"])[0]
        preparar(IDIOMA)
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
