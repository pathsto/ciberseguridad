"""Arma tu copia y revisa tu aplicación y tu tabla de casos.

    python3 laboratorio.py preparar [es|en]
    python ../laboratorio.py revisar      (desde trabajo/, con el entorno activado)

El revisor no usa tu arreglos.db: crea bases nuevas en una carpeta temporal, con
otros arreglos, y le hace los pedidos a tu aplicación sin levantar un servidor.
"""
import ast
import importlib
import os
import re
import shutil
import sqlite3
import sys
import tempfile
import traceback
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

AQUI = Path(__file__).resolve().parent
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
MARCA = "base-de-la-revision"
TABLAS = ("personas", "arreglos", "sesiones")

TABLA = {
    "es": """\
# idioma: es
# Los cinco casos. «previsto» se completa ANTES de probar y después no se cambia.
# Códigos: un número, por ejemplo 200. Estados: nuevo, en_curso o cerrado. Filas: cuántas.
#
# caso | previsto | observado
1 código de /arreglos, con las tablas creadas y sin filas | |
2 código de /arreglos/99 | |
3a estado del 9 en la página, antes de confirmar el cambio | |
3b estado del 9 en la página, después de confirmarlo | |
4 filas en la lista, después de reiniciar el servidor | |
5 filas en la lista, después de correr crear-base otra vez | |
""",
    "en": """\
# idioma: en
# The five cases. Complete "expected" BEFORE testing and don't change it afterwards.
# Codes: a number, for example 200. States: nuevo, en_curso or cerrado. Rows: how many.
#
# case | expected | observed
1 code of /arreglos, with the tables created and no rows | |
2 code of /arreglos/99 | |
3a state of 9 on the page, before committing the change | |
3b state of 9 on the page, after committing it | |
4 rows in the list, after restarting the server | |
5 rows in the list, after running crear-base again | |
""",
}

# Datos de la revisión. Ni el número ni el orden en que entran coinciden con la fecha.
PERSONAS = [(5, "alfa", "Persona Alfa", None, "vive"), (6, "beta", "Persona Beta", None, "mantenimiento")]
ARREGLOS = [
    (8, "Persiana trabada", "Detalle beta", "Biblioteca", "en_curso", 6, "2027-02-11 10:00"),
    (41, "Probar <samp>uno</samp> & dos", "Detalle alfa <samp>x</samp>", "Azotea", "nuevo", 5, "2027-02-09 08:15"),
    (23, "Timbre sin sonido", "Detalle gamma", "Lavadero", "cerrado", 5, "2027-02-11 10:00"),
    (30, "Vidrio rajado", "Detalle delta", "Terraza", "nuevo", 6, "2027-02-20 21:45"),
]
ORDEN = [30, 23, 8, 41]  # fecha más nueva primero; si empatan, el número más alto

IDIOMA = "es"


def di(es, en):
    return en if IDIOMA == "en" else es


class Falla(Exception):
    """Algo que hay que corregir, dicho para quien estudia."""


def exigir(condicion, es, en):
    if not condicion:
        raise Falla(di(es, en))


class Lector(HTMLParser):
    """Junta el texto, los enlaces y los elementos de una página."""

    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.partes, self.enlaces, self.elementos = [], [], set()
        self.feed(html)
        self.close()
        self.texto = " ".join("".join(self.partes).split())
        self.trozos = {" ".join(parte.split()) for parte in self.partes} - {""}
        rutas = [urlsplit(urljoin("http://127.0.0.1/arreglos", enlace)).path for enlace in self.enlaces]
        numeros = [int(r.rsplit("/", 1)[1]) for r in rutas if re.fullmatch(r"/arreglos/[0-9]+", r)]
        self.numeros = list(dict.fromkeys(numeros))  # sin repetidos, en el orden de la página

    def handle_starttag(self, nombre, atributos):
        self.elementos.add(nombre)
        if nombre == "a":
            self.enlaces += [valor for clave, valor in atributos if clave == "href" and valor]

    def handle_data(self, datos):
        self.partes.append(datos)


# --- Conexiones que anotan lo que se les pide

CONECTAR = sqlite3.connect
abiertas = []


class Cursor(sqlite3.Cursor):
    def execute(self, consulta, valores=()):
        self.connection.consultas.append((consulta, valores))
        return super().execute(consulta, valores)


class Conexion(sqlite3.Connection):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.consultas, self.cerrada, self.claves = [], False, None

    def cursor(self, factory=Cursor):
        return super().cursor(factory)

    def execute(self, consulta, valores=()):
        return self.cursor().execute(consulta, valores)

    def close(self):
        if not self.cerrada:
            self.row_factory = None
            self.claves = super().execute("PRAGMA foreign_keys").fetchone()[0]
        self.cerrada = True
        super().close()


def conectar(database, *args, **kwargs):
    """Reemplaza a sqlite3.connect mientras corre tu aplicación."""
    if MARCA not in os.fsdecode(database):  # así la revisión nunca toca tu arreglos.db
        raise Falla(di("base.py abre una base fija. La ruta tiene que salir de current_app.config[\"DATABASE\"].",
                       "base.py opens a fixed database. The path has to come from current_app.config[\"DATABASE\"]."))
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


# --- Tu aplicación

def preparar(idioma):
    if idioma not in TABLA:
        raise Falla("Uso: python3 laboratorio.py preparar [es|en]")
    if TRABAJO.exists():
        raise Falla(di(f"Ya hay una carpeta {TRABAJO.name}. Cambiale el nombre y probá otra vez.",
                       f"There's already a folder called {TRABAJO.name}. Rename it and try again."))
    inicial = AQUI / "inicial"
    shutil.copytree(inicial, TRABAJO, ignore=shutil.ignore_patterns("base*.py", "__pycache__", "*.db"))
    shutil.copy(inicial / ("base.en.py" if idioma == "en" else "base.py"), TRABAJO / "base.py")
    (TRABAJO / "casos.txt").write_text(TABLA[idioma], encoding="utf-8")
    print(di("Listo: tu copia está en la carpeta trabajo.",
             "Done: your copy is in the trabajo folder."))


def explicar(error):
    donde = ""
    for paso in traceback.extract_tb(error.__traceback__):
        if Path(paso.filename).resolve().parent in (TRABAJO, TRABAJO / "templates"):
            donde = f" ({Path(paso.filename).name}:{paso.lineno})"
    return f"{type(error).__name__}: {(str(error).splitlines() or [''])[0]}{donde}"


def cargar_app(ruta):
    """Crea la aplicación de trabajo/ con la base que está en `ruta`."""
    for nombre in ("app", "base", "datos"):
        sys.modules.pop(nombre, None)
    try:
        app = importlib.import_module("app").create_app({"DATABASE": str(ruta)})
    except Falla:
        raise
    except Exception as error:
        raise Falla(di("tu aplicación no arranca: ", "your application doesn't start: ") + explicar(error)) from error
    exigir(hasattr(app, "test_client"), "create_app tiene que terminar con «return app».",
           "create_app has to end with “return app”.")
    exigir(not app.debug, "La aplicación queda en modo debug. Sacalo.",
           "The application is left in debug mode. Remove it.")
    app.testing = True  # así un error de tu código llega hasta acá, con su causa
    return app


def pedir(app, metodo, ruta):
    """Hace un pedido y devuelve el código, el HTML y las conexiones que abrió."""
    antes = len(abiertas)
    try:
        respuesta = app.test_client().open(ruta, method=metodo)
        texto = respuesta.get_data(as_text=True)
        respuesta.close()
    except Falla:
        raise
    except Exception as error:
        raise Falla(di(f"{metodo} {ruta}: tu código se frenó con ",
                       f"{metodo} {ruta}: your code stopped with ") + explicar(error)) from error
    return respuesta.status_code, texto, abiertas[antes:]


def leer(app, ruta, esperado=200, metodo="GET"):
    codigo, texto, _ = pedir(app, metodo, ruta)
    exigir(codigo == esperado, f"{metodo} {ruta}: se esperaba {esperado} y llegó {codigo}.",
           f"{metodo} {ruta}: expected {esperado} and got {codigo}.")
    return Lector(texto)


def crear_base(app):
    """Corre crear-base y devuelve el error, si lo hubo."""
    from flask.cli import FlaskGroup  # el comando «flask»: prepara el contexto igual que en la terminal
    grupo = FlaskGroup(create_app=lambda: app, load_dotenv=False)
    resultado = app.test_cli_runner().invoke(grupo, ["crear-base"])
    if isinstance(resultado.exception, Falla):
        raise resultado.exception
    if resultado.exit_code == 0:
        return None
    if resultado.exception is None or isinstance(resultado.exception, SystemExit):
        return resultado.output.strip() or f"exit {resultado.exit_code}"
    return explicar(resultado.exception)


def filas(ruta):
    con = CONECTAR(ruta)
    try:
        return {tabla: con.execute(f"SELECT * FROM {tabla} ORDER BY 1").fetchall() for tabla in TABLAS}
    except sqlite3.OperationalError as error:
        raise Falla(di("crear-base no deja las tres tablas: ", "crear-base doesn't leave the three tables: ")
                    + str(error)) from error
    finally:
        con.close()


def llenar(ruta):
    con = CONECTAR(ruta)
    try:
        with con:
            con.executemany("INSERT INTO personas (id, usuario, nombre, contacto, rol) VALUES (?, ?, ?, ?, ?)", PERSONAS)
            con.executemany("INSERT INTO arreglos (id, titulo, detalle, sector, estado, creado_por, creado_en)"
                            " VALUES (?, ?, ?, ?, ?, ?, ?)", ARREGLOS)
            con.execute("INSERT INTO sesiones (hash_token, persona_id, vence_en) VALUES ('x', 5, '2027-02-28 00:00')")
    except sqlite3.Error as error:
        raise Falla(di("las tablas no son las de esquema.sql: ", "the tables aren't the ones in esquema.sql: ")
                    + str(error)) from error
    finally:
        con.close()


def nueva(carpeta, nombre, con_filas=True):
    """Una base recién creada por tu comando. Devuelve la aplicación y la ruta."""
    ruta = carpeta / f"{MARCA}-{nombre}.db"
    app = cargar_app(ruta)
    error = crear_base(app)
    exigir(error is None, f"crear-base falla la primera vez: {error}", f"crear-base fails the first time: {error}")
    vacias = filas(ruta)
    exigir(not any(vacias.values()), "crear-base carga datos. Tiene que dejar las tablas vacías.",
           "crear-base loads data. It has to leave the tables empty.")
    if con_filas:
        llenar(ruta)
    return app, ruta


# --- Las partes de la revisión

def revisar_fuente(_carpeta):
    for nombre in ("app.py", "base.py"):
        arbol = ast.parse((TRABAJO / nombre).read_text(encoding="utf-8"), nombre)
        for nodo in ast.walk(arbol):
            if isinstance(nodo, ast.keyword) and nodo.arg == "debug":
                exigir(isinstance(nodo.value, ast.Constant) and not nodo.value.value,
                       f"{nombre} prende el modo debug. Sacalo.", f"{nombre} turns debug mode on. Remove it.")
            if isinstance(nodo, ast.Constant):
                exigir(nodo.value not in ("0.0.0.0", "::"),
                       f"{nombre} escucha en todas las interfaces. Tiene que ser 127.0.0.1.",
                       f"{nombre} listens on every interface. It has to be 127.0.0.1.")


def revisar_conexion(carpeta):
    app, _ = nueva(carpeta, "conexion")
    for ruta in ("/arreglos", "/arreglos/8", "/arreglos/5000"):
        _, _, usadas = pedir(app, "GET", ruta)
        exigir(usadas, f"GET {ruta} no abrió ninguna conexión: ¿lee de la lista, o de una conexión de otro pedido?",
               f"GET {ruta} opened no connection: does it read from the list, or from another request's connection?")
        exigir(len(usadas) == 1, f"GET {ruta} abrió {len(usadas)} conexiones. Alcanza con una por pedido.",
               f"GET {ruta} opened {len(usadas)} connections. One per request is enough.")
        exigir(usadas[0].cerrada, f"GET {ruta} dejó la conexión abierta al terminar.",
               f"GET {ruta} left the connection open at the end.")
        exigir(usadas[0].claves == 1, f"GET {ruta} usó una conexión sin las claves foráneas activadas.",
               f"GET {ruta} used a connection without foreign keys turned on.")
    base = sys.modules["base"]
    try:
        with app.app_context():
            iguales = base.conexion() is base.conexion()
    except Falla:
        raise
    except Exception as error:
        raise Falla(di("conexion() se frenó con ", "conexion() stopped with ") + explicar(error)) from error
    exigir(iguales, "conexion() abre otra conexión cada vez que se la llama en el mismo pedido.",
           "conexion() opens another connection each time it's called in the same request.")


def revisar_lista(carpeta):
    app, ruta = nueva(carpeta, "lista", con_filas=False)
    vacia = leer(app, "/arreglos")
    llenar(ruta)
    codigo, html, usadas = pedir(app, "GET", "/arreglos")
    exigir(codigo == 200, f"GET /arreglos: se esperaba 200 y llegó {codigo}.",
           f"GET /arreglos: expected 200 and got {codigo}.")
    pagina = Lector(html)
    for arreglo in ARREGLOS:
        for valor in (arreglo[1], arreglo[3], arreglo[6]):
            exigir(valor in pagina.texto, f"La lista no muestra este dato de la base: {valor}",
                   f"The list doesn't show this value from the database: {valor}")
    exigir("samp" not in pagina.elementos, "En la lista, una parte de un título llegó como elemento y no como texto.",
           "In the list, part of a title arrived as an element and not as text.")
    exigir(sorted(pagina.numeros) == sorted(ORDEN), "La lista no tiene un enlace por arreglo de la base, y ninguno más.",
           "The list doesn't have one link per repair in the database, and no others.")
    exigir(any(re.search(r"\border\s+by\b", texto, re.I) for con in usadas for texto, _ in con.consultas),
           "La consulta de la lista no dice en qué orden quiere las filas.",
           "The list's query doesn't say in which order it wants the rows.")
    exigir(pagina.numeros == ORDEN, "La lista no sale en el orden pedido: fecha más nueva primero y, si empatan, número más alto.",
           "The list isn't in the requested order: newest date first and, if tied, highest number.")
    exigir(not vacia.numeros and vacia.trozos - pagina.trozos,
           "Con la base vacía, la lista no muestra un aviso.", "With an empty database, the list shows no notice.")
    leer(app, "/arreglos", 405, "POST")


def revisar_detalle(carpeta):
    app, _ = nueva(carpeta, "detalle")
    textos = set()
    for arreglo in ARREGLOS:
        ruta = f"/arreglos/{arreglo[0]}"
        pagina = leer(app, ruta)
        for lugar, campo in ((1, "titulo"), (2, "detalle"), (3, "sector"), (4, "estado"), (6, "creado_en")):
            valor, texto = arreglo[lugar], pagina.texto
            if campo == "estado":  # vale «en_curso», «en curso» o «En curso»
                valor, texto = valor.replace("_", " "), texto.replace("_", " ").lower()
            exigir(valor in texto, f"{ruta}: no se ve su {campo}. ¿La consulta trae esa columna?",
                   f"{ruta}: its {campo} isn't there. Does the query bring that column?")
        exigir("samp" not in pagina.elementos, f"{ruta}: una parte de un dato llegó como elemento y no como texto.",
               f"{ruta}: part of a value arrived as an element and not as text.")
        exigir(not any(otro[2] in pagina.texto for otro in ARREGLOS if otro is not arreglo),
               f"{ruta}: aparecen datos de otro arreglo.", f"{ruta}: data from another repair appears.")
        con_valor = [texto for con in abiertas[-1:] for texto, valores in con.consultas
                     if str(arreglo[0]) in map(str, valores.values() if isinstance(valores, dict) else valores)]
        exigir(con_valor, "La consulta del detalle no recibe el número como parámetro.",
               "The detail's query doesn't receive the number as a parameter.")
        textos.update(con_valor)
    exigir(len(textos) == 1, "El texto de la consulta del detalle cambia con cada número.",
           "The text of the detail's query changes with each number.")
    for numero in ("0", "1", "5000", "ocho"):
        leer(app, f"/arreglos/{numero}", 404)
    leer(app, "/arreglos/8", 405, "POST")


def revisar_guardado(carpeta):
    app, ruta = nueva(carpeta, "guardado")
    leer(app, "/arreglos")
    otra = CONECTAR(ruta)
    try:
        otra.execute("UPDATE arreglos SET titulo = 'Cambio de otra conexión' WHERE id = 8")
        exigir("Cambio de otra" not in leer(app, "/arreglos/8").texto, "Se ve un cambio que nadie confirmó.",
               "A change nobody committed can be seen.")
        otra.commit()
    finally:
        otra.close()
    exigir("Cambio de otra" in leer(app, "/arreglos/8").texto and "Cambio de otra" in leer(app, "/arreglos").texto,
           "Un cambio confirmado desde otra conexión no aparece al recargar.",
           "A change committed from another connection doesn't appear on reload.")
    antes = filas(ruta)
    app = cargar_app(ruta)  # como al reiniciar el servidor
    exigir(filas(ruta) == antes, "Al arrancar otra vez, la aplicación cambia lo que había en la base.",
           "On starting again, the application changes what was in the database.")
    leer(app, "/arreglos")
    crear_base(app)  # puede avisar o fallar; lo que no puede es borrar
    exigir(filas(ruta) == antes, "Correr crear-base por segunda vez cambia o borra lo que había.",
           "Running crear-base a second time changes or deletes what was there.")
    vacio = carpeta / f"{MARCA}-vacio.db"
    vacio.touch()  # lo que deja sqlite3.connect si alguien abre la página antes de tiempo
    error = crear_base(cargar_app(vacio))
    exigir(error is None, f"crear-base no crea las tablas si el archivo ya existe y está vacío: {error}",
           f"crear-base doesn't create the tables if the file already exists and is empty: {error}")
    filas(vacio)


def leer_tabla():
    tabla = {}
    for linea in (TRABAJO / "casos.txt").read_text(encoding="utf-8-sig").splitlines():
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        partes = [parte.strip() for parte in linea.split("|")]
        clave = (partes[0].split() or [""])[0].lower()
        exigir(clave not in tabla, f"casos.txt: el caso {clave} está dos veces.", f"casos.txt: case {clave} is there twice.")
        tabla[clave] = [parte.lower().replace(" ", "_").strip("«»\"'") for parte in partes[1:3]]
    return tabla


def revisar_tabla(carpeta):
    """Repite los casos con los datos de ejemplo y tu aplicación."""
    tabla = leer_tabla()
    app, ruta = nueva(carpeta, "casos", con_filas=False)
    visto = {"1": str(pedir(app, "GET", "/arreglos")[0])}
    sys.path.insert(0, str(AQUI / "inicial"))
    try:
        for nombre in ("cargar", "datos"):
            sys.modules.pop(nombre, None)
        importlib.import_module("cargar").cargar(ruta)
    finally:
        sys.path.remove(str(AQUI / "inicial"))
    visto["2"] = str(pedir(app, "GET", "/arreglos/99")[0])
    visto["3a"] = next(fila[4] for fila in filas(ruta)["arreglos"] if fila[0] == 9)
    visto["3b"] = "cerrado"  # el cambio que pide la práctica: cambiar.py 9 cerrado
    visto["4"] = str(len(leer(cargar_app(ruta), "/arreglos").numeros))
    crear_base(app)
    visto["5"] = str(len(leer(app, "/arreglos").numeros))
    for caso, valor in visto.items():
        previsto, observado = (tabla.get(caso, []) + ["", ""])[:2]
        exigir(previsto and observado, f"casos.txt: falta completar el caso {caso}.", f"casos.txt: case {caso} isn't complete.")
        forma = r"nuevo|en_curso|cerrado" if caso.startswith("3") else r"[0-9]+"
        exigir(re.fullmatch(forma, previsto) and re.fullmatch(forma, observado),
               f"casos.txt: en el caso {caso} va " + ("un estado: nuevo, en_curso o cerrado." if caso.startswith("3") else "un número."),
               f"casos.txt: case {caso} takes " + ("a state: nuevo, en_curso or cerrado." if caso.startswith("3") else "a number."))
        exigir(observado == valor, f"casos.txt: en el caso {caso}, «observado» no es lo que da tu aplicación. Repetilo.",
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
        (di("arranque", "start-up"), revisar_fuente),
        (di("una conexión por pedido", "one connection per request"), revisar_conexion),
        (di("la lista", "the list"), revisar_lista),
        (di("el detalle", "the detail"), revisar_detalle),
        (di("lo guardado sigue", "what's stored stays"), revisar_guardado),
        (di("tu tabla", "your table"), revisar_tabla),
    ]
    for nombre, parte in partes:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as carpeta:
            try:
                parte(Path(carpeta).resolve())
                print(di("bien", "ok") + f"   {nombre}")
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
