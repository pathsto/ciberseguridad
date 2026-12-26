"""Arma tu copia y revisa tus envíos, tus reglas, tu ruta, tu programa y tu tabla.

    python3 laboratorio.py preparar [es|en]
    python ../laboratorio.py revisar      (desde trabajo/, con el entorno activado)

El revisor no guarda las respuestas de la tabla: manda tus diez envíos a la aplicación
inicial y a la tuya, sin levantar tu servidor y con bases temporales, y compara.
"""
import ast
import http.server
import importlib
import logging
import os
import re
import shutil
import sqlite3
import sys
import tempfile
import threading
import traceback
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qsl, urljoin, urlsplit

AQUI = Path(__file__).resolve().parent
INICIAL = AQUI / "inicial"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
CAMPOS = ("titulo", "detalle", "sector")
MODULOS = ("app", "base", "reglas", "envios", "enviar")

TABLA = {
    "es": """\
# idioma: es
# «previsto» se completa ANTES de mandar y después no se cambia.
#
# PARTE 2. La aplicación sin reglas, con enviar.py.
# previsto: entra o no entra. código: el que llegó. frenó: base, si lo frenó la base; nada, si entró.
# envío | previsto | código | frenó
{sin}
#
# PARTE 5. La aplicación con tus reglas.
# previsto y programa: el código, con enviar.py.
# pantalla: el código, con el navegador; no, si la página no te dejó armarlo o mandarlo tal cual.
# frenó: qué lo paró primero desde la pantalla: navegador, servidor, base o nada.
# si en pantalla va no, frenó es navegador, también si la página no tiene cómo armarlo.
# envío | previsto | programa | pantalla | frenó
{con}
#
# FILAS NUEVAS después de mandar los diez, una sola vez cada uno.
# cuáles | previstas | contadas
sin reglas, programa | |
con reglas, programa | |
con reglas, pantalla | |
""",
    "en": """\
# idioma: en
# "expected" is completed BEFORE sending and isn't changed afterwards.
#
# PART 2. The application without rules, with enviar.py.
# expected: gets in or stays out. code: the one that arrived. stopped by: database, or nothing if it got in.
# submission | expected | code | stopped by
{sin}
#
# PART 5. The application with your rules.
# expected and program: the code, with enviar.py.
# screen: the code, with the browser; no, if the page didn't let you build it or send it as it is.
# stopped by: what stopped it first from the screen: browser, server, database or nothing.
# if screen is no, stopped by is browser, also if the page has no way of building it.
# submission | expected | program | screen | stopped by
{con}
#
# NEW ROWS after sending all ten, once each.
# which | expected | counted
without rules, program | |
with rules, program | |
with rules, screen | |
""",
}
PALABRAS = {
    "entra": "entra", "gets in": "entra", "no entra": "no entra", "stays out": "no entra",
    "no": "no", "nada": "nada", "nothing": "nada", "base": "base", "database": "base",
    "navegador": "navegador", "browser": "navegador", "servidor": "servidor", "server": "servidor",
    "sin reglas, programa": "sin", "without rules, program": "sin",
    "con reglas, programa": "con", "with rules, program": "con",
    "con reglas, pantalla": "pantalla", "with rules, screen": "pantalla",
}

IDIOMA = "es"


def di(es, en):
    return en if IDIOMA == "en" else es


class Falla(Exception):
    """Algo que hay que corregir, dicho para quien estudia."""


def exigir(condicion, es, en):
    if not condicion:
        raise Falla(di(es, en))


def junto(texto):
    return " ".join(texto.split())


class Pagina(HTMLParser):
    """Los campos del formulario, con sus límites y su valor, y el texto que rodea a cada uno."""

    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.html, self.campos, self.zonas, self.texto = html, {}, [["", ""]], ""
        self.en_formulario, self.abierto, self.opcion, self.callar = False, None, None, 0
        self.feed(html)
        self.close()

    def handle_starttag(self, nombre, atributos):
        dado = {clave: valor or "" for clave, valor in atributos}
        if nombre == "form":
            self.en_formulario = True
            self.zonas = [["", ""]]
        elif nombre in ("script", "style", "template", "title"):
            self.callar += 1
        elif nombre in ("input", "textarea", "select") and dado.get("name") in CAMPOS:
            campo = {"etiqueta": nombre, "exige": "required" in dado, "maximo": dado.get("maxlength", ""),
                     "valor": dado.get("value", ""), "opciones": [], "elegida": None, "tipo": dado.get("type", "text")}
            self.campos[dado["name"]] = campo
            self.zonas.append([dado["name"], ""])
            self.abierto = campo if nombre != "input" else None
        elif nombre == "option" and self.abierto:
            self.opcion = [dado.get("value"), "", "selected" in dado]

    def cerrar_opcion(self):
        if self.opcion and self.abierto:
            valor, texto, elegida = self.opcion
            valor = junto(texto) if valor is None else valor
            self.abierto["opciones"].append(valor)
            if elegida:
                self.abierto["elegida"] = valor
        self.opcion = None

    def handle_endtag(self, nombre):
        if nombre == "form":
            self.en_formulario = False
            self.zonas.append(["", ""])
        elif nombre in ("script", "style", "template", "title"):
            self.callar = max(0, self.callar - 1)
        elif nombre == "option":
            self.cerrar_opcion()
        elif nombre in ("textarea", "select"):
            self.cerrar_opcion()
            self.abierto = None

    def handle_data(self, datos):
        if self.abierto is not None:
            if self.opcion is not None:
                self.opcion[1] += datos
            elif self.abierto["etiqueta"] == "textarea":
                self.abierto["valor"] += datos
        elif not self.callar:
            self.zonas[-1][1] += datos
            self.texto += datos

    def valor(self, nombre):
        campo = self.campos[nombre]
        if campo["etiqueta"] == "select":
            if campo["elegida"] is not None:
                return campo["elegida"]
            return campo["opciones"][0] if campo["opciones"] else ""
        return campo["valor"].replace("\r\n", "\n").strip()

    def al_lado(self, nombre, texto):
        """¿Está ese texto entre el campo anterior y el siguiente?"""
        for lugar, (dueno, despues) in enumerate(self.zonas):
            if dueno == nombre:
                antes = self.zonas[lugar - 1][1] if lugar else ""
                return junto(texto) in junto(antes) or junto(texto) in junto(despues)
        return False


def preparar(idioma):
    if idioma not in TABLA:
        raise Falla("Uso: python3 laboratorio.py preparar [es|en]")
    if TRABAJO.exists():
        raise Falla(di(f"Ya hay una carpeta {TRABAJO.name}. Cambiale el nombre y probá otra vez.",
                       f"There's already a folder called {TRABAJO.name}. Rename it and try again."))
    shutil.copytree(INICIAL, TRABAJO, ignore=shutil.ignore_patterns("__pycache__", "*.db"))
    tabla = TABLA[idioma].format(sin="\n".join(f"sin {n} | | |" if idioma == "es" else f"without {n} | | |"
                                               for n in range(1, 11)),
                                 con="\n".join(f"con {n} | | | |" if idioma == "es" else f"with {n} | | | |"
                                               for n in range(1, 11)))
    (TRABAJO / "envios.txt").write_text(tabla, encoding="utf-8")
    print(di("Listo: tu copia está en la carpeta trabajo.",
             "Done: your copy is in the trabajo folder."))


# --- La aplicación, con una base temporal ---

def explicar(error):
    donde = ""
    for paso in traceback.extract_tb(error.__traceback__):
        if Path(paso.filename).resolve().parent in (TRABAJO, TRABAJO / "templates"):
            donde = f" ({Path(paso.filename).name}:{paso.lineno})"
    return f"{type(error).__name__}: {error}{donde}"


def importar(nombre, carpeta=TRABAJO):
    """Importa un módulo de esa carpeta, sin mezclarlo con el del mismo nombre de la otra."""
    for modulo in MODULOS:
        sys.modules.pop(modulo, None)
    sys.path.insert(0, str(carpeta))
    try:
        return importlib.import_module(nombre)
    except SyntaxError:
        raise
    except Exception as error:
        raise Falla(di(f"{nombre}.py no arranca: ", f"{nombre}.py doesn't start: ") + explicar(error)) from error
    finally:
        sys.path.remove(str(carpeta))


class Aplicacion:
    def __init__(self, carpeta=TRABAJO):
        self.tmp = tempfile.TemporaryDirectory()
        self.archivo = str(Path(self.tmp.name) / "prueba.db")
        modulo = importar("app", carpeta)
        sys.modules["base"].crear(self.archivo)
        try:
            self.app = modulo.create_app({"DATABASE": self.archivo})
        except Exception as error:
            raise Falla(di("app.py no arranca: ", "app.py doesn't start: ") + explicar(error)) from error
        exigir(hasattr(self.app, "test_client"), "create_app tiene que terminar con «return app».",
               "create_app has to end with “return app”.")
        exigir(not self.app.debug, "La aplicación queda en modo debug. Sacalo.",
               "The application is left in debug mode. Remove it.")
        self.error = None
        self.app.handle_exception = self.anotar(self.app.handle_exception)
        self.app.logger.disabled = True

    def anotar(self, siguiente):
        def con_nota(error):
            self.error = error
            return siguiente(error)
        return con_nota

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.tmp.cleanup()

    def filas(self):
        conexion = sqlite3.connect(self.archivo)
        conexion.row_factory = sqlite3.Row
        filas = [dict(fila) for fila in conexion.execute("SELECT * FROM arreglos ORDER BY id")]
        conexion.close()
        return filas

    def pedir(self, metodo, ruta, campos=None):
        self.error = None
        respuesta = self.app.test_client().open(ruta, method=metodo, data=campos)
        return respuesta.status_code, respuesta.headers.get("Location"), respuesta.get_data(as_text=True)

    def mandar(self, campos):
        """Devuelve código, Location, HTML y cuántas filas se sumaron."""
        antes = len(self.filas())
        codigo, lugar, html = self.pedir("POST", "/arreglos", campos)
        return codigo, lugar, html, len(self.filas()) - antes


# --- Lo que se revisa ---

def revisar_fuente():
    for archivo in ("app.py", "reglas.py", "envios.py", "enviar.py"):
        arbol = ast.parse((TRABAJO / archivo).read_text(encoding="utf-8-sig"), archivo)
        for nodo in ast.walk(arbol):
            if isinstance(nodo, ast.keyword) and nodo.arg == "debug":
                exigir(isinstance(nodo.value, ast.Constant) and not nodo.value.value,
                       f"{archivo} prende el modo debug. Sacalo.", f"{archivo} turns debug mode on. Remove it.")
            if isinstance(nodo, ast.Constant):
                exigir(nodo.value not in ("0.0.0.0", "::"),
                       f"{archivo} escucha en todas las interfaces. Tiene que ser 127.0.0.1.",
                       f"{archivo} listens on every interface. It has to be 127.0.0.1.")
    Aplicacion().__exit__()


def leer_envios():
    envios = importar("envios").ENVIOS
    exigir(isinstance(envios, dict) and list(envios) == list(range(1, 11)),
           "envios.py: ENVIOS tiene que ir del 1 al 10, en orden.",
           "envios.py: ENVIOS has to go from 1 to 10, in order.")
    for numero, campos in envios.items():
        exigir(isinstance(campos, dict) and campos, f"envios.py: falta completar el {numero}.",
               f"envios.py: {numero} isn't complete.")
        exigir(all(isinstance(v, str) for v in [*campos, *campos.values()]),
               f"envios.py: en el {numero}, los nombres y los valores van entre comillas.",
               f"envios.py: in {numero}, names and values go between quotes.")
    return envios


def revisar_envios():
    envios = leer_envios()
    sectores = importar("reglas", INICIAL).SECTORES
    vale = {"titulo": lambda v: 1 <= len(v.strip()) <= 80, "detalle": lambda v: 1 <= len(v.strip()) <= 500,
            "sector": lambda v: v in sectores}

    def bien(campos, salvo=()):
        return all(campo in campos and vale[campo](campos[campo]) for campo in CAMPOS if campo not in salvo)

    justo = {n: set(c) == set(CAMPOS) for n, c in envios.items()}
    e = envios
    pide = {
        1: justo[1] and bien(e[1]),
        2: justo[2] and not any(e[2].values()),
        3: justo[3] and bien(e[3], ["titulo"]) and e[3]["titulo"] != "" and not e[3]["titulo"].strip(),
        4: justo[4] and bien(e[4], ["titulo"]) and len(e[4]["titulo"].strip()) == 81,
        5: justo[5] and bien(e[5]) and len(e[5]["titulo"].strip()) == 80,
        6: justo[6] and bien(e[6], ["sector"]) and e[6]["sector"].strip() not in ("", *sectores),
        7: justo[7] and bien(e[7]) and "'" in e[7]["detalle"],
        8: len(set(CAMPOS) - set(e[8])) == 1 and set(e[8]) < set(CAMPOS) and bien(e[8], set(CAMPOS) - set(e[8])),
        9: set(e[9]) == {*CAMPOS, "estado"} and bien(e[9]) and e[9]["estado"] == "cerrado",
        10: e[10] not in [e[n] for n in range(1, 10)],
    }
    for numero, cumple in pide.items():
        exigir(cumple, f"envios.py: el {numero} no es lo que dice su comentario. Leelo otra vez.",
               f"envios.py: {numero} isn't what its comment says. Read it again.")


def revisar_reglas():
    reglas = importar("reglas")
    base = {"titulo": "Timbre sin sonido", "detalle": "No suena.", "sector": "Entrada"}

    def pasar(cambios):
        formulario = {k: v for k, v in {**base, **cambios}.items() if v is not None}
        try:
            datos = reglas.limpiar(formulario)
            errores = reglas.revisar(datos)
        except Exception as error:
            raise Falla(di("reglas.py se frenó con ", "reglas.py stopped with ") + explicar(error)
                        + di(f". Envío: {resumen(cambios)}", f". Submission: {resumen(cambios)}")) from error
        exigir(isinstance(errores, dict), "revisar tiene que devolver un diccionario; {} si está todo bien.",
               "revisar has to return a dictionary; {} if everything is fine.")
        exigir(all(isinstance(m, str) and m.strip() for m in errores.values()),
               "revisar: el motivo de cada campo es un texto, y no puede estar vacío.",
               "revisar: the reason for each field is a text, and it can't be empty.")
        exigir(set(errores) <= set(CAMPOS), "revisar: las claves son titulo, detalle y sector.",
               "revisar: the keys are titulo, detalle and sector.")
        return set(errores)

    def resumen(cambios):
        return ", ".join(f"{k}={v[:24]!r}{'…' if len(v) > 24 else ''} ({len(v)})" if v is not None
                         else di(f"sin {k}", f"no {k}") for k, v in cambios.items())

    sirven = [{}, {"titulo": "X"}, {"titulo": "x" * 80}, {"titulo": "ñ" * 80}, {"detalle": "y"},
              {"titulo": "  Timbre  "}, {"titulo": " " + "x" * 80 + " "}, {"detalle": "y" * 500},
              {"detalle": "a\r\n" * 249 + "a"}, {"detalle": "Avisar a la señora D'Arco"}, {"titulo": 'Cartel <SALIDA> & "PASE"'},
              {"titulo": "2 focos; uno -- el del hall -- titila"}, *({"sector": s} for s in reglas.SECTORES)]
    for cambios in sirven:
        malos = pasar(cambios)
        exigir(not malos, f"revisar rechaza algo que cumple: {resumen(cambios)}.",
               f"revisar rejects something that meets the rules: {resumen(cambios)}.")
    no_sirven = [{campo: valor} for campo in CAMPOS for valor in ("", "   ", None)]
    no_sirven += [{"titulo": "x" * 81}, {"titulo": "x" * 5000}, {"detalle": "y" * 501}, {"sector": "Altillo"},
                  {"sector": "Patio y algo"}, {"sector": "Pat"}, {"sector": "Garaje, Patio"},
                  {campo: "" for campo in CAMPOS}, {"titulo": "x" * 81, "sector": "Altillo"},
                  {"detalle": "y" * 501, "titulo": ""}]
    for cambios in no_sirven:
        malos = pasar(cambios)
        exigir(malos, f"revisar deja pasar esto: {resumen(cambios)}.",
               f"revisar lets this through: {resumen(cambios)}.")
        exigir(malos == set(cambios), f"revisar no señala justo los campos que fallan. Envío: {resumen(cambios)}.",
               f"revisar doesn't point out exactly the fields that fail. Submission: {resumen(cambios)}.")


def revisar_ruta():
    with Aplicacion() as app:
        def mandar(campos):
            antes = len(app.filas())
            resultado = app.mandar(campos)
            if app.error is not None:
                raise Falla(di("POST /arreglos: la aplicación se frenó con ",
                               "POST /arreglos: the application stopped with ") + explicar(app.error))
            return (*resultado[:3], app.filas()[antes:])

        def pagina(html, donde):
            leida = Pagina(html)
            exigir(set(leida.campos) == set(CAMPOS), f"{donde}: tiene que mostrar el formulario, con sus tres campos.",
                   f"{donde}: it has to show the form, with its three fields.")
            return leida

        def nuevo():
            codigo, _, html = app.pedir("GET", "/arreglos/nuevo")
            exigir(codigo == 200, f"GET /arreglos/nuevo: se esperaba 200 y llegó {codigo}.",
                   f"GET /arreglos/nuevo: expected 200 and got {codigo}.")
            leida = pagina(html, "GET /arreglos/nuevo")
            exigir(not any(leida.valor(campo) for campo in CAMPOS),
                   "GET /arreglos/nuevo: el formulario tiene que empezar vacío.",
                   "GET /arreglos/nuevo: the form has to start empty.")
            for campo in CAMPOS:
                exigir(leida.campos[campo]["exige"], f"nuevo.html: {campo} perdió su required. Es una ayuda: dejala.",
                       f"nuevo.html: {campo} lost its required. It's a help: leave it.")

        nuevo()
        bueno = {"titulo": "  Farol del patio  ", "detalle": "Lo vio la señora D'Arco.\r\nDe noche.", "sector": "Patio"}
        codigo, lugar, _, filas = mandar({**bueno, "estado": "cerrado", "creado_por": "2", "id": "900"})
        exigir(codigo == 303, f"Un envío válido tiene que responder 303 y llegó {codigo}.",
               f"A valid submission has to answer 303 and {codigo} arrived.")
        exigir(len(filas) == 1, f"Un envío válido tiene que sumar una fila y sumó {len(filas)}.",
               f"A valid submission has to add one row and it added {len(filas)}.")
        fila = filas[0]
        exigir(fila["titulo"] == "Farol del patio" and fila["sector"] == "Patio"
               and fila["detalle"] == "Lo vio la señora D'Arco.\nDe noche.",
               "Lo guardado no es lo que devolvió limpiar: ¿guardás otra cosa que la que revisaste?",
               "What was saved isn't what limpiar returned: are you saving something other than what you checked?")
        exigir(fila["estado"] == "nuevo" and fila["creado_por"] == 1,
               "El estado y quién lo creó los pone el servidor. Se tomaron de lo que llegó.",
               "The status and who created it are set by the server. They were taken from what arrived.")
        destino = urlsplit(urljoin("http://127.0.0.1/arreglos", lugar or "")).path
        exigir(lugar and app.pedir("GET", destino)[0] == 200 and destino != "/arreglos/nuevo",
               f"El 303 tiene que llevar a la lista o al arreglo guardado, y lleva a {lugar}.",
               f"The 303 has to lead to the list or to the saved repair, and it leads to {lugar}.")
        exigir(len(app.filas()) == 4, "Abrir la página a la que lleva el 303 sumó una fila.",
               "Opening the page the 303 leads to added a row.")

        reglas = sys.modules["reglas"]
        escrito = {"titulo": 'Cartel "SALIDA" <samp>', "detalle": "Se cae </textarea><samp> & hace ruido", "sector": "Garaje"}
        casos = [{"titulo": ""}, {"titulo": "   "}, {"titulo": "x" * 81}, {"detalle": ""}, {"detalle": "y" * 501}, {"sector": ""},
                 {"sector": "Altillo"}, {"titulo": None}, {"detalle": None}, {"sector": None}, {c: "" for c in CAMPOS}]
        for cambios in casos:
            campos = {k: v for k, v in {**escrito, **cambios}.items() if v is not None}
            donde = di("Con ", "With ") + ", ".join(
                di(f"{k} ausente", f"{k} missing") if v is None else f"{k}={v[:12]!r}" for k, v in cambios.items())
            codigo, _, html, filas = mandar(campos)
            exigir(not filas, f"{donde}: se guardó igual.", f"{donde}: it was saved anyway.")
            exigir(codigo == 422, f"{donde}: se esperaba 422 y llegó {codigo}.", f"{donde}: expected 422 and got {codigo}.")
            leida = pagina(html, donde)
            exigir("<samp>" not in html, f"{donde}: lo escrito llegó a la página sin escapar. ¿Usaste |safe?",
                   f"{donde}: what was typed reached the page unescaped. Did you use |safe?")
            motivos = reglas.revisar(reglas.limpiar(campos))
            exigir(isinstance(motivos, dict), "revisar tiene que devolver un diccionario; {} si está todo bien.",
                   "revisar has to return a dictionary; {} if everything is fine.")
            for campo, motivo in motivos.items():
                exigir(leida.al_lado(campo, motivo), f"{donde}: el motivo no está al lado del campo {campo}.",
                       f"{donde}: the reason isn't next to the field {campo}.")
            for campo in CAMPOS:
                if campo not in cambios:
                    exigir(leida.valor(campo) == escrito[campo],
                           f"{donde}: el campo {campo} estaba bien y se perdió lo escrito.",
                           f"{donde}: the field {campo} was fine and what was typed got lost.")
                if len(cambios.get(campo) or "") > 80 and campo != "sector":
                    exigir(leida.valor(campo) == cambios[campo],
                           f"{donde}: se perdió lo escrito en {campo}. Corregir es más fácil que escribir de nuevo.",
                           f"{donde}: what was typed in {campo} got lost. Correcting is easier than typing it again.")
        nuevo()


def revisar_programa():
    recibido = []

    class Prueba(http.server.BaseHTTPRequestHandler):
        def responder(self, codigo, lugar=None, texto="<p>canción</p>"):
            cuerpo = texto.encode("utf-8")
            self.send_response(codigo)
            if lugar:
                self.send_header("Location", lugar)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(cuerpo)))
            self.end_headers()
            self.wfile.write(cuerpo)

        def do_GET(self):
            recibido.append(("GET", self.path, ""))
            self.responder(200)

        def do_POST(self):
            cuerpo = self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode("utf-8", "replace")
            recibido.append(("POST", self.headers.get("Content-Type", ""), cuerpo))
            codigo = int(self.path.strip("/"))
            self.responder(codigo, "/otra" if codigo == 303 else None)

        def log_message(self, *_):
            pass

    programa = importar("enviar")
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Prueba)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    campos = {"titulo": "Farol & cía. = ñ", "detalle": "Señora D'Arco\ny otra", "extra": ""}
    try:
        for codigo in (303, 422, 500, 200):
            recibido.clear()
            try:
                dio = programa.mandar(dict(campos), f"http://127.0.0.1:{servidor.server_address[1]}/{codigo}")
            except NotImplementedError as error:
                raise Falla(di("enviar.py: falta escribir mandar.", "enviar.py: mandar isn't written yet.")) from error
            except Exception as error:
                raise Falla(di(f"enviar.py: con una respuesta {codigo}, mandar se frenó con ",
                               f"enviar.py: with a {codigo} response, mandar stopped with ") + explicar(error)) from error
            exigir(isinstance(dio, (tuple, list)) and len(dio) == 3,
                   "enviar.py: mandar tiene que devolver tres cosas: código, Location y HTML.",
                   "enviar.py: mandar has to return three things: code, Location and HTML.")
            exigir(recibido and recibido[0][0] == "POST", "enviar.py: mandar tiene que hacer un POST.",
                   "enviar.py: mandar has to make a POST.")
            exigir(len(recibido) == 1, "enviar.py: mandar hizo más de un pedido. ¿Siguió el 303?",
                   "enviar.py: mandar made more than one request. Did it follow the 303?")
            exigir(dict(parse_qsl(recibido[0][2], keep_blank_values=True)) == campos
                   and recibido[0][1].startswith("application/x-www-form-urlencoded"),
                   "enviar.py: lo que llega no son esos campos con esos valores. Mirá urlencode.",
                   "enviar.py: what arrives isn't those fields with those values. Look at urlencode.")
            exigir(dio[0] == codigo, f"enviar.py: llegó {codigo} y mandar devolvió {dio[0]!r}.",
                   f"enviar.py: {codigo} arrived and mandar returned {dio[0]!r}.")
            exigir(dio[1] == ("/otra" if codigo == 303 else None), "enviar.py: mandar no devuelve Location.",
                   "enviar.py: mandar doesn't return Location.")
            exigir(dio[2] == "<p>canción</p>", "enviar.py: mandar no devuelve el HTML que llegó, como texto.",
                   "enviar.py: mandar doesn't return the HTML that arrived, as text.")
    finally:
        servidor.shutdown()
        servidor.server_close()


def deja_la_pagina(campos, pagina):
    """¿Se puede armar y mandar ese envío, tal cual, desde la página?"""
    if set(campos) != set(pagina.campos):
        return False
    for nombre, valor in campos.items():
        campo = pagina.campos[nombre]
        valor = valor.replace("\r\n", "\n")
        largo = len(valor.encode("utf-16-le")) // 2  # como cuenta maxlength
        if campo["exige"] and not valor or campo["maximo"].isdigit() and largo > int(campo["maximo"]):
            return False
        if campo["etiqueta"] == "select" and valor not in campo["opciones"]:
            return False
        if campo["etiqueta"] == "input" and re.search(r"[\r\n]", valor):
            return False
    return True


def observar():
    """Manda los diez a las dos aplicaciones y anota lo que pasó."""
    envios = leer_envios()
    visto = {"sin": {}, "con": {}, "filas": {"sin": 0, "con": 0, "pantalla": 0}}
    with Aplicacion(INICIAL) as sin:
        for numero, campos in envios.items():
            codigo, _, _, filas = sin.mandar(campos)
            visto["sin"][numero] = (str(codigo), "nada" if filas else "base")
            visto["filas"]["sin"] += filas
    with Aplicacion() as con:
        pagina = Pagina(con.pedir("GET", "/arreglos/nuevo")[2])
        for numero, campos in envios.items():
            codigo, _, _, filas = con.mandar(campos)
            visto["filas"]["con"] += filas
            freno = "nada" if filas else "base" if isinstance(con.error, sqlite3.Error) else "servidor"
            if deja_la_pagina(campos, pagina):
                visto["filas"]["pantalla"] += filas
                visto["con"][numero] = (str(codigo), str(codigo), freno)
            else:
                visto["con"][numero] = (str(codigo), "no", "navegador")
    return visto


def leer_tabla():
    filas = {}
    for linea in (TRABAJO / "envios.txt").read_text(encoding="utf-8-sig").splitlines():
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        partes = [junto(parte).lower().strip("«»\"'“”") for parte in linea.split("|")]
        clave = re.sub(r"\s*,\s*", ", ", partes[0]).replace("without ", "sin ").replace("with ", "con ")
        clave = re.sub(r"^(con|sin) rules", lambda m: {"con": "with", "sin": "without"}[m[1]] + " rules", clave)
        clave = PALABRAS.get(clave, clave)
        exigir(clave not in filas, f"envios.txt: «{partes[0]}» está dos veces.", f"envios.txt: “{partes[0]}” is there twice.")
        filas[clave] = [PALABRAS.get(parte, parte) for parte in partes[1:]]
    return filas


def revisar_tabla():
    tabla, visto = leer_tabla(), observar()

    def fila(clave, cuantas, nombre):
        dada = tabla.get(clave, [])
        exigir(len([c for c in dada[:cuantas] if c]) == cuantas, f"envios.txt: falta completar «{nombre}».",
               f"envios.txt: “{nombre}” isn't complete.")
        return dada[:cuantas]

    titulos = {"es": ("sin", "con"), "en": ("without", "with")}[IDIOMA]
    for numero, (codigo, freno) in visto["sin"].items():
        nombre = f"{titulos[0]} {numero}"
        previsto, dado, quien = fila(f"sin {numero}", 3, nombre)
        exigir(previsto in ("entra", "no entra"), f"envios.txt: en «{nombre}», previsto es entra o no entra.",
               f"envios.txt: in “{nombre}”, expected is gets in or stays out.")
        exigir(dado == codigo, f"envios.txt: en «{nombre}», ese no es el código que da la aplicación inicial.",
               f"envios.txt: in “{nombre}”, that isn't the code the initial application gives.")
        exigir(quien == freno, f"envios.txt: en «{nombre}», revisá qué lo frenó. ¿Hay una fila nueva?",
               f"envios.txt: in “{nombre}”, check what stopped it. Is there a new row?")
    for numero, (codigo, pantalla, freno) in visto["con"].items():
        nombre = f"{titulos[1]} {numero}"
        previsto, dado, vista, quien = fila(f"con {numero}", 4, nombre)
        exigir(re.fullmatch("[1-5][0-9][0-9]", previsto), f"envios.txt: en «{nombre}», previsto es un código de tres cifras.",
               f"envios.txt: in “{nombre}”, expected is a three-digit code.")
        exigir(dado == codigo, f"envios.txt: en «{nombre}», ese no es el código que da tu aplicación al programa.",
               f"envios.txt: in “{nombre}”, that isn't the code your application gives the program.")
        exigir(vista == pantalla, f"envios.txt: en «{nombre}», probá otra vez desde la página, con el envío tal cual.",
               f"envios.txt: in “{nombre}”, try again from the page, with the submission exactly as it is.")
        exigir(quien == freno, f"envios.txt: en «{nombre}», revisá qué lo frenó primero desde la pantalla. Si en pantalla va no, es navegador.",
               f"envios.txt: in “{nombre}”, check what stopped it first from the screen. If screen is no, it's browser.")
    nombres = {"sin": ("sin reglas, programa", "without rules, program"), "con": ("con reglas, programa", "with rules, program"),
               "pantalla": ("con reglas, pantalla", "with rules, screen")}
    for clave, suma in visto["filas"].items():
        nombre = di(*nombres[clave])
        previstas, contadas = fila(clave, 2, nombre)
        exigir(previstas.isdecimal(), f"envios.txt: en «{nombre}», previstas es un número.",
               f"envios.txt: in “{nombre}”, expected is a number.")
        exigir(contadas == str(suma), f"envios.txt: en «{nombre}», esa no es la cuenta. ¿Mandaste alguno dos veces, o recortado?",
               f"envios.txt: in “{nombre}”, that isn't the count. Did you send one twice, or cut short?")


def revisar():
    if not (TRABAJO / "app.py").is_file() or not (TRABAJO / "envios.txt").is_file():
        raise Falla("Falta tu copia. Corré: python3 laboratorio.py preparar")
    global IDIOMA
    if "# idioma: en" in (TRABAJO / "envios.txt").read_text(encoding="utf-8-sig"):
        IDIOMA = "en"
    try:
        import flask  # noqa: F401
    except ImportError:
        raise Falla(di("Este Python no tiene Flask. Activá el entorno virtual y probá otra vez.",
                       "This Python doesn't have Flask. Activate the virtual environment and try again."))
    sys.dont_write_bytecode = True
    logging.disable(logging.CRITICAL)
    bien = True
    partes = [
        (di("arranque", "start-up"), revisar_fuente),
        (di("tus diez envíos", "your ten submissions"), revisar_envios),
        (di("tu programa", "your program"), revisar_programa),
        (di("tus reglas", "your rules"), revisar_reglas),
        (di("la ruta y la página", "the route and the page"), revisar_ruta),
        (di("tu tabla", "your table"), revisar_tabla),
    ]
    for nombre, parte in partes:
        try:
            parte()
            print(di("bien", "ok") + f"   {nombre}")
        except SyntaxError as error:
            bien = False
            print(di("falta", "todo") + f"  {nombre}: {Path(error.filename or '').name}:{error.lineno}: {error.msg}")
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
