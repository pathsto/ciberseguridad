"""Arma tu copia y revisa tu aplicación, tus pruebas y tu tabla de casos.

    python3 laboratorio.py preparar [es|en]
    python ../laboratorio.py revisar      (desde trabajo/, con el entorno activado)

El revisor no usa tu arreglos.db: crea bases nuevas en una carpeta temporal, con otras
cuentas, y le hace los pedidos a tu aplicación sin levantar un servidor.
"""
import hashlib
import importlib
import os
import re
import shutil
import sqlite3
import sys
import tempfile
import traceback
import unittest
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from http.cookies import SimpleCookie
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
MODULOS = ("app", "base", "cuentas", "sesiones", "cargar", "test_sesiones")

TABLA = {
    "es": """\
# idioma: es
# Los nueve casos. «previsto» se completa ANTES de probar y después no se cambia.
# Códigos: un número, por ejemplo 200. Filas: cuántas.
#
# caso | previsto | observado
1 código de GET /arreglos sin cookie | |
2 código de POST /entrar con una cuenta que existe y otra contraseña | |
3 código de POST /entrar con una cuenta que no existe | |
4 filas en sesiones después de los casos 2 y 3 | |
5 código de GET /arreglos con el token recién entregado | |
6 código de GET /arreglos con ese token y una letra cambiada | |
7 código de GET /arreglos con el token del caso 5, después de salir con él | |
8 código de GET /arreglos con un token de una sesión vencida | |
9 código de GET /salir | |
""",
    "en": """\
# idioma: en
# The nine cases. Complete "expected" BEFORE testing and don't change it afterwards.
# Codes: a number, for example 200. Rows: how many.
#
# case | expected | observed
1 code of GET /arreglos without a cookie | |
2 code of POST /entrar with an account that exists and a different password | |
3 code of POST /entrar with an account that doesn't exist | |
4 rows in sesiones after cases 2 and 3 | |
5 code of GET /arreglos with the token just handed over | |
6 code of GET /arreglos with that token and one letter changed | |
7 code of GET /arreglos with case 5's token, after signing out with it | |
8 code of GET /arreglos with a token from an expired session | |
9 code of GET /salir | |
""",
}

# Cuentas de la revisión. Las dos primeras tienen la misma contraseña, a propósito.
CLAVE, OTRA = "frase de la revisión uno", "frase de la revisión dos"
ALFA, BETA, GAMA = ("alfa", "Persona Alfa", CLAVE), ("beta", "Persona Beta", CLAVE), ("gama", "Persona Gama", OTRA)

IDIOMA = "es"


def di(es, en):
    return en if IDIOMA == "en" else es


class Falla(Exception):
    """Algo que hay que corregir, dicho para quien estudia."""


def exigir(condicion, es, en):
    if not condicion:
        raise Falla(di(es, en))


# --- Conexiones que cuidan tu base y, si se lo piden, sabotean la aplicación

CONECTAR = sqlite3.connect
abiertas = []
sabotaje = None  # None, "salir" o "vencer"


def alterar(con, consulta):
    """Hace que salir no borre, o que nada venza. Devuelve True si la consulta no tiene que correr."""
    if sabotaje == "salir":
        return bool(re.match(r"\s*DELETE\s+FROM\s+\W?sesiones\b", consulta, re.I))
    if sabotaje == "vencer" and re.match(r"\s*(SELECT|WITH)\b.*\bsesiones\b", consulta, re.I | re.S):
        sqlite3.Cursor(con).execute("UPDATE sesiones SET vence_en = '9999-12-31 23:59:59'")
        con.commit()
    return False


class Cursor(sqlite3.Cursor):
    def execute(self, consulta, valores=()):
        if alterar(self.connection, consulta):
            return super().execute("SELECT 1 WHERE 0")
        return super().execute(consulta, valores)


class Conexion(sqlite3.Connection):
    def cursor(self, factory=Cursor):
        return super().cursor(factory)

    def execute(self, consulta, valores=()):
        return self.cursor().execute(consulta, valores)


def conectar(database, *args, **kwargs):
    """Reemplaza a sqlite3.connect mientras corren tu aplicación y tus pruebas."""
    if Path(os.fsdecode(database)).resolve().parent == TRABAJO:  # la revisión nunca toca tu arreglos.db
        raise Falla(di("se abrió la base de tu carpeta. En las pruebas, create_app recibe otra ruta en DATABASE.",
                       "the database in your folder was opened. In the tests, create_app gets another path in DATABASE."))
    kwargs.setdefault("factory", Conexion)
    con = CONECTAR(database, *args, **kwargs)
    abiertas.append(con)
    return con


def cerrar_todo():
    for con in abiertas:
        try:
            con.close()
        except sqlite3.Error:
            pass
    abiertas.clear()


def consultar(ruta, consulta, valores=()):
    """Mira o cambia la base de la revisión desde afuera de tu aplicación."""
    con = CONECTAR(ruta)
    try:
        with con:
            return con.execute(consulta, valores).fetchall()
    finally:
        con.close()


# --- Tu aplicación

def preparar(idioma):
    if idioma not in TABLA:
        raise Falla("Uso: python3 laboratorio.py preparar [es|en]")
    if TRABAJO.exists():
        raise Falla(di(f"Ya hay una carpeta {TRABAJO.name}. Cambiale el nombre y probá otra vez.",
                       f"There's already a folder called {TRABAJO.name}. Rename it and try again."))
    inicial = AQUI / "inicial"
    shutil.copytree(inicial, TRABAJO, ignore=shutil.ignore_patterns("en", "__pycache__", "*.db"))
    if idioma == "en":
        shutil.copytree(inicial / "en", TRABAJO, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
    (TRABAJO / "casos.txt").write_text(TABLA[idioma], encoding="utf-8")
    print(di("Listo: tu copia está en la carpeta trabajo.", "Done: your copy is in the trabajo folder."))


def explicar(error):
    donde = ""
    for paso in traceback.extract_tb(error.__traceback__):
        if Path(paso.filename).resolve().parent in (TRABAJO, TRABAJO / "templates"):
            donde = f" ({Path(paso.filename).name}:{paso.lineno})"
    return f"{type(error).__name__}: {error}{donde}"


def importar(nombre):
    """Lee otra vez tus archivos, como al arrancar el servidor."""
    for viejo in MODULOS:
        sys.modules.pop(viejo, None)
    try:
        return importlib.import_module(nombre)
    except (Falla, SyntaxError):
        raise
    except Exception as error:
        raise Falla(di(f"{nombre}.py no arranca: ", f"{nombre}.py doesn't start: ") + explicar(error)) from error


class Aplicacion:
    """Tu aplicación con una base nueva, y lo que hace falta para pedirle cosas."""

    def __init__(self, carpeta, nombre, minutos=30):
        self.ruta = Path(carpeta) / f"{nombre}.db"
        modulo = importar("app")
        try:
            self.app = modulo.create_app({"DATABASE": str(self.ruta), "MINUTOS_DE_SESION": minutos, "TESTING": True})
        except Exception as error:
            raise Falla(di("create_app se frenó con ", "create_app stopped with ") + explicar(error)) from error
        exigir(hasattr(self.app, "test_client"), "create_app tiene que terminar con «return app».",
               "create_app has to end with “return app”.")
        exigir(not self.app.debug, "la aplicación queda en modo debug. Sacalo.",
               "the application is left in debug mode. Remove it.")
        self.cliente = self.app.test_client(use_cookies=False)
        self.correr("crear-base")
        try:
            importlib.import_module("cargar").cargar(self.ruta)
        except sqlite3.Error as error:
            raise Falla(di(f"crear-base no deja las tablas de esquema.sql: {error}",
                           f"crear-base doesn't leave the tables in esquema.sql: {error}")) from error

    def correr(self, *argumentos, entrada=None):
        with self.app.app_context():
            resultado = self.app.test_cli_runner().invoke(args=list(argumentos), input=entrada)
        if resultado.exception is not None and not isinstance(resultado.exception, (SystemExit, sqlite3.IntegrityError)):
            raise Falla(f"{argumentos[0]}: " + explicar(resultado.exception)) from resultado.exception
        return resultado

    def crear(self, *cuentas):
        for usuario, nombre, clave in cuentas:
            resultado = self.correr("crear-cuenta", usuario, nombre, entrada=f"{clave}\n{clave}\n")
            exigir(clave not in resultado.output, "crear-cuenta muestra la contraseña en la terminal.",
                   "crear-cuenta shows the password in the terminal.")
            exigir(consultar(self.ruta, "SELECT 1 FROM personas WHERE usuario = ?", (usuario,)),
                   "crear-cuenta termina y la persona no está en la base. ¿Confirmaste el cambio?",
                   "crear-cuenta ends and the person isn't in the database. Did you commit the change?")
        return self

    def pedir(self, metodo, ruta, token=None, datos=None):
        cabeceras = {} if token is None else {"Cookie": f"sesion={token}"}
        try:
            return self.cliente.open(ruta, method=metodo, headers=cabeceras, data=datos)
        except Falla:
            raise
        except Exception as error:
            raise Falla(di(f"{metodo} {ruta}: tu código se frenó con ",
                           f"{metodo} {ruta}: your code stopped with ") + explicar(error)) from error

    def esperar(self, codigo, metodo, ruta, token=None, datos=None, cuando=("", "")):
        respuesta = self.pedir(metodo, ruta, token, datos)
        exigir(respuesta.status_code == codigo,
               f"{metodo} {ruta}{cuando[0]}: se esperaba {codigo} y llegó {respuesta.status_code}.",
               f"{metodo} {ruta}{cuando[1]}: expected {codigo} and got {respuesta.status_code}.")
        if codigo == 303 and ruta != "/entrar":
            exigir(respuesta.headers.get("Location", "").rstrip("/").endswith("/entrar"),
                   f"{metodo} {ruta}{cuando[0]}: el 303 tiene que llevar a /entrar.",
                   f"{metodo} {ruta}{cuando[1]}: the 303 has to lead to /entrar.")
        return respuesta

    def intentar(self, usuario, clave):
        return self.pedir("POST", "/entrar", datos={"usuario": usuario, "clave": clave})

    def entrar(self, cuenta):
        """Entra y devuelve el token y la cookie completa."""
        respuesta = self.intentar(cuenta[0], cuenta[2])
        exigir(respuesta.status_code == 303 and respuesta.headers.get("Location", "").endswith("/arreglos"),
               f"POST /entrar con la contraseña correcta: se esperaba un 303 a /arreglos y llegó {respuesta.status_code}.",
               f"POST /entrar with the right password: expected a 303 to /arreglos and got {respuesta.status_code}.")
        for cabecera in respuesta.headers.getlist("Set-Cookie"):
            cookie = SimpleCookie(cabecera).get("sesion")
            if cookie is not None and cookie.value:
                return cookie.value, cookie
        raise Falla(di("al entrar no llega una cookie que se llame «sesion».", "signing in doesn't bring a cookie called “sesion”."))

    def sesiones(self):
        return consultar(self.ruta, "SELECT hash_token, persona_id, vence_en FROM sesiones")


def texto_visible(html, sin=""):
    """El texto de la página, sin los valores de los campos ni lo que se escribió."""
    partes = []
    lector = HTMLParser(convert_charrefs=True)
    lector.handle_data = partes.append
    lector.feed(html)
    lector.close()
    texto = " ".join("".join(partes).split())
    return texto.replace(sin, "") if sin else texto


# --- Las partes de la revisión

def revisar_cuentas(carpeta):
    from werkzeug.security import check_password_hash
    a = Aplicacion(carpeta, "cuentas").crear(ALFA, BETA)
    todo = consultar(a.ruta, "SELECT usuario, nombre, rol, hash_clave FROM personas WHERE id != 90 ORDER BY usuario")
    for fila, (usuario, nombre, clave) in zip(todo, (ALFA, BETA)):
        exigir(fila[:3] == (usuario, nombre, "vive"), "crear-cuenta no guarda el usuario, el nombre o el rol que recibió.",
               "crear-cuenta doesn't store the usuario, nombre or rol it was given.")
        exigir(not any(clave in str(valor) for valor in fila), "la contraseña quedó guardada tal cual.",
               "the password was stored as it is.")
        try:
            sirve = check_password_hash(fila[3] or "", clave)
        except ValueError:
            sirve = False
        exigir(sirve, "check_password_hash no reconoce lo que se guardó en hash_clave.",
               "check_password_hash doesn't recognise what was stored in hash_clave.")
    exigir(todo[0][3] != todo[1][3], "dos cuentas con la misma contraseña quedaron con el mismo hash.",
           "two accounts with the same password ended up with the same hash.")
    a.correr("crear-cuenta", "alfa", "Otra Persona", entrada=f"{OTRA}\n{OTRA}\n")  # puede avisar o fallar
    exigir(consultar(a.ruta, "SELECT nombre, hash_clave FROM personas WHERE usuario = 'alfa'") == [(ALFA[1], todo[0][3])],
           "crear-cuenta pisa una cuenta que ya existe.", "crear-cuenta overwrites an account that already exists.")
    a.correr("crear-cuenta", "taller", "Taller", "--rol", "mantenimiento", entrada=f"{OTRA}\n{OTRA}\n")
    exigir(consultar(a.ruta, "SELECT rol FROM personas WHERE usuario = 'taller'") == [("mantenimiento",)],
           "crear-cuenta no guarda el rol que se le pide.", "crear-cuenta doesn't store the rol it's asked for.")


def revisar_entrada(carpeta):
    a = Aplicacion(carpeta, "entrada").crear(ALFA, GAMA)
    a.esperar(200, "GET", "/entrar")
    vistas = set()
    for usuario, clave in (("alfa", OTRA), ("nadie", OTRA), ("cuaderno", OTRA), ("alfa", ""), ("nadie", "")):
        respuesta = a.intentar(usuario, clave)
        exigir(respuesta.status_code == 422, f"POST /entrar que no coincide: se esperaba 422 y llegó {respuesta.status_code}.",
               f"POST /entrar that doesn't match: expected 422 and got {respuesta.status_code}.")
        vistas.add(texto_visible(respuesta.text, usuario))
    exigir(len(vistas) == 1, "la página no dice lo mismo cuando falla la cuenta y cuando falla la contraseña.",
           "the page doesn't say the same when the account is wrong and when the password is wrong.")
    exigir(vistas != {texto_visible(a.pedir("GET", "/entrar").text)}, "cuando no coincide, la página no muestra ningún aviso.",
           "when it doesn't match, the page shows no notice.")
    exigir(a.pedir("POST", "/entrar", datos={"usuario": "alfa"}).status_code in (400, 422),
           "un formulario sin el campo clave tiene que rechazarse, sin frenar el programa.",
           "a form without the clave field has to be rejected, without stopping the program.")
    exigir(not a.sesiones(), "un intento que no coincide deja una fila en sesiones.",
           "an attempt that doesn't match leaves a row in sesiones.")

    fuente = (TRABAJO / "sesiones.py").read_text(encoding="utf-8")
    exigir(not re.search(r"^\s*(import|from)\s+random\b", fuente, re.M) or "SystemRandom" in fuente,
           "el token sale del módulo random, que se puede predecir. Usá secrets.",
           "the token comes from the random module, which can be predicted. Use secrets.")
    antes = datetime.now(timezone.utc)
    token, cookie = a.entrar(ALFA)
    exigir(cookie["httponly"], "a la cookie le falta HttpOnly.", "the cookie is missing HttpOnly.")
    exigir(cookie["samesite"].lower() == "lax", "a la cookie le falta SameSite=Lax.", "the cookie is missing SameSite=Lax.")
    exigir(cookie["path"] == "/", "la cookie tiene que valer para todas las rutas: Path=/.",
           "the cookie has to work for every path: Path=/.")
    exigir(len(token) >= 22 and "alfa" not in token, "el token es demasiado corto o se puede armar con datos de la cuenta.",
           "the token is too short or can be built from the account's data.")
    otro, _ = a.entrar(ALFA)
    exigir(otro != token, "entrar dos veces da el mismo token.", "signing in twice gives the same token.")
    filas = a.sesiones()
    exigir(filas, "al entrar no queda ninguna fila en sesiones. ¿Confirmaste el cambio?",
           "signing in leaves no row in sesiones. Did you commit the change?")
    exigir(not any(token in map(str, fila) or otro in map(str, fila) for fila in filas),
           "en la base quedó el token, y no su hash.", "the token was left in the database, instead of its hash.")
    propia = [fila for fila in filas if fila[0] == hashlib.sha256(token.encode()).hexdigest()]
    exigir(propia, "hash_token no es el SHA-256 del token que viaja en la cookie.",
           "hash_token isn't the SHA-256 of the token that travels in the cookie.")
    exigir([(propia[0][1],)] == consultar(a.ruta, "SELECT id FROM personas WHERE usuario = 'alfa'"),
           "la sesión quedó a nombre de otra persona.", "the session was stored under another person's name.")
    try:
        vence = datetime.strptime(propia[0][2].replace("T", " ")[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
    except (AttributeError, ValueError):
        raise Falla(di("vence_en no tiene la forma que da momento().", "vence_en doesn't have the form momento() gives.")) from None
    exigir(abs(vence - antes - timedelta(minutes=30)) < timedelta(minutes=2),
           "vence_en no respeta los minutos de app.config[\"MINUTOS_DE_SESION\"].",
           "vence_en doesn't follow the minutes in app.config[\"MINUTOS_DE_SESION\"].")
    return "" if not cookie["secure"] else di(
        "nota: la cookie lleva Secure. Sin HTTPS, no todos los navegadores la devuelven.",
        "note: the cookie carries Secure. Without HTTPS, not every browser sends it back.")


def revisar_quien(carpeta):
    a = Aplicacion(carpeta, "quien").crear(ALFA, GAMA)
    sin = (" sin sesión", " without a session")
    for ruta in ("/arreglos", "/arreglos/9", "/arreglos/5000"):
        a.esperar(303, "GET", ruta, cuando=sin)
    token, _ = a.entrar(ALFA)
    de_gama, _ = a.entrar(GAMA)
    for ruta in ("/arreglos", "/arreglos/9"):
        for suyo, nombre, ajeno in ((token, ALFA[1], GAMA[1]), (de_gama, GAMA[1], ALFA[1])):
            pagina = a.esperar(200, "GET", ruta, suyo, cuando=(" con sesión", " with a session")).text
            exigir(nombre in pagina and ajeno not in pagina, f"{ruta} no dice quién entró. ¿Le pasás persona a la plantilla?",
                   f"{ruta} doesn't say who signed in. Do you pass persona to the template?")
    a.esperar(404, "GET", "/arreglos/5000", token, cuando=(" con sesión", " with a session"))
    cambiado = ("a" if token[0] != "a" else "b") + token[1:]
    guardado = hashlib.sha256(token.encode()).hexdigest()
    for falso, es, en in ((cambiado, " con una letra cambiada", " with one letter changed"),
                          (guardado, " con lo que está guardado en la base", " with what's stored in the database"),
                          ("", " con la cookie vacía", " with an empty cookie"),
                          ("alfa", " con el nombre de una cuenta", " with an account's name")):
        a.esperar(303, "GET", "/arreglos", falso, cuando=(es, en))
    for minutos, codigo, es, en in ((-1, 303, " con una sesión vencida", " with an expired session"),
                                    (2, 200, " con una sesión que vence en dos minutos", " with a session that expires in two minutes")):
        hora = (datetime.now(timezone.utc) + timedelta(minutes=minutos)).strftime("%Y-%m-%d %H:%M:%S")
        token, _ = a.entrar(ALFA)
        consultar(a.ruta, "UPDATE sesiones SET vence_en = ? WHERE hash_token = ?",
                  (hora, hashlib.sha256(token.encode()).hexdigest()))
        a.esperar(codigo, "GET", "/arreglos", token, cuando=(es, en))
        if codigo == 303:
            a.esperar(303, "GET", "/arreglos/9", token, cuando=(es, en))


def revisar_salida(carpeta):
    a = Aplicacion(carpeta, "salida").crear(ALFA, GAMA)
    token, _ = a.entrar(ALFA)
    en_otro_lado, _ = a.entrar(ALFA)
    de_gama, _ = a.entrar(GAMA)
    a.esperar(405, "GET", "/salir", token)
    a.esperar(200, "GET", "/arreglos", token, cuando=(" después de GET /salir", " after GET /salir"))
    respuesta = a.esperar(303, "POST", "/salir", token)
    a.esperar(303, "GET", "/arreglos", token, cuando=(" con el mismo token, después de salir", " with the same token, after signing out"))
    exigir(hashlib.sha256(token.encode()).hexdigest() not in [fila[0] for fila in a.sesiones()],
           "después de salir, la fila de la sesión sigue en la base.", "after signing out, the session's row is still in the database.")
    a.esperar(200, "GET", "/arreglos", en_otro_lado, cuando=(" con otra sesión de la misma persona", " with another session of the same person"))
    a.esperar(200, "GET", "/arreglos", de_gama, cuando=(" con la sesión de otra persona", " with another person's session"))
    cookies = [SimpleCookie(c).get("sesion") for c in respuesta.headers.getlist("Set-Cookie")]
    exigir(any(c is not None and (c["max-age"] == "0" or "1970" in c["expires"] or not c.value) for c in cookies),
           "al salir, el navegador se queda con la cookie. Pedile que la borre.",
           "on signing out, the browser keeps the cookie. Ask it to delete it.")
    a.esperar(303, "POST", "/salir", cuando=(" sin sesión", " without a session"))
    a.esperar(303, "POST", "/salir", token, cuando=(" por segunda vez", " a second time"))


def delatar(ruta):
    """Un sabotaje: la página cuenta que la cuenta no existe."""
    from flask import request

    def cambiar(respuesta):
        if request.method == "POST" and request.path == "/entrar" and respuesta.status_code not in (302, 303):
            if not consultar(ruta, "SELECT 1 FROM personas WHERE usuario = ?", (request.form.get("usuario", ""),)):
                respuesta.set_data('<p role="alert">Esa cuenta no existe. / That account does not exist.</p>')
        return respuesta
    return cambiar


def correr_pruebas(rota=None):
    """Corre tus pruebas, con la aplicación sana o con una parte rota a propósito."""
    global sabotaje
    app = importar("app")
    original = app.create_app

    def create_app(config=None):
        nueva = original(config)
        if rota == "mensaje":
            nueva.after_request(delatar(nueva.config["DATABASE"]))
        return nueva

    app.create_app = create_app
    sabotaje = rota if rota != "mensaje" else None
    try:
        pruebas = importlib.import_module("test_sesiones")
        resultado = unittest.TestResult()
        unittest.defaultTestLoader.loadTestsFromModule(pruebas).run(resultado)
    except (Falla, SyntaxError):
        raise
    except Exception as error:
        raise Falla(di("test_sesiones.py no arranca: ", "test_sesiones.py doesn't start: ") + explicar(error)) from error
    finally:
        sabotaje = None
    return resultado


def revisar_pruebas(carpeta):
    sana = correr_pruebas()
    for prueba, motivo in sana.failures + sana.errors:
        raise Falla(f"{prueba.id().rsplit('.', 1)[-1]}: {motivo.strip().splitlines()[-1]}")
    exigir(sana.testsRun and not sana.skipped, "no hay pruebas, o alguna se saltea.", "there are no tests, or some are skipped.")
    for rota, es, en in (
            ("salir", "si se quita la línea que borra la fila, tus pruebas siguen pasando. ¿Vuelven a mandar el mismo token después de salir?",
             "with the line that deletes the row removed, your tests still pass. Do they send the same token again after signing out?"),
            ("vencer", "si las sesiones nunca vencen, tus pruebas siguen pasando.", "if sessions never expire, your tests still pass."),
            ("mensaje", "si la página avisa que la cuenta no existe, tus pruebas siguen pasando.",
             "if the page says that the account doesn't exist, your tests still pass.")):
        resultado = correr_pruebas(rota)
        exigir(resultado.failures or resultado.errors, es, en)


def leer_tabla():
    tabla = {}
    for linea in (TRABAJO / "casos.txt").read_text(encoding="utf-8-sig").splitlines():
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        partes = [parte.strip() for parte in linea.split("|")]
        clave = (partes[0].split() or [""])[0]
        exigir(clave not in tabla, f"casos.txt: el caso {clave} está dos veces.", f"casos.txt: case {clave} is there twice.")
        tabla[clave] = partes[1:3]
    return tabla


def revisar_tabla(carpeta):
    """Repite los casos con tu aplicación."""
    tabla = leer_tabla()
    a = Aplicacion(carpeta, "casos").crear(ALFA)

    def codigo(metodo, ruta, token=None):
        return a.pedir(metodo, ruta, token).status_code

    visto = {"1": codigo("GET", "/arreglos"), "2": a.intentar("alfa", OTRA).status_code,
             "3": a.intentar("nadie", OTRA).status_code, "4": len(a.sesiones())}
    token, _ = a.entrar(ALFA)
    visto["5"] = codigo("GET", "/arreglos", token)
    visto["6"] = codigo("GET", "/arreglos", ("a" if token[0] != "a" else "b") + token[1:])
    a.pedir("POST", "/salir", token)
    visto["7"] = codigo("GET", "/arreglos", token)
    token, _ = a.entrar(ALFA)
    consultar(a.ruta, "UPDATE sesiones SET vence_en = '2001-01-01 00:00:00'")
    visto["8"] = codigo("GET", "/arreglos", token)
    visto["9"] = codigo("GET", "/salir")
    for caso, valor in visto.items():
        previsto, observado = (tabla.get(caso, []) + ["", ""])[:2]
        exigir(previsto and observado, f"casos.txt: falta completar el caso {caso}.", f"casos.txt: case {caso} isn't complete.")
        exigir(re.fullmatch("[0-9]+", previsto) and re.fullmatch("[0-9]+", observado),
               f"casos.txt: en el caso {caso} va un número.", f"casos.txt: case {caso} takes a number.")
        exigir(int(observado) == valor, f"casos.txt: en el caso {caso}, «observado» no es lo que da tu aplicación. Repetilo.",
               f"casos.txt: in case {caso}, “observed” isn't what your application gives. Repeat it.")


def revisar():
    if not (TRABAJO / "app.py").is_file() or not (TRABAJO / "casos.txt").is_file():
        raise Falla("Falta tu copia. Corré: python3 laboratorio.py preparar")
    global IDIOMA
    if "# idioma: en" in (TRABAJO / "casos.txt").read_text(encoding="utf-8-sig"):
        IDIOMA = "en"
    try:
        import flask  # noqa: F401
    except ImportError:
        raise Falla(di("Este Python no tiene Flask. Activá el entorno virtual y probá otra vez.",
                       "This Python doesn't have Flask. Activate the virtual environment and try again."))
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(TRABAJO))
    sqlite3.connect = conectar
    bien = True
    partes = [
        (di("las cuentas", "the accounts"), revisar_cuentas),
        (di("la entrada", "signing in"), revisar_entrada),
        (di("quién pide", "who is asking"), revisar_quien),
        (di("la salida", "signing out"), revisar_salida),
        (di("tus pruebas", "your tests"), revisar_pruebas),
        (di("tu tabla", "your table"), revisar_tabla),
    ]
    for nombre, parte in partes:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as carpeta:
            try:
                nota = parte(Path(carpeta).resolve())
                print(di("bien", "ok") + f"   {nombre}")
                if nota:
                    print(f"       {nota}")
            except SyntaxError as error:
                bien = False
                print(di("falta", "todo") + f"  {nombre}: {error.filename}:{error.lineno}: {error.msg}")
            except Falla as error:
                bien = False
                print(di("falta", "todo") + f"  {nombre}: {error}")
            finally:
                cerrar_todo()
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
