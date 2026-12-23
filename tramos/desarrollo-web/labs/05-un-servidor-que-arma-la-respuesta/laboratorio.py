"""Arma tu copia y revisa tu aplicación y tu tabla.

    python3 laboratorio.py preparar [es|en]
    python ../laboratorio.py revisar      (desde trabajo/, con el entorno activado)

El revisor no guarda las respuestas: le hace los pedidos a tu aplicación, sin
levantar un servidor, y compara tu tabla con lo que tu aplicación hizo.
"""
import ast
import importlib
import os
import re
import shutil
import sys
import traceback
import types
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

AQUI = Path(__file__).resolve().parent
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
PEDIDOS = [
    ("GET", "/arreglos"),
    ("GET", "/arreglo"),
    ("GET", "/arreglos/99"),
    ("GET", "/arreglos/siete"),
    ("POST", "/arreglos/7"),
    ("GET", "/arreglos/12"),
]
PAGINAS = ["/arreglos/12", "/pegado/12"]

TABLA = {
    "es": """\
# idioma: es
# Los seis pedidos. «previsto» se completa ANTES de probar y después no se cambia.
# previsto y observado: el código, por ejemplo 200.
# contestó: funcion, si corrió una función tuya; flask, si Flask contestó sin llamarla.
#
# pedido | previsto | observado | contestó
{pedidos}
#
# ¿Cómo llegó SALIDA en el HTML?
# texto, si llegó con &lt;b&gt;; elemento, si llegó con <b>.
# página | cómo llegó
{paginas}
""",
    "en": """\
# idioma: en
# The six requests. Complete "expected" BEFORE testing and don't change it afterwards.
# expected and observed: the code, for example 200.
# answered: function, if one of your functions ran; flask, if Flask answered without calling it.
#
# request | expected | observed | answered
{pedidos}
#
# How did SALIDA arrive in the HTML?
# text, if it arrived with &lt;b&gt;; element, if it arrived with <b>.
# page | how it arrived
{paginas}
""",
}

# Datos de la revisión: otros arreglos, para que una página escrita a mano no pase.
PRUEBA = [
    {"id": 41, "titulo": "Probar <samp>uno</samp> & dos", "detalle": "Detalle alfa <samp>x</samp>",
     "sector": "Azotea", "estado": "nuevo"},
    {"id": 8, "titulo": "Persiana trabada", "detalle": "Detalle beta",
     "sector": "Biblioteca", "estado": "en_curso"},
    {"id": 23, "titulo": "Timbre sin sonido", "detalle": "Detalle gamma",
     "sector": "Lavadero", "estado": "cerrado"},
]

IDIOMA = "es"


def di(es, en):
    return en if IDIOMA == "en" else es


class Falla(Exception):
    """Algo que hay que corregir, dicho para quien estudia."""


class Lector(HTMLParser):
    """Junta el texto, los enlaces y los elementos de una página."""

    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.partes, self.enlaces, self.elementos = [], [], set()
        self.feed(html)
        self.close()
        self.texto = " ".join("".join(self.partes).split())

    def handle_starttag(self, nombre, atributos):
        self.elementos.add(nombre)
        if nombre == "a":
            self.enlaces += [valor for clave, valor in atributos if clave == "href" and valor]

    def handle_data(self, datos):
        self.partes.append(datos)


def preparar(idioma):
    if idioma not in TABLA:
        raise Falla("Uso: python3 laboratorio.py preparar [es|en]")
    if TRABAJO.exists():
        raise Falla(di(f"Ya hay una carpeta {TRABAJO.name}. Cambiale el nombre y probá otra vez.",
                       f"There's already a folder called {TRABAJO.name}. Rename it and try again."))
    inicial = AQUI / "inicial"
    shutil.copytree(inicial, TRABAJO, ignore=shutil.ignore_patterns("app*.py", "__pycache__"))
    shutil.copy(inicial / ("app.en.py" if idioma == "en" else "app.py"), TRABAJO / "app.py")
    pedidos = "\n".join(f"{metodo} {ruta} | | |" for metodo, ruta in PEDIDOS)
    paginas = "\n".join(f"{ruta} |" for ruta in PAGINAS)
    tabla = TABLA[idioma].format(pedidos=pedidos, paginas=paginas)
    (TRABAJO / "pedidos.txt").write_text(tabla, encoding="utf-8")
    print(di("Listo: tu copia está en la carpeta trabajo.",
             "Done: your copy is in the trabajo folder."))


def cargar(datos=None):
    """Crea la aplicación de trabajo/. Con `datos`, en lugar de los de datos.py."""
    for nombre in ("app", "datos"):
        sys.modules.pop(nombre, None)
    if datos is not None:
        falso = types.ModuleType("datos")
        falso.ARREGLOS = [dict(arreglo) for arreglo in datos]
        sys.modules["datos"] = falso
    try:
        modulo = importlib.import_module("app")
        app = modulo.create_app()
    except Exception as error:
        raise Falla(di("app.py no arranca: ", "app.py doesn't start: ") + explicar(error)) from error
    if not hasattr(app, "test_client"):
        raise Falla(di("create_app tiene que terminar con «return app».",
                       "create_app has to end with “return app”."))
    if app.debug:
        raise Falla(di("La aplicación queda en modo debug. Sacalo.",
                       "The application is left in debug mode. Remove it."))
    app.testing = True  # así un error de tu código llega hasta acá, con su causa
    app.corrio = False

    def anotar(funcion):
        def envuelta(*args, **kwargs):
            app.corrio = True
            return funcion(*args, **kwargs)
        return envuelta

    for nombre, funcion in list(app.view_functions.items()):
        app.view_functions[nombre] = anotar(funcion)
    return app


def explicar(error):
    donde = ""
    for paso in traceback.extract_tb(error.__traceback__):
        if Path(paso.filename).resolve().parent in (TRABAJO, TRABAJO / "templates"):
            donde = f" ({Path(paso.filename).name}:{paso.lineno})"
    return f"{type(error).__name__}: {error}{donde}"


def pedir(app, metodo, ruta):
    app.corrio = False
    try:
        respuesta = app.test_client().open(ruta, method=metodo)
        texto = respuesta.get_data(as_text=True)
    except Exception as error:
        raise Falla(di(f"{metodo} {ruta}: tu código se frenó con ",
                       f"{metodo} {ruta}: your code stopped with ") + explicar(error)) from error
    return respuesta.status_code, texto, app.corrio


def exigir(condicion, es, en):
    if not condicion:
        raise Falla(di(es, en))


def exigir_codigo(app, metodo, ruta, esperado):
    codigo, texto, _ = pedir(app, metodo, ruta)
    exigir(codigo == esperado,
           f"{metodo} {ruta}: se esperaba {esperado} y llegó {codigo}.",
           f"{metodo} {ruta}: expected {esperado} and got {codigo}.")
    return Lector(texto)


def revisar_fuente():
    arbol = ast.parse((TRABAJO / "app.py").read_text(encoding="utf-8"))
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.keyword) and nodo.arg == "debug":
            exigir(isinstance(nodo.value, ast.Constant) and not nodo.value.value,
                   "app.py prende el modo debug. Sacalo.", "app.py turns debug mode on. Remove it.")
        if isinstance(nodo, ast.Constant):
            exigir(nodo.value not in ("0.0.0.0", "::"),
                   "app.py escucha en todas las interfaces. Tiene que ser 127.0.0.1.",
                   "app.py listens on every interface. It has to be 127.0.0.1.")


def revisar_lista():
    app = cargar(PRUEBA)
    pagina = exigir_codigo(app, "GET", "/arreglos", 200)
    for arreglo in PRUEBA:
        exigir(arreglo["titulo"] in pagina.texto,
               f"La lista no muestra este título tal como está en los datos: {arreglo['titulo']}",
               f"The list doesn't show this title as it is in the data: {arreglo['titulo']}")
    exigir("samp" not in pagina.elementos,
           "En la lista, una parte de un título llegó como elemento y no como texto.",
           "In the list, part of a title arrived as an element and not as text.")
    rutas = {urlsplit(urljoin("http://127.0.0.1/arreglos", enlace)).path for enlace in pagina.enlaces}
    numeros = {int(r.rsplit("/", 1)[1]) for r in rutas if re.fullmatch(r"/arreglos/[0-9]+", r)}
    exigir({a["id"] for a in PRUEBA} <= numeros,
           "En la lista falta el enlace a algún arreglo, con la forma /arreglos/<número>.",
           "The list is missing the link to some repair, in the form /arreglos/<number>.")
    exigir(numeros == {a["id"] for a in PRUEBA} and "Baldosa floja" not in pagina.texto,
           "La lista muestra un arreglo que no está en los datos: ¿quedó la fila de ejemplo?",
           "The list shows a repair that isn't in the data: is the sample row still there?")


def revisar_detalle():
    app = cargar(PRUEBA)
    for arreglo in PRUEBA:
        ruta = f"/arreglos/{arreglo['id']}"
        pagina = exigir_codigo(app, "GET", ruta, 200)
        for campo in ("titulo", "detalle", "sector", "estado"):
            valor, texto = arreglo[campo], pagina.texto
            if campo == "estado":  # vale «en_curso», «en curso» o «En curso»
                valor, texto = valor.replace("_", " "), texto.replace("_", " ").lower()
            exigir(valor in texto, f"{ruta}: no se ve su {campo}, que es: {arreglo[campo]}",
                   f"{ruta}: its {campo} isn't there. It is: {arreglo[campo]}")
        exigir("samp" not in pagina.elementos,
               f"{ruta}: una parte de un dato llegó como elemento y no como texto.",
               f"{ruta}: part of a value arrived as an element and not as text.")
        exigir(not any(otro["detalle"] in pagina.texto for otro in PRUEBA if otro is not arreglo),
               f"{ruta}: aparecen datos de otro arreglo.",
               f"{ruta}: data from another repair appears.")
        exigir("Baldosa floja" not in pagina.texto, f"{ruta}: quedó el texto de ejemplo.",
               f"{ruta}: the sample text is still there.")
    for numero in ("0", "1", "2", "3", "5000", "ocho"):
        exigir_codigo(app, "GET", f"/arreglos/{numero}", 404)
    for ruta in ("/arreglos", "/arreglos/8"):
        exigir_codigo(app, "POST", ruta, 405)


def leer_tabla():
    filas = {}
    for linea in (TRABAJO / "pedidos.txt").read_text(encoding="utf-8-sig").splitlines():
        if not linea.strip() or linea.lstrip().startswith("#"):
            continue
        partes = [parte.strip() for parte in linea.split("|")]
        palabras = partes[0].split()
        if len(palabras) == 2:
            palabras[0] = palabras[0].upper()
        clave = " ".join(palabras)
        exigir(clave not in filas, f"pedidos.txt: {clave} está dos veces.",
               f"pedidos.txt: {clave} is there twice.")
        filas[clave] = partes[1:]
    return filas


def revisar_tabla():
    filas = leer_tabla()
    app = cargar()
    for metodo, ruta in PEDIDOS:
        clave = f"{metodo} {ruta}"
        fila = filas.get(clave, [])
        exigir(len([c for c in fila if c]) >= 3, f"pedidos.txt: falta completar {clave}.",
               f"pedidos.txt: {clave} isn't complete.")
        previsto, observado, contesto = fila[:3]
        exigir(re.fullmatch(r"[1-5][0-9][0-9]", previsto),
               f"pedidos.txt: en {clave}, «previsto» tiene que ser un código de tres cifras.",
               f"pedidos.txt: in {clave}, “expected” has to be a three-digit code.")
        codigo, _, corrio = pedir(app, metodo, ruta)
        exigir(observado == str(codigo),
               f"pedidos.txt: en {clave}, «observado» no es lo que contesta tu aplicación. Repetí el pedido.",
               f"pedidos.txt: in {clave}, “observed” isn't what your application answers. Repeat the request.")
        quien = contesto.lower().replace("ó", "o").strip("«»\"'")
        if quien in ("funcion", "function"):
            quien = "funcion"
        exigir(quien in ("funcion", "flask"),
               f"pedidos.txt: en {clave}, «contestó» es funcion o flask.",
               f"pedidos.txt: in {clave}, “answered” is function or flask.")
        exigir((quien == "funcion") == corrio,
               f"pedidos.txt: en {clave}, revisá quién contestó. ¿De quién es el texto que llegó?",
               f"pedidos.txt: in {clave}, check who answered. Whose is the text that arrived?")
    for ruta in PAGINAS:
        codigo, html, _ = pedir(app, "GET", ruta)
        exigir(codigo == 200 and "SALIDA" in Lector(html).texto,
               f"{ruta} tiene que mostrar el arreglo 12, el del cartel. ¿Cambiaste datos.py?",
               f"{ruta} has to show repair 12, the one about the sign. Did you change datos.py?")
        fila = filas.get(ruta, [""])
        como = fila[0].lower().strip("«»\"'") if fila else ""
        exigir(como in ("texto", "text", "elemento", "element"),
               f"pedidos.txt: en {ruta}, la respuesta es texto o elemento.",
               f"pedidos.txt: for {ruta}, the answer is text or element.")
        exigir(como.startswith("element") == ("b" in Lector(html).elementos),
               f"pedidos.txt: en {ruta}, mirá otra vez el HTML que llegó.",
               f"pedidos.txt: for {ruta}, look again at the HTML that arrived.")


def revisar():
    if not (TRABAJO / "app.py").is_file() or not (TRABAJO / "pedidos.txt").is_file():
        raise Falla("Falta tu copia. Corré: python3 laboratorio.py preparar")
    global IDIOMA
    if "# idioma: en" in (TRABAJO / "pedidos.txt").read_text(encoding="utf-8-sig"):
        IDIOMA = "en"
    try:
        import flask  # noqa: F401
    except ImportError:
        raise Falla(di("Este Python no tiene Flask. Activá el entorno virtual y probá otra vez.",
                       "This Python doesn't have Flask. Activate the virtual environment and try again."))
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(TRABAJO))
    bien = True
    partes = [
        (di("arranque", "start-up"), lambda: (revisar_fuente(), cargar(PRUEBA))),
        (di("la lista", "the list"), revisar_lista),
        (di("el detalle", "the detail"), revisar_detalle),
        (di("tu tabla", "your table"), revisar_tabla),
    ]
    for nombre, parte in partes:
        try:
            parte()
            print(di("bien", "ok") + f"   {nombre}")
        except SyntaxError as error:
            bien = False
            print(di("falta", "todo") + f"  {nombre}: app.py:{error.lineno}: {error.msg}")
        except Falla as error:
            bien = False
            print(di("falta", "todo") + f"  {nombre}: {error}")
    print(di("Todo coincide.", "Everything matches.") if bien else
          di("Todavía no.", "Not yet."))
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
