"""Arma tu copia y revisa el contrato, la API, tus pruebas y los dos clientes.

    python3 laboratorio.py preparar [es|en]
    python ../laboratorio.py revisar      (desde trabajo/, con el entorno activado)

El revisor le hace pedidos a tu aplicación con otra base, en una carpeta temporal:
no toca tu arreglos.db. El botón no lo prueba: eso se mira en el navegador.
"""
import json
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
CAMPOS = {"id", "titulo", "detalle", "sector", "estado", "creado_en"}
DADOS = 16  # los casos que trae contrato.txt
IDIOMA = "es"

# Datos de la revisión: otras personas y otros arreglos.
PERSONAS = [(11, "ines", "Inés Prueba", "ines-privado@example.org", "vive"),
            (12, "raul", "Raúl Prueba", "raul-privado@example.org", "vive"),
            (13, "obra", "Obra Prueba", "obra-privado@example.org", "mantenimiento"),
            (14, "bot", "Bot Prueba", "bot-privado@example.org", "agente")]
ARREGLOS = [(21, "Timbre sin sonido", "Se oye apenas", "Escalera", "nuevo", 11),
            (22, "Portón trabado", "", "Garaje", "en_curso", 12),
            (23, "Soga cortada", "La segunda", "Terraza", "cerrado", 12)]
NUEVO = {"titulo": "Vidrio rajado", "detalle": "El de arriba", "sector": "Patio"}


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
    shutil.copytree(inicial, TRABAJO, ignore=shutil.ignore_patterns("contrato*.txt", "__pycache__"))
    shutil.copy(inicial / ("contrato.en.txt" if idioma == "en" else "contrato.txt"), TRABAJO / "contrato.txt")
    print(di("Listo: tu copia está en la carpeta trabajo.", "Done: your copy is in the trabajo folder."))


# --- el contrato

def leer_contrato():
    operaciones, casos = {}, {}
    for linea in (TRABAJO / "contrato.txt").read_text(encoding="utf-8-sig").splitlines():
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        partes = [parte.strip() for parte in linea.split("|")]
        if partes[0].isdecimal():
            exigir(len(partes) >= 6 and not any(partes[6:]), f"contrato.txt: a esta línea le faltan o le sobran columnas: {linea}",
                   f"contrato.txt: this line has too few or too many columns: {linea}")
            exigir(partes[0] not in casos, f"contrato.txt: el caso {partes[0]} está dos veces.",
                   f"contrato.txt: case {partes[0]} is there twice.")
            casos[partes[0]] = partes[1:6]
        else:
            operaciones[partes[0]] = partes[1:]
    return operaciones, casos


def revisar_contrato():
    operaciones, casos = leer_contrato()
    exigir(len(operaciones) >= 4, "contrato.txt: tienen que estar las cuatro operaciones.",
           "contrato.txt: all four operations have to be there.")
    for operacion, columnas in operaciones.items():
        exigir(len([c for c in columnas if c]) >= 3, f"contrato.txt: falta completar {operacion}.",
               f"contrato.txt: {operacion} isn't complete.")
    for numero in range(1, DADOS + 1):
        exigir(str(numero) in casos, f"contrato.txt: falta el caso {numero}.", f"contrato.txt: case {numero} is missing.")
    for numero, caso in casos.items():
        exigir(re.fullmatch(r"[1-5][0-9][0-9]", caso[4]), f"contrato.txt: el caso {numero} no tiene un código de tres cifras.",
               f"contrato.txt: case {numero} doesn't have a three-digit code.")
    exigir(len(casos) >= DADOS + 2, "contrato.txt: faltan tus dos casos.", "contrato.txt: your two cases are missing.")
    pedidos = [tuple(caso[:4]) for caso in casos.values()]
    exigir(len(set(pedidos)) == len(pedidos), "contrato.txt: hay dos casos con el mismo pedido.",
           "contrato.txt: two cases make the same request.")


# --- la API

class Banco:
    """Tu aplicación, con una base de la revisión. / Your application, with the checker's database."""

    def __init__(self, carpeta):
        import app
        import base
        import cuentas
        self.ruta = Path(carpeta) / "revision.db"
        self.cookie = cuentas.COOKIE
        base.crear_tablas(self.ruta)
        with closing(sqlite3.connect(self.ruta)) as c:
            c.executemany("INSERT INTO personas (id, usuario, nombre, contacto, rol) VALUES (?, ?, ?, ?, ?)", PERSONAS)
            c.executemany("INSERT INTO arreglos (id, titulo, detalle, sector, estado, creado_por)"
                          " VALUES (?, ?, ?, ?, ?, ?)", ARREGLOS)
            ahora = int(time.time())
            c.executemany("INSERT INTO sesiones VALUES (?, ?, ?)",
                          [(cuentas.huella("s11"), 11, ahora + 900), (cuentas.huella("s13"), 13, ahora + 900),
                           (cuentas.huella("vencida"), 13, ahora - 5)])
            c.execute("INSERT INTO tokens VALUES (?, 14)", (cuentas.huella("t14"),))
            c.commit()
        self.app = app.create_app({"DATABASE": self.ruta})
        exigir(hasattr(self.app, "test_client"), "create_app tiene que terminar con «return app».",
               "create_app has to end with “return app”.")
        exigir(not self.app.debug, "La aplicación queda en modo debug. Sacalo.",
               "The application is left in debug mode. Remove it.")
        self.app.add_url_rule("/api/revision", "ruta_de_la_revision", lambda: {})
        self.app.testing = True  # así un error de tu código llega hasta acá, con su causa

    def filas(self):
        with closing(sqlite3.connect(self.ruta)) as c:
            return c.execute("SELECT id, titulo, detalle, sector, estado, creado_por FROM arreglos ORDER BY id").fetchall()

    def pedir(self, quien, metodo, ruta, datos=None, crudo=None, tipo="application/json", formulario=None):
        cliente = self.app.test_client()
        cabeceras = {}
        if quien in ("s11", "s13", "vencida"):
            cliente.set_cookie(self.cookie, quien)
        elif quien:
            cabeceras["Authorization"] = quien
        opciones = {}
        if formulario is not None:
            opciones["data"] = formulario
        elif datos is not None or crudo is not None:
            opciones = {"data": crudo if crudo is not None else json.dumps(datos), "content_type": tipo}
        try:
            respuesta = cliente.open(ruta, method=metodo, headers=cabeceras, **opciones)
            respuesta.get_data()
        except Exception as error:
            raise Falla(di(f"{metodo} {ruta}: tu código se frenó con ", f"{metodo} {ruta}: your code stopped with ")
                        + explicar(error)) from error
        return respuesta

    def espera(self, codigo, quien, metodo, ruta, *, que, **opciones):
        """Hace el pedido, exige el código y, en la API, que llegue JSON sin datos de contacto."""
        respuesta = self.pedir(quien, metodo, ruta, **opciones)
        exigir(respuesta.status_code == codigo,
               f"{metodo} {ruta}, {que[0]}: el contrato pide {codigo} y llegó {respuesta.status_code}.",
               f"{metodo} {ruta}, {que[1]}: the contract asks for {codigo} and {respuesta.status_code} arrived.")
        if not ruta.startswith("/api/"):
            return respuesta
        datos = respuesta.get_json(silent=True)
        exigir(respuesta.is_json and isinstance(datos, dict),
               f"{metodo} {ruta}, {que[0]}: con {codigo} no llegó un objeto en JSON.",
               f"{metodo} {ruta}, {que[1]}: with {codigo}, no JSON object arrived.")
        texto = json.dumps(datos, ensure_ascii=False)
        exigir("privado" not in texto and "Prueba" not in texto,
               f"{metodo} {ruta}, {que[0]}: la respuesta trae el nombre o el contacto de una persona.",
               f"{metodo} {ruta}, {que[1]}: the response carries a person's name or contact details.")
        if codigo >= 400:
            exigir(datos.get("error"), f"{metodo} {ruta}, {que[0]}: falta «error» en la respuesta.",
                   f"{metodo} {ruta}, {que[1]}: “error” is missing from the response.")
        return datos


AGENTE, VIVE, MANTIENE, NADIE = "Bearer t14", "s11", "s13", None


def explicar(error):
    donde = ""
    for paso in traceback.extract_tb(error.__traceback__):
        if Path(paso.filename).resolve().parent == TRABAJO:
            donde = f" ({Path(paso.filename).name}:{paso.lineno})"
    return f"{type(error).__name__}: {error}{donde}"


def banco(funcion):
    """Corre una parte de la revisión con una base nueva."""
    def correr():
        with tempfile.TemporaryDirectory() as carpeta:
            funcion(Banco(carpeta))
    return correr


def comparar(arreglo, fila):
    exigir(isinstance(arreglo, dict) and set(arreglo) == CAMPOS,
           "Un arreglo no sale con los seis campos del contrato, y ninguno más. Llegó: "
           + (", ".join(arreglo) if isinstance(arreglo, dict) else str(arreglo)),
           "A repair doesn't come out with the contract's six fields and no more. What arrived: "
           + (", ".join(arreglo) if isinstance(arreglo, dict) else str(arreglo)))
    exigir([arreglo[c] for c in ("id", "titulo", "detalle", "sector", "estado")] == list(fila[:5]),
           f"El arreglo {fila[0]} no sale como está en la base.", f"Repair {fila[0]} doesn't come out as the database has it.")


@banco
def revisar_quien(b):
    que = ("sin cookie ni token", "with neither cookie nor token")
    b.espera(401, NADIE, "GET", "/api/arreglos", que=que)
    for quien, que in ((NADIE, que), ("Bearer otro", ("con un token falso", "with a false token"))):
        cabecera = b.pedir(quien, "GET", "/api/arreglos").headers.get("WWW-Authenticate", "")
        exigir(re.match(r"Bearer\s+\S+=", cabecera, re.I),
               f"GET /api/arreglos, {que[0]}: el 401 tiene que traer WWW-Authenticate, con Bearer y un parámetro como realm.",
               f"GET /api/arreglos, {que[1]}: the 401 has to carry WWW-Authenticate, with Bearer and a parameter such as realm.")
    b.espera(401, "Bearer otro", "GET", "/api/arreglos", que=("con un token falso", "with a false token"))
    b.espera(401, "Basic dXN1YXJpbzpjbGF2ZQ==", "GET", "/api/arreglos",
             que=("con un Authorization que no es Bearer", "with an Authorization that isn't Bearer"))
    b.espera(401, "vencida", "GET", "/api/arreglos", que=("con una sesión vencida", "with an expired session"))
    b.espera(200, AGENTE, "GET", "/api/arreglos", que=("con el token del agente", "with the agent's token"))
    b.espera(200, MANTIENE, "GET", "/api/arreglos", que=("con la cookie de mantenimiento", "with maintenance's cookie"))
    b.espera(403, AGENTE, "GET", "/api/revision", que=("una ruta que no figura en RUTAS", "a route that isn't in RUTAS"))


@banco
def revisar_lectura(b):
    filas = {fila[0]: fila for fila in b.filas()}
    for quien, ven, que in ((AGENTE, {21, 22, 23}, ("agente", "agent")), (VIVE, {21}, ("quien vive", "resident")),
                            (MANTIENE, {21, 22, 23}, ("mantenimiento", "maintenance"))):
        lista = b.espera(200, quien, "GET", "/api/arreglos", que=que).get("arreglos")
        exigir(isinstance(lista, list), "La lista tiene que salir como {\"arreglos\": [...]}.",
               "The list has to come out as {\"arreglos\": [...]}.")
        for arreglo in lista:
            exigir(isinstance(arreglo, dict) and arreglo.get("id") in filas, "En la lista hay algo que no es un arreglo.",
                   "Something in the list isn't a repair.")
            comparar(arreglo, filas[arreglo["id"]])
        exigir({arreglo["id"] for arreglo in lista} == ven and len(lista) == len(ven),
               f"GET /api/arreglos, {que[0]}: no ve los arreglos que le tocan.",
               f"GET /api/arreglos, {que[1]}: doesn't see the repairs it should.")
    comparar(b.espera(200, AGENTE, "GET", "/api/arreglos/22", que=("agente", "agent")), filas[22])
    comparar(b.espera(200, VIVE, "GET", "/api/arreglos/21", que=("el propio", "their own")), filas[21])
    b.espera(404, VIVE, "GET", "/api/arreglos/22", que=("uno ajeno", "someone else's"))
    b.espera(404, AGENTE, "GET", "/api/arreglos/999", que=("uno que no está", "one that isn't there"))


@banco
def revisar_carga(b):
    antes = b.filas()
    ruta = "/api/arreglos"
    for codigo, que, opciones in (
            (400, ("JSON cortado", "cut-off JSON"), {"crudo": '{"titulo": "Vid'}),
            (415, ("no dice ser JSON", "doesn't say it's JSON"), {"datos": NUEVO, "tipo": "text/plain"}),
            (422, ("sin título", "no title"), {"datos": {"sector": "Patio"}}),
            (422, ("un número como título", "a number as title"), {"datos": {**NUEVO, "titulo": 5}}),
            (422, ("una lista como detalle", "a list as detalle"), {"datos": {**NUEVO, "detalle": ["a"]}}),
            (422, ("un número como sector", "a number as sector"), {"datos": {**NUEVO, "sector": 3}}),
            (422, ("un sector que no existe", "a sector that doesn't exist"), {"datos": {**NUEVO, "sector": "Luna"}}),
            (422, ("una lista en vez de un objeto", "a list instead of an object"), {"datos": []})):
        b.espera(codigo, AGENTE, "POST", ruta, que=que, **opciones)
    b.espera(403, MANTIENE, "POST", ruta, que=("mantenimiento", "maintenance"), datos=NUEVO)
    b.espera(401, NADIE, "POST", ruta, que=("sin cookie ni token", "with neither cookie nor token"), datos=NUEVO)
    exigir(b.filas() == antes, "Un pedido rechazado cambió la base.", "A rejected request changed the database.")
    cuantos = len(antes)
    for quien, persona, datos in ((AGENTE, 14, {**NUEVO, "estado": "cerrado", "creado_por": 11, "id": 900}),
                                  (VIVE, 11, {"titulo": "  Otro  ", "sector": "Patio"})):
        arreglo = b.espera(201, quien, "POST", ruta, que=("datos correctos", "correct data"), datos=datos)
        cuantos += 1
        filas = b.filas()
        exigir(len(filas) == cuantos, "Después del 201 tiene que haber un arreglo más, y uno solo.",
               "After the 201 there has to be one more repair, and only one.")
        nueva = [f for f in filas if f[0] not in {f[0] for f in antes}][-1]
        comparar(arreglo, nueva)
        exigir(nueva[4] == "nuevo" and nueva[5] == persona and nueva[0] != 900,
               "El pedido eligió el estado, el número o quién lo cargó: eso lo pone el servidor.",
               "The request chose the status, the number or who added it: the server sets those.")
        exigir(nueva[1] == datos["titulo"].strip(), "El título no se guardó como en la página, sin espacios en las puntas.",
               "The title wasn't stored as the page does, without spaces at the ends.")


@banco
def revisar_estado(b):
    antes = b.filas()
    cerrar = {"estado": "cerrado"}
    for codigo, quien, numero, que, opciones in (
            (403, AGENTE, 21, ("agente", "agent"), {"datos": cerrar}),
            (403, VIVE, 21, ("quien lo cargó", "whoever added it"), {"datos": cerrar}),
            (404, VIVE, 22, ("uno ajeno", "someone else's"), {"datos": cerrar}),
            (404, MANTIENE, 999, ("uno que no está", "one that isn't there"), {"datos": cerrar}),
            (401, NADIE, 21, ("sin cookie ni token", "with neither cookie nor token"), {"datos": cerrar}),
            (422, MANTIENE, 21, ("un estado que no existe", "a status that doesn't exist"), {"datos": {"estado": "roto"}}),
            (422, MANTIENE, 21, ("sin estado", "no status"), {"datos": {}}),
            (422, MANTIENE, 21, ("una lista en vez de un objeto", "a list instead of an object"), {"datos": ["cerrado"]}),
            (400, MANTIENE, 21, ("JSON cortado", "cut-off JSON"), {"crudo": '{"estado": '}),
            (415, MANTIENE, 21, ("no dice ser JSON", "doesn't say it's JSON"), {"datos": cerrar, "tipo": "text/plain"})):
        b.espera(codigo, quien, "POST", f"/api/arreglos/{numero}/estado", que=que, **opciones)
        exigir(b.filas() == antes, f"Un cambio de estado rechazado ({que[0]}) cambió la base.",
               f"A rejected status change ({que[1]}) changed the database.")
    arreglo = b.espera(200, MANTIENE, "POST", "/api/arreglos/21/estado", que=("mantenimiento", "maintenance"),
                       datos={"estado": "en_curso"})
    filas = b.filas()
    exigir(filas[0][4] == "en_curso" and filas[1:] == antes[1:], "Con 200, tiene que cambiar ese arreglo y ningún otro.",
           "With 200, that repair has to change and no other.")
    comparar(arreglo, filas[0])


@banco
def revisar_paginas(b):
    antes = len(b.filas())
    exigir(b.pedir(NADIE, "GET", "/arreglos").status_code == 303, "Sin sesión, /arreglos ya no lleva a /entrar.",
           "Without a session, /arreglos no longer leads to /entrar.")
    for codigo, metodo, ruta, quien, formulario in (
            (200, "GET", "/arreglos", VIVE, None), (200, "GET", "/arreglos/21", MANTIENE, None),
            (404, "GET", "/arreglos/22", VIVE, None), (422, "POST", "/arreglos", VIVE, {"titulo": "", "sector": "Patio"}),
            (303, "POST", "/arreglos", VIVE, NUEVO), (303, "POST", "/arreglos/22/estado", MANTIENE, {"estado": "cerrado"})):
        respuesta = b.espera(codigo, quien, metodo, ruta, que=("la página", "the page"), formulario=formulario)
        exigir("html" in respuesta.content_type, f"{metodo} {ruta} es una página y dejó de contestar HTML.",
               f"{metodo} {ruta} is a page and stopped answering HTML.")
    exigir(len(b.filas()) == antes + 1, "El formulario de la página ya no guarda como antes.",
           "The page's form no longer stores as before.")


# --- tus pruebas

ROTAS = {
    "contacto": ("la API muestra el contacto de quien lo cargó", "the API shows the contact of whoever added it"),
    "campo": ("titulo pasa a llamarse nombre", "titulo is renamed nombre"),
    "cabecera": ("el 401 no trae WWW-Authenticate", "the 401 doesn't carry WWW-Authenticate"),
    "estado": ("contesta 403 y cambia el estado igual", "it answers 403 and changes the status anyway"),
}


def romper(app, como):
    """Una versión equivocada de tu API, para ver si tus pruebas avisan."""
    from flask import request

    def arreglos(datos):
        if isinstance(datos, dict):
            return ([datos] if "titulo" in datos else []) + [a for v in datos.values() for a in arreglos(v)]
        return [a for v in datos for a in arreglos(v)] if isinstance(datos, list) else []

    @app.after_request
    def cambiar(respuesta):
        if not request.path.startswith("/api/"):
            return respuesta
        if como == "cabecera":
            respuesta.headers.pop("WWW-Authenticate", None)
        elif como == "estado" and respuesta.status_code == 403 and request.path.endswith("/estado"):
            with closing(sqlite3.connect(app.config["DATABASE"])) as c:
                c.execute("UPDATE arreglos SET estado = CASE estado WHEN 'cerrado' THEN 'nuevo' ELSE 'cerrado' END"
                          " WHERE id = ?", (next(iter(request.view_args.values())),))
                c.commit()
        elif como in ("contacto", "campo") and respuesta.status_code < 300 and respuesta.is_json:
            datos = respuesta.get_json()
            for arreglo in arreglos(datos):
                if como == "contacto":
                    arreglo["contacto"] = "vera@example.org"
                else:
                    arreglo["nombre"] = arreglo.pop("titulo")
            respuesta.data = json.dumps(datos)
        return respuesta
    return app


def correr_pruebas(modulo, como):
    """En otro proceso: corre las pruebas de `modulo` contra tu API, entera o rota."""
    import unittest
    import app
    original = app.create_app
    if como != "entera":
        app.create_app = lambda config=None: romper(original(config), como)
    suite = unittest.defaultTestLoader.loadTestsFromName(modulo)
    resultado = unittest.TextTestRunner(stream=sys.stdout, verbosity=0).run(suite)
    print(f"RESULTADO {resultado.testsRun} {len(resultado.failures) + len(resultado.errors)}")
    return 0


def lanzar(modulo, como):
    salida = subprocess.run([sys.executable, "-B", str(AQUI / "laboratorio.py"), "_correr", modulo, como], cwd=TRABAJO,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace",
                            env={**os.environ, "TRABAJO": str(TRABAJO), "PYTHONIOENCODING": "utf-8"}).stdout
    hallado = re.search(r"^RESULTADO (\d+) (\d+)$", salida, re.M)
    exigir(hallado, f"{modulo}.py no corre. Probalo con: python -m unittest {modulo}",
           f"{modulo}.py doesn't run. Try it with: python -m unittest {modulo}")
    return int(hallado[1]), int(hallado[2])


def revisar_pruebas():
    for modulo in ("test_contrato", "test_api"):
        corridas, fallas = lanzar(modulo, "entera")
        exigir(corridas and not fallas, f"{modulo}: {fallas} de {corridas} pruebas no pasan. Miralas con: python -m unittest {modulo}",
               f"{modulo}: {fallas} of {corridas} tests don't pass. Look at them with: python -m unittest {modulo}")
    for como, (es, en) in ROTAS.items():
        exigir(lanzar("test_api", como)[1], f"test_api no avisa si {es}.", f"test_api doesn't notice when {en}.")


# --- los clientes

def sin_comentarios(texto):
    texto = re.sub(r"/\*.*?\*/|<!--.*?-->|\{#.*?#\}", "", texto, flags=re.S)
    return re.sub(r"(^|\s)//.*", r"\1", texto)


def revisar_boton():
    token = TRABAJO / "token-agente.txt"
    token = token.read_text(encoding="utf-8").strip() if token.is_file() else None
    for ruta in sorted([*TRABAJO.glob("static/**/*"), *TRABAJO.glob("templates/**/*")]):
        if not ruta.is_file():
            continue
        texto = ruta.read_text(encoding="utf-8", errors="replace")
        exigir(not (token and token in texto) and not re.search(r"\bbearer\b|\bauthorization\b", sin_comentarios(texto), re.I),
               f"{ruta.name} manda o contiene un token. Lo que llega al navegador lo puede leer cualquiera que abra la página.",
               f"{ruta.name} sends or contains a token. Whatever reaches the browser can be read by anyone who opens the page.")
    codigo = sin_comentarios((TRABAJO / "static/estado.js").read_text(encoding="utf-8"))
    exigir("fetch" in codigo and re.search(r"application/json", codigo, re.I),
           "estado.js no dice que lo que manda es JSON.", "estado.js doesn't say that what it sends is JSON.")
    exigir(re.search(r"\bok\b|\bstatus\b", codigo), "estado.js no mira si la respuesta salió bien.",
           "estado.js doesn't look at whether the response was a success.")


@banco
def revisar_agente(b):
    from werkzeug.serving import WSGIRequestHandler, make_server

    class Callado(WSGIRequestHandler):
        def log(self, *_):
            pass

    b.app.testing = False
    b.app.logger.disabled = True
    servidor = make_server("127.0.0.1", 0, b.app, threaded=True, request_handler=Callado)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    antes = b.filas()
    entorno = {**os.environ, "ARREGLOS_SERVIDOR": f"http://127.0.0.1:{servidor.server_port}", "ARREGLOS_TOKEN": "t14",
               "PYTHONIOENCODING": "utf-8", "no_proxy": "127.0.0.1"}
    try:
        for vuelta in (1, 2):
            salida = subprocess.run([sys.executable, "-B", str(TRABAJO / "agente.py")], cwd=TRABAJO, env=entorno, text=True,
                                    encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
            ultima = (salida.stdout.strip().splitlines() or ["-"])[-1]
            exigir(salida.returncode == 0, f"agente.py se cortó: {ultima}", f"agente.py stopped: {ultima}")
            exigir("403" in salida.stdout, "agente.py no muestra el 403 del cambio de estado.",
                   "agente.py doesn't show the 403 of the status change.")
            filas = b.filas()
            exigir(filas[:len(antes)] == antes and len(filas) == len(antes) + 1 and filas[-1][4:] == ("nuevo", 14),
                   f"Después de correr agente.py {vuelta} vez o veces, tiene que haber un solo arreglo más, suyo y como nuevo.",
                   f"After running agente.py {vuelta} time(s), there has to be only one more repair, its own and as nuevo.")
    finally:
        servidor.shutdown()
        servidor.server_close()


def revisar():
    global IDIOMA
    if not (TRABAJO / "contrato.txt").is_file() or not (TRABAJO / "app.py").is_file():
        raise Falla("Falta tu copia. Corré: python3 laboratorio.py preparar")
    if "# idioma: en" in (TRABAJO / "contrato.txt").read_text(encoding="utf-8-sig"):
        IDIOMA = "en"
    try:
        import flask  # noqa: F401
    except ImportError:
        raise Falla(di("Este Python no tiene Flask. Activá el entorno virtual y probá otra vez.",
                       "This Python doesn't have Flask. Activate the virtual environment and try again."))
    bien = True
    for nombre, parte in (
            (di("el contrato", "the contract"), revisar_contrato),
            (di("quién pide", "who is asking"), revisar_quien),
            (di("listar y ver", "list and view"), revisar_lectura),
            (di("cargar", "create"), revisar_carga),
            (di("cambiar el estado", "change the status"), revisar_estado),
            (di("las páginas", "the pages"), revisar_paginas),
            (di("tus pruebas", "your tests"), revisar_pruebas),
            (di("el botón, leído", "the button, read"), revisar_boton),
            (di("el agente", "the agent"), revisar_agente)):
        try:
            parte()
            print(di("bien", "ok") + f"   {nombre}")
        except Falla as error:
            bien = False
            print(di("falta", "todo") + f"  {nombre}: {error}")
        except Exception as error:
            bien = False
            print(di("falta", "todo") + f"  {nombre}: {explicar(error)}")
    print(di("Todo coincide. Falta lo que solo se ve en el navegador.",
             "Everything matches. What can only be seen in the browser is left.") if bien else di("Todavía no.", "Not yet."))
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
        return revisar() if argumentos == ["revisar"] else correr_pruebas(*argumentos[1:])
    print(__doc__)
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Falla as falla:
        print(falla)
        sys.exit(1)
