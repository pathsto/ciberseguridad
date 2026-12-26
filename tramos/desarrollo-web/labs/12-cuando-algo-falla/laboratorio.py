"""Arma tu copia y revisa el aviso, el registro, el reintento, tus pruebas y el agente.

    python3 laboratorio.py preparar [es|en]
    python ../laboratorio.py revisar      (desde trabajo/, con el entorno activado)

El revisor le hace pedidos a tu aplicación con otra base y otro registro, en una carpeta
temporal: no toca tu arreglos.db. De tu carpeta lee casos.txt y registro.jsonl.
"""
import io
import json
import logging
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
import traceback
from contextlib import closing
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
IDIOMA = "es"

# Datos de la revisión: otras personas y otros secretos.
PERSONAS = [(11, "ines", "Inés Prueba", "ines-privado@example.org", "vive"),
            (14, "bot", "Bot Prueba", "bot-privado@example.org", "agente")]
COOKIE_INES, TOKEN_BOT = "galleta-secreta-11", "token-secreto-14"
CLAVE_ESCRITA, EN_LA_CONSULTA = "clave-secreta-escrita", "consulta-secreta"
INTERNO = "detalle-interno-7731"
NUEVO = {"titulo": "Vidrio rajado", "detalle": "El de arriba", "sector": "Patio"}
RUTA = "/api/arreglos"


def di(es, en):
    return en if IDIOMA == "en" else es


class Falla(Exception):
    """Algo que hay que corregir, dicho para quien estudia."""


def exigir(condicion, es, en):
    if not condicion:
        raise Falla(di(es, en))


def preparar(idioma):
    if idioma not in ("es", "en"):
        raise Falla("Uso: python3 laboratorio.py preparar [es|en]")
    if TRABAJO.exists():
        raise Falla(di(f"Ya hay una carpeta {TRABAJO.name}. Cambiale el nombre y probá otra vez.",
                       f"There's already a folder called {TRABAJO.name}. Rename it and try again."))
    inicial = AQUI / "inicial"
    shutil.copytree(inicial, TRABAJO, ignore=shutil.ignore_patterns("casos*.txt", "__pycache__"))
    shutil.copy(inicial / ("casos.en.txt" if idioma == "en" else "casos.txt"), TRABAJO / "casos.txt")
    print(di("Listo: tu copia está en la carpeta trabajo.", "Done: your copy is in the trabajo folder."))


def explicar(error):
    donde = ""
    for paso in traceback.extract_tb(error.__traceback__):
        if Path(paso.filename).resolve().parent == TRABAJO:
            donde = f" ({Path(paso.filename).name}:{paso.lineno})"
    return f"{type(error).__name__}: {error}{donde}"


# --- tu aplicación, con otra base

class Banco:
    def __init__(self, carpeta):
        import app
        import base
        import cuentas
        from flask import got_request_exception
        self.ruta, self.registro = Path(carpeta) / "revision.db", Path(carpeta) / "revision.jsonl"
        self.cookie = cuentas.COOKIE
        base.crear_tablas(self.ruta)
        with closing(sqlite3.connect(self.ruta)) as c:
            c.executemany("INSERT INTO personas (id, usuario, nombre, contacto, rol) VALUES (?, ?, ?, ?, ?)", PERSONAS)
            c.execute("INSERT INTO sesiones VALUES (?, 11, ?)", (cuentas.huella(COOKIE_INES), int(time.time()) + 900))
            c.execute("INSERT INTO tokens VALUES (?, 14)", (cuentas.huella(TOKEN_BOT),))
            c.executemany("INSERT INTO arreglos (id, titulo, detalle, sector, creado_por, creado_en) VALUES (?, ?, ?, ?, ?, ?)",
                          [(21, "Timbre sin sonido", "Se oye apenas", "Escalera", 11, "2026-10-01 08:00:00"),
                           (22, "Soga cortada", "", "Terraza", 11, "2026-10-02 09:30")])
            c.commit()
        self.app = app.create_app({"BASE": self.ruta, "REGISTRO": self.registro})
        exigir(hasattr(self.app, "test_client"), "create_app tiene que terminar con «return app».",
               "create_app has to end with “return app”.")
        exigir(not self.app.debug, "La aplicación queda en modo debug. Sacalo.",
               "The application is left in debug mode. Remove it.")
        self.app.logger.disabled = True  # el de Flask, que va a la terminal
        self.ultima = None
        self.escucha = lambda _, exception, **resto: setattr(self, "ultima", exception)
        got_request_exception.connect(self.escucha, self.app)

    def filas(self):
        with closing(sqlite3.connect(self.ruta)) as c:
            return c.execute("SELECT id, titulo, detalle, sector, estado, creado_por FROM arreglos ORDER BY id").fetchall()

    def sucesos(self):
        if not self.registro.exists():
            return []
        hallados = []
        for renglon in self.registro.read_text(encoding="utf-8").split("\n"):
            if renglon:
                try:
                    hallados.append(json.loads(renglon))
                except ValueError:
                    raise Falla(di("El registro ya no tiene un suceso en JSON por renglón.",
                                   "The log no longer has one JSON event per line.")) from None
        return hallados

    def pedir(self, quien, metodo, ruta, datos=None, clave=None, formulario=None):
        cliente = self.app.test_client()
        cabeceras = {}
        if quien == "ines":
            cliente.set_cookie(self.cookie, COOKIE_INES)
        elif quien == "bot":
            cabeceras["Authorization"] = "Bearer " + TOKEN_BOT
        if clave is not None:
            cabeceras["Idempotency-Key"] = clave
        self.ultima = None
        try:
            respuesta = cliente.open(ruta, method=metodo, headers=cabeceras, json=datos, data=formulario)
            respuesta.get_data()
        except Exception as error:
            raise Falla(di(f"{metodo} {ruta}: tu código se frenó con ", f"{metodo} {ruta}: your code stopped with ")
                        + explicar(error)) from error
        return respuesta

    def motivo(self):
        return " " + explicar(self.ultima) if self.ultima else ""

    def cargar(self, datos=NUEVO, clave=None, quien="bot", *, que):
        """Un POST que tiene que salir bien. Devuelve el número del arreglo."""
        respuesta = self.pedir(quien, "POST", RUTA, datos, clave)
        arreglo = respuesta.get_json(silent=True)
        exigir(respuesta.status_code in (200, 201) and isinstance(arreglo, dict) and "id" in arreglo,
               f"POST {RUTA}, {que[0]}: se esperaba el arreglo y llegó {respuesta.status_code}.{self.motivo()}",
               f"POST {RUTA}, {que[1]}: the repair was expected and {respuesta.status_code} arrived.{self.motivo()}")
        return arreglo


def banco(funcion):
    """Corre una parte de la revisión con una base nueva."""
    def correr():
        with tempfile.TemporaryDirectory() as carpeta:
            funcion(Banco(carpeta))
    return correr


# --- el aviso y el registro

def frenar(*_, **__):
    raise RuntimeError(INTERNO)


def visible(html):
    html = re.sub(r"<!--.*?-->|<(head|script|style)\b.*?</\1>", " ", html, flags=re.S | re.I)
    return " ".join(re.sub(r"<[^>]+>", " ", html).split())


def provocar(b, quien, metodo, ruta, cuenta, **opciones):
    """Hace un pedido que se frena y comprueba lo que ve la persona y lo que queda anotado."""
    antes = len(b.sucesos())
    respuesta = b.pedir(quien, metodo, ruta, **opciones)
    texto = respuesta.get_data(as_text=True)
    solo = ruta.partition("?")[0]
    donde = f"{metodo} {solo}"
    exigir(respuesta.status_code == 500, f"{donde}: el programa se frenó y contestó {respuesta.status_code}, no 500.",
           f"{donde}: the program stopped and it answered {respuesta.status_code}, not 500.")
    for adentro in (INTERNO, "RuntimeError", "OperationalError", "no such table", "Traceback", str(TRABAJO)):
        exigir(adentro not in texto, f"{donde}: la respuesta muestra un detalle interno: {adentro}",
               f"{donde}: the response shows an internal detail: {adentro}")
    nuevos = [s for s in b.sucesos()[antes:] if s.get("error")]
    exigir(len(nuevos) == 1, f"{donde}: se frenó y quedaron {len(nuevos)} sucesos con error en el registro, no uno.",
           f"{donde}: it stopped and {len(nuevos)} events with an error were logged, not one.")
    suceso = nuevos[0]
    caso = str(suceso.get("caso") or "")
    exigir(len(caso) >= 4, f"{donde}: el suceso no tiene un «caso» de al menos cuatro caracteres.",
           f"{donde}: the event has no “caso” of at least four characters.")
    exigir("Traceback" in suceso["error"], f"{donde}: en el registro falta el error completo.",
           f"{donde}: the full error is missing from the log.")
    exigir(suceso["nivel"] == "ERROR", f"{donde}: el nivel de una falla es ERROR.", f"{donde}: a failure's level is ERROR.")
    if b.ultima is not None:
        exigir(type(b.ultima).__name__ + ":" in suceso["error"], f"{donde}: el registro guardó otro error, no el original.",
               f"{donde}: the log stored another error, not the original one.")
    valores = [v for campo, v in suceso.items() if campo != "error"]
    exigir(metodo in valores and solo in valores, f"{donde}: al suceso le falta el método o la ruta, sin lo que sigue al «?».",
           f"{donde}: the event lacks the method or the path, without what follows the “?”.")
    exigir(cuenta is None or cuenta in valores, f"{donde}: al suceso le falta la cuenta.",
           f"{donde}: the event lacks the account.")
    if solo.startswith("/api/"):
        datos = respuesta.get_json(silent=True)
        exigir(isinstance(datos, dict) and datos.get("error") and str(datos.get("caso")) == caso,
               f"{donde}: la API tiene que contestar en JSON, con «error» y el «caso» del registro.",
               f"{donde}: the API has to answer in JSON, with “error” and the log's “caso”.")
    else:
        exigir("html" in respuesta.content_type and caso in visible(texto), f"{donde}: la página no muestra el caso del registro.",
               f"{donde}: the page doesn't show the case that is in the log.")
        exigir(len(visible(texto)) - len(caso) > 35, "falla.html: falta el mensaje para la persona.",
               "falla.html: the message for the person is missing.")
    return caso


@banco
def revisar_aviso(b):
    for funcion in ("ver_lista", "entrar", "api_listar"):
        b.app.view_functions[funcion] = frenar
    casos = [provocar(b, "ines", "GET", "/arreglos?ver=" + EN_LA_CONSULTA, "ines"),
             provocar(b, "bot", "GET", RUTA, "bot"),
             provocar(b, None, "POST", "/entrar", None, formulario={"usuario": "ines", "clave": CLAVE_ESCRITA})]
    exigir(len(set(casos)) == len(casos), "Dos fallas distintas llevan el mismo número de caso.",
           "Two different failures carry the same case number.")
    antes = len(b.sucesos())
    for quien, metodo, ruta, codigo, opciones in (
            ("ines", "GET", "/arreglos/999", 404, {}), ("ines", "GET", "/nada", 404, {}), (None, "GET", RUTA, 401, {}),
            ("bot", "POST", RUTA, 422, {"datos": {"titulo": ""}})):
        llego = b.pedir(quien, metodo, ruta, **opciones).status_code
        exigir(llego == codigo, f"{metodo} {ruta} contestaba {codigo} y ahora contesta {llego}: eso no es una falla del programa.",
               f"{metodo} {ruta} used to answer {codigo} and now answers {llego}: that isn't a failure of the program.")
    exigir(not [s for s in b.sucesos()[antes:] if s["nivel"] == "ERROR"], "Un 404, un 401 o un 422 quedó anotado como falla.",
           "A 404, a 401 or a 422 was logged as a failure.")
    # Se frena antes de saber quién pide: la base no tiene tablas.
    b.app.config["BASE"] = Path(b.ruta).with_name("vacia.db")
    provocar(b, "ines", "GET", "/arreglos", None)


@banco
def revisar_secretos(b):
    b.cargar(que=("datos correctos", "correct data"), quien="bot")
    b.cargar(que=("datos correctos", "correct data"), quien="ines")
    b.pedir(None, "POST", "/entrar", formulario={"usuario": "ines", "clave": CLAVE_ESCRITA})
    for funcion in ("ver_lista", "entrar", "api_listar"):
        b.app.view_functions[funcion] = frenar
    b.pedir("ines", "GET", "/arreglos?ver=" + EN_LA_CONSULTA)
    b.pedir("bot", "GET", RUTA)
    b.pedir(None, "POST", "/entrar", formulario={"usuario": "ines", "clave": CLAVE_ESCRITA})
    exigir(b.sucesos(), "El registro quedó vacío.", "The log is empty.")
    todo = b.registro.read_text(encoding="utf-8")
    for secreto, es, en in ((CLAVE_ESCRITA, "la contraseña del formulario", "the form's password"),
                            (COOKIE_INES, "la cookie de la sesión", "the session cookie"),
                            (TOKEN_BOT, "el token del agente", "the agent's token"),
                            (EN_LA_CONSULTA, "lo que venía después del «?»", "what came after the “?”")):
        exigir(secreto not in todo, f"En el registro quedó {es}.", f"The log holds {en}.")
    for cuenta in ("bot", "ines"):
        numero = [f[0] for f in b.filas() if f[5] == (14 if cuenta == "bot" else 11)][-1]
        exigir([s for s in b.sucesos() if cuenta in s.values() and numero in s.values() and RUTA in s.values()],
               "Al guardar un arreglo, el registro no dice su número, la ruta y la cuenta.",
               "When a repair is stored, the log doesn't give its number, the path and the account.")


def revisar_registro_propio():
    archivo = TRABAJO / "registro.jsonl"
    if not archivo.is_file():
        return
    todo = archivo.read_text(encoding="utf-8", errors="replace")
    token = TRABAJO / "token-agente.txt"
    token = token.read_text(encoding="utf-8").strip() if token.is_file() else None
    exigir(not (token and token in todo) and '"cabeceras"' not in todo and '"formulario"' not in todo,
           "Tu registro.jsonl todavía tiene renglones de antes del arreglo, con secretos. Borrá el archivo.",
           "Your registro.jsonl still has lines from before the fix, with secrets. Delete the file.")


@banco
def revisar_fecha(b):
    for numero in (21, 22):
        codigo = b.pedir("ines", "GET", f"/arreglos/{numero}").status_code
        exigir(codigo == 200, f"/arreglos/{numero} contesta {codigo}.{b.motivo()}", f"/arreglos/{numero} answers {codigo}.{b.motivo()}")


# --- el reintento

@banco
def revisar_restriccion(b):
    def meter(persona, clave):
        with closing(sqlite3.connect(b.ruta)) as c:
            try:
                c.execute("INSERT INTO arreglos (titulo, detalle, sector, creado_por, clave_operacion)"
                          " VALUES ('a', '', 'Patio', ?, ?)", (persona, clave))
                c.commit()
                return True
            except sqlite3.IntegrityError:
                return False
            except sqlite3.OperationalError as error:
                raise Falla(di(f"esquema.sql: {error}", f"esquema.sql: {error}")) from None
    exigir(meter(11, "k") and not meter(11, "k"), "La base deja entrar dos veces la misma clave de la misma cuenta.",
           "The database lets the same key in twice for the same account.")
    exigir(meter(14, "k"), "La base no deja que dos cuentas usen la misma clave.",
           "The database doesn't let two accounts use the same key.")
    exigir(meter(11, None) and meter(11, None), "La base no deja entrar dos arreglos sin clave.",
           "The database doesn't let two repairs without a key in.")


@banco
def revisar_reintento(b):
    desde = len(b.filas())

    def hay(cuantos, es, en):
        llego = len(b.filas()) - desde
        exigir(llego == cuantos, f"{es}: tenía que haber {cuantos} y hay {llego}.", f"{en}: there should be {cuantos} and there are {llego}.")

    uno = b.cargar(clave="op-1", que=("con una clave nueva", "with a new key"))
    dos = b.cargar(clave="op-1", que=("el mismo pedido otra vez", "the same request again"))
    hay(1, "Arreglos después del reintento", "Repairs after the retry")
    exigir(uno["id"] == dos["id"], "El reintento no devuelve el mismo arreglo.", "The retry doesn't return the same repair.")
    with closing(sqlite3.connect(b.ruta)) as c:
        c.execute("UPDATE arreglos SET estado = 'en_curso' WHERE id = ?", (uno["id"],))
        c.commit()
    tres = b.cargar(clave="op-1", que=("el reintento, cuando el arreglo ya está en curso", "the retry, once the repair is under way"))
    exigir(tres["id"] == uno["id"], "El reintento no devuelve el mismo arreglo.", "The retry doesn't return the same repair.")
    for campo, valor in (("titulo", "Otro título"), ("detalle", "Otro detalle"), ("sector", "Garaje")):
        antes = b.filas()
        codigo = b.pedir("bot", "POST", RUTA, {**NUEVO, campo: valor}, "op-1").status_code
        exigir(codigo == 422, f"La misma clave con otro «{campo}» tiene que dar 422 y dio {codigo}.{b.motivo()}",
               f"The same key with another “{campo}” has to give 422 and gave {codigo}.{b.motivo()}")
        exigir(b.filas() == antes, "Un 422 cambió la base.", "A 422 changed the database.")
    otra = b.cargar(clave="op-1", quien="ines", que=("la misma clave desde otra cuenta", "the same key from another account"))
    exigir(otra["id"] != uno["id"], "Una cuenta recibió el arreglo de otra, porque usó la misma clave.",
           "One account got another one's repair, because it used the same key.")
    hay(2, "Arreglos con la misma clave desde dos cuentas", "Repairs with the same key from two accounts")
    b.cargar(que=("sin clave", "with no key"))
    b.cargar(que=("sin clave, otra vez", "with no key, again"))
    hay(4, "Arreglos después de dos pedidos sin clave", "Repairs after two requests with no key")


@banco
def revisar_a_la_vez(b):
    """Otro pedido con la misma clave se guarda justo antes que el tuyo."""
    original = sqlite3.connect
    ganados = []

    def adelantarse(sql):
        if ganados or not re.search(r"\binto\s+arreglos\b", sql, re.I):
            return
        with closing(original(b.ruta, timeout=0)) as c:
            try:
                ganados.append(c.execute(
                    "INSERT INTO arreglos (titulo, detalle, sector, creado_por, clave_operacion) VALUES (?, ?, ?, 14, 'op-9')",
                    (NUEVO["titulo"], NUEVO["detalle"], NUEVO["sector"])).lastrowid)
                c.commit()
            except sqlite3.OperationalError as error:
                if "locked" not in str(error):
                    raise
                ganados[:] = [None]  # tu código tomó antes el turno de escribir: también vale

    class Cursor(sqlite3.Cursor):
        def execute(self, sql, *resto):
            adelantarse(sql)
            return super().execute(sql, *resto)

    class Conexion(sqlite3.Connection):
        def cursor(self, factory=Cursor):
            return super().cursor(factory)

        def execute(self, sql, *resto):
            return self.cursor().execute(sql, *resto)

    sqlite3.connect = lambda *a, **k: original(*a, **{"factory": Conexion, **k})
    try:
        arreglo = b.cargar(clave="op-9", que=("cuando otro igual se guarda justo antes", "when an identical one is stored just before"))
    finally:
        sqlite3.connect = original
    exigir(ganados and (ganados[0] is None or arreglo["id"] == ganados[0]),
           "Dos pedidos iguales a la vez no devuelven el mismo arreglo.", "Two identical requests at once don't return the same repair.")
    exigir(len([f for f in b.filas() if f[5] == 14]) == 1, "Dos pedidos iguales a la vez dejaron más de un arreglo.",
           "Two identical requests at once left more than one repair.")


# --- tus pruebas

ROTAS = {
    "repite": ("el mismo pedido, otra vez, guarda otro arreglo", "the same request, again, stores another repair"),
    "contenido": ("la misma clave con otro contenido no se rechaza", "the same key with different content isn't rejected"),
    "cuenta": ("una cuenta recibe el arreglo de otra que usó la misma clave", "an account gets the repair of another that used the same key"),
    "guarda": ("contesta 422 y guarda el arreglo igual", "it answers 422 and stores the repair anyway"),
}


class Rota:
    """Una versión equivocada de tu servidor, para ver si tus pruebas avisan."""

    def __init__(self, app, como):
        self.app, self.wsgi, self.como, self.vistas = app, app.wsgi_app, como, {}

    def __call__(self, entorno, empezar):
        clave = entorno.get("HTTP_IDEMPOTENCY_KEY")
        if entorno["REQUEST_METHOD"] != "POST" or entorno["PATH_INFO"] != RUTA or not clave:
            return self.wsgi(entorno, empezar)
        quien = {c: entorno[c] for c in ("HTTP_AUTHORIZATION", "HTTP_COOKIE") if c in entorno}
        if self.como in ("repite", "contenido"):
            cuerpo = entorno["wsgi.input"].read(int(entorno.get("CONTENT_LENGTH") or 0))
            ya_vino = (clave, *quien.values()) in self.vistas
            primero = self.vistas.setdefault((clave, *quien.values()), cuerpo)
            if self.como == "contenido":
                cuerpo = primero
            elif ya_vino and cuerpo == primero:
                del entorno["HTTP_IDEMPOTENCY_KEY"]
            entorno.update({"wsgi.input": io.BytesIO(cuerpo), "CONTENT_LENGTH": str(len(cuerpo))})
        elif self.como == "cuenta":
            for cabecera in quien:
                del entorno[cabecera]
            entorno.update(self.vistas.setdefault(clave, quien))
        codigos = []

        def anotar(estado, *resto):
            codigos.append(estado[:3])
            return empezar(estado, *resto)

        cuerpo = list(self.wsgi(entorno, anotar))
        if self.como == "guarda" and codigos[-1:] == ["422"]:
            with closing(sqlite3.connect(self.app.config["BASE"])) as c:
                c.execute("INSERT INTO arreglos (titulo, detalle, sector, creado_por) SELECT 'x', '', 'Patio', min(id) FROM personas")
                c.commit()
        return cuerpo


def correr_pruebas(como):
    """En otro proceso: corre tus pruebas contra tu servidor, entero o roto."""
    import unittest
    import app
    original = app.create_app
    if como != "entera":
        def crear(config=None):
            tuya = original(config)
            tuya.wsgi_app = Rota(tuya, como)
            return tuya
        app.create_app = crear
    suite = unittest.defaultTestLoader.loadTestsFromName("test_reintento")
    resultado = unittest.TextTestRunner(stream=sys.stdout, verbosity=0).run(suite)
    print(f"RESULTADO {resultado.testsRun} {len(resultado.failures) + len(resultado.errors)}")
    return 0


def lanzar(como):
    salida = subprocess.run([sys.executable, "-B", str(AQUI / "laboratorio.py"), "_correr", como], cwd=TRABAJO,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace",
                            env={**os.environ, "TRABAJO": str(TRABAJO), "PYTHONIOENCODING": "utf-8"}).stdout
    hallado = re.search(r"^RESULTADO (\d+) (\d+)$", salida, re.M)
    exigir(hallado, "test_reintento.py no corre. Probalo con: python -m unittest test_reintento",
           "test_reintento.py doesn't run. Try it with: python -m unittest test_reintento")
    return int(hallado[1]), int(hallado[2])


def revisar_pruebas():
    corridas, fallas = lanzar("entera")
    exigir(corridas and not fallas, f"{fallas} de {corridas} pruebas no pasan. Miralas con: python -m unittest test_reintento",
           f"{fallas} of {corridas} tests don't pass. Look at them with: python -m unittest test_reintento")
    for como, (es, en) in ROTAS.items():
        exigir(lanzar(como)[1], f"Ninguna de tus pruebas avisa si {es}.", f"None of your tests notices when {en}.")


# --- el agente

@banco
def revisar_agente(b):
    from werkzeug.serving import WSGIRequestHandler, make_server

    class Callado(WSGIRequestHandler):
        def log(self, *_):
            pass

    claves, demora = [], [3]
    tuya = b.app.wsgi_app

    def tarde(entorno, empezar):
        """Hace lo pedido y recién después espera: la respuesta llega tarde."""
        claves.append(entorno.get("HTTP_IDEMPOTENCY_KEY"))
        cuerpo = tuya(entorno, empezar)
        time.sleep(demora[0])
        return cuerpo

    b.app.wsgi_app = tarde
    servidor = make_server("127.0.0.1", 0, b.app, threaded=True, request_handler=Callado)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    desde = len(b.filas())
    entorno = {**os.environ, "ARREGLOS_SERVIDOR": f"http://127.0.0.1:{servidor.server_port}", "ARREGLOS_TOKEN": TOKEN_BOT,
               "PYTHONIOENCODING": "utf-8", "no_proxy": "127.0.0.1"}
    with tempfile.TemporaryDirectory() as carpeta:  # así no toca tu operación pendiente
        for archivo in TRABAJO.glob("*.py"):
            shutil.copy(archivo, carpeta)

        def correr():
            salida = subprocess.run([sys.executable, "-B", "agente.py"], cwd=carpeta, env=entorno, text=True, encoding="utf-8",
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=90)
            exigir("Traceback" not in salida.stdout, "agente.py se cortó: " + (salida.stdout.strip().splitlines() or ["-"])[-1],
                   "agente.py stopped: " + (salida.stdout.strip().splitlines() or ["-"])[-1])
            return salida.returncode, len(b.filas()) - desde
        try:
            codigo, _ = correr()
            exigir(codigo != 0, "agente.py no corta a los 2 segundos, o dice que salió bien sin tener respuesta.",
                   "agente.py doesn't give up after 2 seconds, or says it went well with no answer.")
            demora[0] = 0
            codigo, filas = correr()
            exigir(codigo == 0 and filas == 1 and claves[0],
                   f"agente.py cortó por timeout y volvió a correr: tenía que quedar un solo arreglo y hay {filas}.",
                   f"agente.py gave up on a timeout and ran again: there should be only one repair and there are {filas}.")
            exigir(len(set(claves)) == 1, "agente.py repitió la operación con otra clave.",
                   "agente.py repeated the operation with another key.")
            codigo, filas = correr()
            exigir(codigo == 0 and filas == 2, "Con la respuesta en la mano, la corrida siguiente es otra operación y necesita otra clave.",
                   "Once the answer has arrived, the next run is another operation and needs another key.")
        finally:
            servidor.shutdown()
            servidor.server_close()


def revisar_casos():
    esperado = {"1": "1", "2": "2", "3": "1", "4": "1"}
    vistos = {}
    for renglon in (TRABAJO / "casos.txt").read_text(encoding="utf-8-sig").splitlines():
        if renglon.strip() and not renglon.lstrip().startswith("#"):
            partes = [parte.strip() for parte in renglon.split("|")]
            vistos[partes[0]] = partes[2:]
    for numero, cuantos in esperado.items():
        partes = vistos.get(numero, [])
        exigir(len(partes) >= 2 and partes[0].isdecimal() and partes[1].isdecimal(), f"casos.txt: al caso {numero} le falta un número.",
               f"casos.txt: case {numero} is missing a number.")
        exigir(partes[1] == cuantos, f"casos.txt: en el caso {numero}, lo observado no es lo que deja esta práctica. Repetilo con una base nueva.",
               f"casos.txt: in case {numero}, what you observed isn't what this practice leaves. Repeat it with a new database.")


def revisar():
    global IDIOMA
    if not (TRABAJO / "casos.txt").is_file() or not (TRABAJO / "app.py").is_file():
        raise Falla("Falta tu copia. Corré: python3 laboratorio.py preparar")
    if "# idioma: en" in (TRABAJO / "casos.txt").read_text(encoding="utf-8-sig"):
        IDIOMA = "en"
    try:
        import flask  # noqa: F401
    except ImportError:
        raise Falla(di("Este Python no tiene Flask. Activá el entorno virtual y probá otra vez.",
                       "This Python doesn't have Flask. Activate the virtual environment and try again."))
    logging.raiseExceptions = False
    bien = True
    for nombre, parte in (
            (di("el aviso y su caso", "the message and its case"), revisar_aviso),
            (di("qué guarda el registro", "what the log stores"), revisar_secretos),
            (di("tu registro.jsonl", "your registro.jsonl"), revisar_registro_propio),
            (di("la página que se frenaba", "the page that stopped"), revisar_fecha),
            (di("la restricción", "the constraint"), revisar_restriccion),
            (di("el reintento", "the retry"), revisar_reintento),
            (di("dos a la vez", "two at once"), revisar_a_la_vez),
            (di("tus pruebas", "your tests"), revisar_pruebas),
            (di("el agente", "the agent"), revisar_agente),
            (di("tus casos", "your cases"), revisar_casos)):
        try:
            parte()
            print(di("bien", "ok") + f"   {nombre}", flush=True)
        except Falla as error:
            bien = False
            print(di("falta", "todo") + f"  {nombre}: {error}", flush=True)
        except Exception as error:
            bien = False
            print(di("falta", "todo") + f"  {nombre}: {explicar(error)}", flush=True)
    print(di("Todo coincide.", "Everything matches.") if bien else di("Todavía no.", "Not yet."))
    return 0 if bien else 1


def main(argumentos):
    global IDIOMA
    if argumentos[:1] == ["preparar"] and len(argumentos) <= 2:
        IDIOMA = (argumentos[1:] or ["es"])[0]
        preparar(IDIOMA)
        return 0
    if argumentos == ["revisar"] or argumentos[:1] == ["_correr"]:
        sys.dont_write_bytecode = True
        sys.path.insert(0, str(TRABAJO))
        return revisar() if argumentos == ["revisar"] else correr_pruebas(argumentos[1])
    print(__doc__)
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Falla as falla:
        print(falla)
        sys.exit(1)
