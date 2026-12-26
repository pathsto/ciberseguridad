"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Prueba el código que publican los textos de clases/06-de-la-base-a-la-pagina, sin
copiarlo acá, y compara las salidas publicadas con las de esta corrida.
Uso, con el Python del entorno: mantenimiento.py <orden> [argumentos]. Lo llama probar.sh.
"""
import json
import os
import platform
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CLASE = AQUI.parents[1] / "clases/06-de-la-base-a-la-pagina"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()

CASOS = {"1": "200 | 200", "2": "404 | 404", "3a": "en_curso | en_curso",
         "3b": "cerrado | cerrado", "4": "5 | 5", "5": "5 | 5"}


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def exigir(condicion, texto):
    if not condicion:
        falla(texto)
    print("bien", texto)


def bloques(archivo, lenguaje):
    texto = (CLASE / archivo).read_text(encoding="utf-8")
    return re.findall(rf"^```{lenguaje}\n(.*?)^```", texto, re.S | re.M)


def sin_borrar(esquema):
    return esquema.replace("CREATE TABLE ", "CREATE TABLE IF NOT EXISTS ")


def resolver(carpeta, archivo="solucion-practica.md"):
    """Pone en `carpeta` la solución publicada."""
    base, app = bloques(archivo, "python")[:2]
    (carpeta / "base.py").write_text(base, encoding="utf-8")
    (carpeta / "app.py").write_text(app, encoding="utf-8")
    lista = carpeta / "templates/lista.html"
    html, veces = re.subn(r" *<tbody>.*</tbody>\n", lambda _: bloques(archivo, "html")[0],
                          lista.read_text(encoding="utf-8"), flags=re.S)
    if veces != 1:
        falla("no encontré tbody en lista.html")
    lista.write_text(html, encoding="utf-8")
    if "CREATE TABLE IF NOT EXISTS personas (" not in (CLASE / archivo).read_text(encoding="utf-8"):
        falla(f"{archivo} no muestra IF NOT EXISTS")
    (carpeta / "esquema.sql").write_text(sin_borrar((AQUI / "inicial/esquema.sql").read_text(encoding="utf-8")),
                                         encoding="utf-8")
    casos = carpeta / "casos.txt"
    renglones = [linea.split("|")[0] + "| " + CASOS[linea.split()[0]] if linea.split()[0] in CASOS else linea
                 for linea in casos.read_text(encoding="utf-8").splitlines()]
    casos.write_text("\n".join(renglones) + "\n", encoding="utf-8")


def correr(carpeta, *argumentos, entrada=None):
    return subprocess.run([sys.executable, "-B", *map(str, argumentos)], cwd=carpeta, text=True, input=entrada,
                          encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          env={**os.environ, "TRABAJO": str(carpeta), "PYTHONIOENCODING": "utf-8", "NO_COLOR": "1"})


def comando(carpeta):
    return correr(carpeta, "-m", "flask", "--app", "app", "crear-base")


def contar(ruta, tabla="arreglos"):
    con = sqlite3.connect(ruta)
    try:
        return con.execute(f"SELECT count(*) FROM {tabla}").fetchone()[0]
    finally:
        con.close()


# --- Versiones válidas e inválidas para el revisor

app, base, lista, esquema, casos = "app.py", "base.py", "templates/lista.html", "esquema.sql", "casos.txt"
PRAGMA = '        g.base.execute("PRAGMA foreign_keys = ON")\n'
FILA = '        g.base.row_factory = sqlite3.Row\n'
RAISE404 = '        if fila is None:\n            abort(404, description="Ese arreglo no está en la base.")\n'
ORDEN = "ORDER BY creado_en DESC, id DESC"
CUERPO = '''    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
        g.base.execute("PRAGMA foreign_keys = ON")
    return g.base
'''
EJECUTA = '        conexion().executescript(archivo.read().decode("utf-8"))\n'
BORRAR = "DROP TABLE IF EXISTS sesiones;\nDROP TABLE IF EXISTS arreglos;\nDROP TABLE IF EXISTS personas;\n"
PRIMERA = "CREATE TABLE IF NOT EXISTS personas ("
FALLAR = [(esquema, "IF NOT EXISTS ", ""), (esquema, "IF NOT EXISTS ", ""), (esquema, "IF NOT EXISTS ", "")]
AVISO = '          {% else %}\n          <tr>\n            <td colspan="4">Todavía no hay arreglos cargados.</td>\n          </tr>\n'

VALIDAS = {
    "la segunda vez falla, sin borrar": FALLAR,
    "pregunta si las tablas están": FALLAR + [
        (base, EJECUTA, '        con = conexion()\n'
                        '        if con.execute("SELECT 1 FROM sqlite_master WHERE name = \'arreglos\'").fetchone():\n'
                        '            click.echo("Ya estaban.")\n            return\n'
                        '        con.executescript(archivo.read().decode("utf-8"))\n')],
    "aviso con if, fuera de la tabla": [
        (lista, AVISO, ""), (lista, "      <table>", "      {% if not arreglos %}<p>No hay nada para arreglar.</p>{% endif %}\n      <table>")],
    "parámetro con nombre": [(app, "WHERE id = ?", "WHERE id = :numero"), (app, "(numero,)", '{"numero": numero}')],
    "fetchall en el detalle": [(app, ").fetchone()", ").fetchall()"), (app, RAISE404, "        if not fila:\n            abort(404)\n        fila = fila[0]\n")],
    "404 devuelto, sin abort": [(app, 'abort(404, description="Ese arreglo no está en la base.")', 'return "<p>No está.</p>", 404')],
    "el cursor, sin fetchall": [(app, "        ).fetchall()\n", "        )\n")],
    "SELECT *": [(app, "SELECT id, titulo, detalle, sector, estado, creado_en", "SELECT *")],
    "orden en minúsculas y con datetime": [(app, ORDEN, "order by datetime(creado_en) desc, id desc")],
    "la otra forma de la documentación": [
        (base, CUERPO, '    con = getattr(g, "_base", None)\n    if con is None:\n'
                       '        con = g._base = sqlite3.connect(current_app.config["DATABASE"])\n'
                       '        con.execute("PRAGMA foreign_keys = 1")\n        con.row_factory = sqlite3.Row\n    return con\n'),
        (base, 'g.pop("base", None)', 'getattr(g, "_base", None)')],
    "diccionarios en vez de Row": [
        (base, FILA, "        g.base.row_factory = lambda c, f: dict(zip([d[0] for d in c.description], f))\n")],
    "teardown_request": [(base, "teardown_appcontext", "teardown_request")],
    "ruta con url_for": [(lista, "/arreglos/{{ arreglo.id }}", "{{ url_for('ver_arreglo', numero=arreglo.id) }}")],
    "previsión equivocada": [(casos, "| 404 | 404", "| 500 | 404")],
    "tabla escrita de otra manera": [(casos, "| en_curso | en_curso", "|En curso|  «en_curso» |"), (casos, "| 5 | 5", "|7|5|")],
}
INVALIDAS = {
    "sin claves foráneas": [(base, PRAGMA, "")],
    "claves solo en crear-base": [(base, PRAGMA, ""), (base, EJECUTA, '        conexion().execute("PRAGMA foreign_keys = ON")\n' + EJECUTA)],
    "cerrar sin registrar": [(base, "    app.teardown_appcontext(cerrar)\n", "")],
    "cerrar que no cierra": [(base, "        abierta.close()\n", "        pass\n")],
    "una conexión nueva por llamada": [(base, '    if "base" not in g:\n', "    if True:\n")],
    "with, que no cierra": [
        (app, "        filas = base.conexion().execute(", '        import sqlite3\n        with sqlite3.connect(app.config["DATABASE"]) as con:\n'
              '            con.row_factory = sqlite3.Row\n        filas = con.execute(')],
    "una conexión global": [
        (base, CUERPO, "    global CON\n    if CON is None:\n        CON = sqlite3.connect(current_app.config[\"DATABASE\"])\n"
                       "        CON.row_factory = sqlite3.Row\n        CON.execute(\"PRAGMA foreign_keys = ON\")\n    return CON\n"),
        (base, "def conexion", "CON = None\n\n\ndef conexion")],
    "ruta fija": [(base, 'current_app.config["DATABASE"]', '"arreglos.db"')],
    "sin orden": [(app, ORDEN, "")],
    "orden por número": [(app, ORDEN, "ORDER BY id DESC")],
    "orden sin desempate": [(app, ORDEN, "ORDER BY creado_en DESC")],
    "orden al revés": [(app, ORDEN, "ORDER BY creado_en, id")],
    "número pegado en la consulta": [(app, '" WHERE id = ?"', 'f" WHERE id = {numero}"'), (app, "            (numero,),\n", "")],
    "200 cuando no está": [(app, RAISE404, "")],
    "sin aviso": [(lista, AVISO, "")],
    "el aviso siempre": [(lista, AVISO, ""), (lista, "      <table>", "      <p>No hay arreglos.</p>\n      <table>")],
    "borra antes de crear": [(esquema, PRIMERA, BORRAR + PRIMERA)],
    "borra solo sesiones": [(esquema, PRIMERA, "DROP TABLE IF EXISTS sesiones;\n" + PRIMERA)],
    "vacía la tabla": [(base, '    click.echo("Listo.")', '    conexion().execute("DELETE FROM arreglos")\n    conexion().commit()\n    click.echo("Listo.")')],
    "se fija en el archivo": [(base, "    with current_app", '    import os\n    if os.path.exists(current_app.config["DATABASE"]):\n        return\n    with current_app')],
    "carga ejemplos": [(base, '    click.echo("Listo.")', '    conexion().execute("INSERT INTO personas (usuario, nombre, rol) VALUES (\'x\', \'x\', \'vive\')")\n    conexion().commit()')],
    "sigue leyendo la lista": [(app, "import base\n", "import base\nfrom datos import ARREGLOS\n"), (app, "arreglos=filas", "arreglos=ARREGLOS")],
    "lee una vez, al arrancar": [
        (app, '    @app.get("/arreglos")\n', '    with app.app_context():\n        try:\n            guardadas = [dict(f) for f in base.conexion().execute("SELECT * FROM arreglos ORDER BY creado_en DESC, id DESC")]\n'
              '        except Exception:\n            guardadas = []\n\n    @app.get("/arreglos")\n'),
        (app, "arreglos=filas", "arreglos=guardadas")],
    "falta una columna": [(app, "SELECT id, titulo, detalle, sector, estado", "SELECT id, titulo, detalle, estado")],
    "sin row_factory": [(base, FILA, "")],
    "|safe en la lista": [(lista, "{{ arreglo.titulo }}", "{{ arreglo.titulo|safe }}")],
    "modo debug": [(app, "    return app\n", "    app.debug = True\n    return app\n")],
    "no devuelve app": [(app, "\n    return app\n", "\n")],
    "error de sintaxis": [(base, "def conexion():", "def conexion()")],
    "todas las interfaces": [(app, "    return app\n", '    return app\n\n\nif __name__ == "__main__":\n    create_app().run(host="0.0.0.0")\n')],
    "observado que no llegó": [(casos, "| 404 | 404", "| 404 | 200")],
    "3a y 3b al revés": [(casos, "| en_curso | en_curso", "| en_curso | cerrado")],
    "previsto vacío": [(casos, "| 200 | 200", "| | 200")],
    "falta un caso": [(casos, "| 5 | 5", "| | ")],
}


def probar_variante(nombre, cambios, sale):
    """Devuelve la línea del informe, o el motivo por el que la variante no salió como debía."""
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = Path(tmp) / "trabajo"
        shutil.copytree(TRABAJO, carpeta, ignore=shutil.ignore_patterns(".venv", "*.db"))
        for archivo, antes, despues in cambios:
            ruta = carpeta / archivo
            texto = ruta.read_text(encoding="utf-8")
            if antes not in texto:
                return None, f"«{nombre}» no cambia nada en {archivo}"
            ruta.write_text(texto.replace(antes, despues, 1), encoding="utf-8")
        salida = correr(carpeta, AQUI / "laboratorio.py", "revisar")
        if (carpeta / "arreglos.db").exists():
            return None, f"«{nombre}»: la revisión tocó arreglos.db"
    if salida.returncode != sale or "Traceback" in salida.stdout:
        return None, f"«{nombre}»: salió con {salida.returncode}\n{salida.stdout}"
    motivo = [renglon for renglon in salida.stdout.splitlines() if renglon.startswith("falta")]
    return " | ".join(["rechaza" if sale else "acepta ", nombre, *motivo[:1]]), None


def variantes():
    """Cada una corre en su propia carpeta: se prueban varias a la vez."""
    todas = [(*caso, 0) for caso in VALIDAS.items()] + [(*caso, 1) for caso in INVALIDAS.items()]
    with ThreadPoolExecutor(os.cpu_count() or 2) as varias:
        resultados = list(varias.map(lambda caso: probar_variante(*caso), todas))
    for linea, _ in resultados:
        if linea:
            print(linea)
    problemas = [problema for _, problema in resultados if problema]
    if problemas:
        falla("\n".join(problemas))
    print(f"{len(VALIDAS)} válidas y {len(INVALIDAS)} inválidas")


# --- El servidor de la práctica

class Servidor:
    """El servidor, con el comando que publica la clase."""

    def __init__(self, carpeta, puerto):
        self.archivo = tempfile.TemporaryFile("w+", encoding="utf-8")
        self.proceso = subprocess.Popen(
            [sys.executable, "-B", "-m", "flask", "--app", "app", "run", "--host", "127.0.0.1", "--port", puerto],
            cwd=carpeta, stdout=self.archivo, stderr=subprocess.STDOUT)
        for _ in range(100):
            if "Press CTRL+C" in self.registro() or self.proceso.poll() is not None:
                break
            time.sleep(0.1)
        if self.proceso.poll() is not None or "Debug mode: off" not in self.registro():
            falla("el servidor no arrancó como se esperaba\n" + self.registro())

    def registro(self):
        # Con os.pread, y no con seek: el servidor escribe desde esa misma posición, y si se mueve pisa lo anterior.
        texto = os.pread(self.archivo.fileno(), os.fstat(self.archivo.fileno()).st_size, 0).decode("utf-8")
        return re.sub(r"\x1b\[[0-9;]*m", "", texto)  # sin los colores

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.proceso.terminate()
        self.proceso.wait()


def pedir(puerto, ruta, metodo="GET"):
    return correr(AQUI, "inicial/pedir.py", metodo, ruta, puerto).stdout


def numeros(html):
    return [int(n) for n in re.findall(r'href="/arreglos/(\d+)"', html)]


def parte(html, etiqueta):
    """De las páginas largas se publica una parte."""
    cabeza = html.split("\n\n")[0]
    dentro = re.search(rf"^ *<{etiqueta}>.*</{etiqueta}>$", html, re.S | re.M)[0]
    return f"{cabeza}\n\n[…]\n{dentro}\n[…]"


def contrastar(archivos, salidas):
    """Cada salida tiene que estar, igual, en cada archivo. Si no, la muestra."""
    mal = False
    for nombre, salida in salidas.items():
        salida = "\n".join(renglon.rstrip() for renglon in salida.strip().splitlines())
        print(f"--- {nombre}\n{salida}")
        for archivo in archivos:
            if salida not in (CLASE / archivo).read_text(encoding="utf-8"):
                mal = True
                print(f"^^^ NO COINCIDE con {archivo}")
    if mal:
        falla("hay salidas publicadas que no son las de esta corrida")


def copia(tmp, nombre, inicial=False):
    carpeta = Path(tmp) / nombre
    shutil.copytree(AQUI / "inicial" if inicial else TRABAJO, carpeta, ignore=shutil.ignore_patterns(".venv", "*.db"))
    return carpeta


def salidas(puerto):
    versiones = f"Python {platform.python_version()}, Flask {version('flask')} y SQLite {sqlite3.sqlite_version}"
    with tempfile.TemporaryDirectory() as tmp:
        with Servidor(copia(tmp, "inicial", inicial=True), puerto):
            de_lista = pedir(puerto, "/arreglos")
        # El recorrido de la práctica, con la solución y el esquema como viene.
        carpeta = copia(tmp, "practica")
        shutil.copy(AQUI / "inicial/esquema.sql", carpeta)
        primera = comando(carpeta).stdout
        miradas = correr(carpeta, "conexiones.py").stdout
        with Servidor(carpeta, puerto):
            vacia = pedir(puerto, "/arreglos")
            carga = correr(carpeta, "cargar.py").stdout
            llena = pedir(puerto, "/arreglos")
            segunda = comando(carpeta)
            exigir(segunda.returncode != 0 and numeros(pedir(puerto, "/arreglos")) == [13, 12, 9, 15, 7],
                   "con el esquema como viene, la segunda vez falla y quedan las cinco filas")
            (carpeta / "esquema.sql").write_text(sin_borrar((AQUI / "inicial/esquema.sql").read_text(encoding="utf-8")), encoding="utf-8")
            tercera = comando(carpeta)
            exigir(tercera.stdout == primera and tercera.returncode == 0 and len(numeros(pedir(puerto, "/arreglos"))) == 5,
                   "con IF NOT EXISTS, contesta igual que la primera y quedan las cinco filas")
            falta = pedir(puerto, "/arreglos/99")
            antes = parte(pedir(puerto, "/arreglos/9"), "dl")
            otro = subprocess.Popen([sys.executable, "-B", "cambiar.py", "9", "cerrado"], cwd=carpeta, text=True, encoding="utf-8",
                                    stdin=subprocess.PIPE, stdout=subprocess.PIPE, env={**os.environ, "PYTHONUNBUFFERED": "1", "PYTHONIOENCODING": "utf-8"})
            cambio = otro.stdout.readline()
            sin_confirmar = parte(pedir(puerto, "/arreglos/9"), "dl")
            # Se lee del mismo archivo que readline: communicate() perdería lo que ya quedó en su búfer.
            otro.stdin.write("\n")
            otro.stdin.close()
            cambio += otro.stdout.read().replace("commit: ", "commit:\n")
            otro.wait(timeout=30)
            confirmado = parte(pedir(puerto, "/arreglos/9"), "dl")
            repetido = correr(carpeta, "cargar.py")
        with Servidor(carpeta, puerto):
            despues = pedir(puerto, "/arreglos")
            exigir(len(numeros(despues)) == 5 and parte(pedir(puerto, "/arreglos/9"), "dl") == confirmado,
                   "después de reiniciar siguen las cinco filas y el 9 está cerrado")
        exigir(antes == sin_confirmar != confirmado, "sin confirmar no se ve; confirmado, sí")
        exigir(repetido.returncode == 1 and "Ya estaban" in repetido.stdout, "cargar.py no carga dos veces")
        exigir(numeros(llena) == [13, 12, 9, 15, 7], "la lista sale en el orden pedido")
        quitar = lambda html: "\n".join(r for r in html.splitlines() if r.strip())
        exigir(quitar(llena) == quitar(de_lista), "la página de la base es igual a la de la lista")
        # Sin tablas.
        nada = copia(tmp, "nada")
        with Servidor(nada, puerto) as servidor:
            sin_tablas = pedir(puerto, "/arreglos").split("\n\n")[0]
            error = [r for r in servidor.registro().splitlines() if r.startswith("sqlite3.")][-1]
        exigir((nada / "arreglos.db").stat().st_size == 0, "abrir la página sin tablas deja un archivo de 0 bytes")
        exigir(comando(nada).returncode == 0 and contar(nada / "arreglos.db") == 0, "y crear-base lo completa")
    contrastar(["practica.md", "practica.en.md"], {
        "crear-base": primera, "conexiones": miradas, "vacía": parte(vacia, "tbody"), "cargar": carga,
        "llena": parte(llena, "tbody"), "segunda vez": segunda.stdout.strip().splitlines()[-1], "99": falta,
        "sin confirmar": sin_confirmar, "cambiar": cambio, "confirmado": confirmado,
        "sin tablas": sin_tablas, "error sin tablas": error})
    contrastar(["solucion-practica.md"], {"versiones": versiones})
    contrastar(["solucion-practica.en.md"], {"versiones": versiones.replace(" y ", " and ")})


# --- Lo que afirman los textos

def aplicacion(tmp, plantillas, ruta):
    from flask import Flask
    (Path(tmp) / "templates").mkdir(exist_ok=True)
    for nombre, texto in plantillas.items():
        (Path(tmp) / f"templates/{nombre}.html").write_text(texto, encoding="utf-8")
    nueva = Flask("prueba", root_path=tmp)
    nueva.config["DATABASE"] = str(ruta)
    return nueva


def ver(app, ruta, codigo, *partes):
    respuesta = app.test_client().get(ruta)
    texto = respuesta.get_data(as_text=True)
    if respuesta.status_code != codigo or any(p not in texto for p in partes):
        falla(f"GET {ruta}: {respuesta.status_code}\n{texto}")
    print("bien GET", ruta, codigo, *partes)
    return texto


def sql(ruta, *ordenes):
    con = sqlite3.connect(ruta)
    try:
        with con:
            for orden in ordenes:
                con.execute(orden)
    finally:
        con.close()


def lecturas():
    """El coro, el museo y lo que dicen las lecturas de SQLite y de las plantillas."""
    import flask
    for final in (".md", ".en.md"):
        with tempfile.TemporaryDirectory() as tmp:
            ruta = Path(tmp) / "coro.db"
            (Path(tmp) / "templates").mkdir()
            (Path(tmp) / "templates/partituras.html").write_text(bloques("lectura-2" + final, "html")[0], encoding="utf-8")
            (Path(tmp) / "templates/pieza.html").write_text("[{{ pieza.nombre }}]", encoding="utf-8")
            dado = bloques("lectura-1" + final, "python")[0]
            consulta, museo = bloques("lectura-2" + final, "python")
            for hueco in ("?", "numero,", "fila is None"):
                museo = museo.replace("…", hueco, 1)
            espacio = {"__name__": "coro", "abort": flask.abort}
            (Path(tmp) / "coro.py").write_text(dado, encoding="utf-8")
            exec(compile(dado.replace("Flask(__name__)", f"Flask(__name__, root_path={tmp!r})"), "coro.py", "exec"), espacio)
            exec(consulta + "\n\n" + museo, espacio)
            coro = espacio["app"]
            coro.logger.disabled = True
            ver(coro, "/partituras", 500)
            exigir(ruta.stat().st_size == 0, "connect dejó un archivo vacío, y el 500 llegó con la consulta")
            sql(ruta, "CREATE TABLE partituras (id INTEGER PRIMARY KEY, titulo TEXT, agregada_en TEXT)",
                "CREATE TABLE piezas (id INTEGER PRIMARY KEY, nombre TEXT, sala TEXT)")
            aviso = re.search(r"{% else %}\s*<li>(.*?)</li>", bloques("lectura-2" + final, "html")[0])[1]
            ver(coro, "/partituras", 200, aviso)
            sql(ruta, "INSERT INTO partituras VALUES (1, 'uno', '2027-01-05'), (2, 'dos', '2027-01-09'), (3, 'tres', '2027-01-09')",
                "INSERT INTO piezas VALUES (4, 'Mate', 'Sala 1')")
            texto = ver(coro, "/partituras", 200, "tres")
            exigir(texto.index("tres") < texto.index("dos") < texto.index("uno") and aviso not in texto, "orden con desempate, sin aviso")
            ver(coro, "/piezas/4", 200, "[Mate]")
            ver(coro, "/piezas/5", 404)
            with coro.app_context():
                una = espacio["conexion"]()
                exigir(espacio["conexion"]() is una, "una conexión por pedido")
            try:
                una.execute("SELECT 1")
                falla("la conexión quedó abierta")
            except sqlite3.ProgrammingError:
                print("bien se cierra al terminar")


def afirmaciones():
    """Los chequeos, el error plantado y la solución: lo que se puede comprobar con SQLite."""
    from flask import render_template_string
    with tempfile.TemporaryDirectory() as tmp:
        ruta = Path(tmp) / "a.db"
        con = sqlite3.connect(ruta)
        exigir(ruta.stat().st_size == 0, "connect crea el archivo, vacío, sin avisar")
        con.execute("CREATE TABLE puestos (id INTEGER PRIMARY KEY, nombre TEXT, rubro TEXT, telefono TEXT, nota TEXT)")
        con.executemany("INSERT INTO puestos (nombre) VALUES (?)", [("Zapallos",), ("Miel",), ("Ajo",)])
        antes = [f[0] for f in con.execute("SELECT id, nombre FROM puestos")]
        con.execute("CREATE INDEX por_nombre ON puestos (nombre)")
        ahora = [f[0] for f in con.execute("SELECT id, nombre FROM puestos")]
        exigir((antes, ahora) == ([1, 2, 3], [3, 2, 1]), "un índice cambia el orden de una consulta sin ORDER BY")
        con.execute("CREATE TABLE IF NOT EXISTS puestos (id INTEGER PRIMARY KEY, nombre TEXT, turno TEXT)")
        exigir("turno" not in [f[1] for f in con.execute("PRAGMA table_info(puestos)")], "IF NOT EXISTS no agrega la columna")
        con.commit()
        con.execute("INSERT INTO puestos (nombre) VALUES ('Sin confirmar')")
        con.close()
        exigir(contar(ruta, "puestos") == 3, "cerrar sin confirmar descarta el cambio")
        nueva = aplicacion(tmp, {}, ruta)
        with nueva.app_context():
            exigir(render_template_string("[{{ r.titulo }}]", r=None) == "[]", "None en la plantilla escribe nada")
            exigir(render_template_string("[{{ r.titulo }}]", r=(1, "x")) == "[]", "una tupla no se lee por nombre")
        # Los DROP de la parte 4, con las claves activadas.
        for orden, borra in (("sesiones arreglos personas", True), ("personas sesiones arreglos", False)):
            carpeta = copia(tmp, "drop-" + str(borra))
            exigir(comando(carpeta).returncode == 0 and correr(carpeta, "cargar.py").returncode == 0, "base cargada")
            crear = (AQUI / "inicial/esquema.sql").read_text(encoding="utf-8")
            (carpeta / "esquema.sql").write_text("".join(f"DROP TABLE IF EXISTS {t};\n" for t in orden.split()) + crear, encoding="utf-8")
            salida = comando(carpeta)
            print(salida.stdout.strip().splitlines()[-1])
            exigir((salida.returncode == 0, contar(carpeta / "arreglos.db")) == ((True, 0) if borra else (False, 5)),
                   f"DROP en el orden {orden}: borra = {borra}")
        # El orden por número y sin orden, como lo cuenta la solución.
        for cambio, esperado in ((("ORDER BY creado_en DESC, id DESC", ""), [7, 9, 12, 13, 15]),
                                 (("ORDER BY creado_en DESC, id DESC", "ORDER BY id DESC"), [15, 13, 12, 9, 7])):
            carpeta = copia(tmp, "orden-" + str(esperado[0]))
            texto = (carpeta / "app.py").read_text(encoding="utf-8")
            (carpeta / "app.py").write_text(texto.replace(*cambio), encoding="utf-8")
            comando(carpeta), correr(carpeta, "cargar.py")
            html = correr(carpeta, "-c", "from app import create_app; print(create_app().test_client().get('/arreglos').text)").stdout
            exigir(numeros(html) == esperado, f"{cambio[1] or 'sin ORDER BY'}: {esperado}")


def caso():
    """La ludoteca, como está y corregida, en los dos idiomas."""
    from flask import abort, current_app, g, render_template
    plantillas = {"prestamos": "{% for p in prestamos %}{{ p.id }};{% endfor %}", "prestamo": "[{{ prestamo.salio_en }}]"}
    for final in (".md", ".en.md"):
        esquema_dado = [b for b in bloques("practica" + final, "sql") if "prestamos" in b][0]
        dado = [b for b in bloques("practica" + final, "python") if "prestamos" in b][0]
        corregido = [b for b in bloques("solucion-practica" + final, "python") if "prestamos" in b][0]
        linea = [b for b in bloques("solucion-practica" + final, "sql") if "prestamos" in b][0].strip()
        esquema_bien = esquema_dado.replace("DROP TABLE IF EXISTS prestamos;\nCREATE TABLE prestamos (", linea)
        for codigo, tablas, bien in ((dado, esquema_dado, False), (corregido, esquema_bien, True)):
            with tempfile.TemporaryDirectory() as tmp:
                ruta = Path(tmp) / "ludoteca.db"
                ludoteca = aplicacion(tmp, plantillas, ruta)
                espacio = {"app": ludoteca, "abort": abort, "render_template": render_template,
                           "current_app": current_app, "g": g, "sqlite3": sqlite3}
                exec(codigo, espacio)
                ludoteca.teardown_appcontext(lambda _: g.pop("base").close() if "base" in g else None)

                def crear():
                    with ludoteca.app_context():
                        espacio["conexion"]().executescript(tablas)

                crear()
                sql(ruta, "INSERT INTO juegos VALUES (1, 'Dominó')",
                    "INSERT INTO prestamos VALUES (1, 1, '2027-04-05'), (2, 1, '2027-04-06')")
                ver(ludoteca, "/prestamos", 200, "2;1;" if bien else "1;2;")
                sql(ruta, "INSERT INTO prestamos VALUES (3, 1, '2027-04-07')")
                ver(ludoteca, "/prestamos", 200, "3;")
                ver(ludoteca, "/prestamos/2", 200, "[2027-04-06]")
                ver(ludoteca, "/prestamos/80", 404 if bien else 200, "" if bien else "[]")
                with ludoteca.app_context():
                    con = espacio["conexion"]()
                    try:
                        con.execute("INSERT INTO prestamos VALUES (9, 999, '2027-04-08')")
                        entro = True
                    except sqlite3.IntegrityError:
                        entro = False
                    con.rollback()
                exigir(entro is not bien, f"juego 999: entró = {entro}")
                crear()
                exigir((contar(ruta, "juegos"), contar(ruta, "prestamos")) == ((1, 3) if bien else (1, 0)),
                       f"otra vez el esquema: préstamos = {contar(ruta, 'prestamos')}")


def preguntas():
    """El programa del club de ajedrez, de la última pregunta."""
    import flask
    for final in ("json", "en.json"):
        datos = json.loads((CLASE / f"autoevaluacion.{final}").read_text(encoding="utf-8"))["preguntas"]
        abierta = datos["final-5"] if final == "en.json" else datos[-1]
        codigo = re.search(r"```python\n(.*?)```", abierta["enunciado"], re.S)[1]
        with tempfile.TemporaryDirectory() as tmp:
            ruta = Path(tmp) / "ajedrez.db"
            sql(ruta, "CREATE TABLE partidas (id INTEGER PRIMARY KEY, blancas TEXT)",
                "WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 30) INSERT INTO partidas SELECT i, 'B' || i FROM n")
            (Path(tmp) / "templates").mkdir()
            (Path(tmp) / "templates/partidas.html").write_text("{% for p in partidas %}<{{ p.id }}>{% endfor %}", encoding="utf-8")
            (Path(tmp) / "templates/partida.html").write_text("{{ partida.blancas }}", encoding="utf-8")
            espacio = {"__name__": "ajedrez", "sqlite3": sqlite3, "abort": flask.abort, "render_template": flask.render_template,
                       "Flask": lambda nombre: flask.Flask(nombre, root_path=tmp), "g": flask.g, "current_app": flask.current_app}
            exec(bloques("solucion-practica.md", "python")[0].split("@click")[0].replace("import click\n", ""), espacio)
            exec(codigo, espacio)
            ajedrez = espacio["create_app"]({"DATABASE": str(ruta)})
            sql(ruta, "INSERT INTO partidas VALUES (31, 'B31')")
            exigir("<31>" not in ver(ajedrez, "/partidas", 200, "<30>"), "la lista no muestra la 31")
            ver(ajedrez, "/partidas/31", 200, "B31")
            ver(espacio["create_app"]({"DATABASE": str(ruta)}), "/partidas", 200, "<31>")


def navegador(puerto):
    """Abre la lista en Chrome, sin ventana, con WebDriver: vacía, llena y después de un cambio."""
    carpeta = os.environ.get("CHROMEWEBDRIVER")
    driver = shutil.which("chromedriver", path=carpeta) or shutil.which("chromedriver")
    if not driver:
        print("Sin chromedriver: esta parte no se probó.")
        return
    puerto_driver = str(int(puerto) + 1)
    direccion = f"http://127.0.0.1:{puerto_driver}"

    def orden(metodo, ruta, datos=None):
        cuerpo = None if datos is None else json.dumps(datos).encode()
        pedido = urllib.request.Request(direccion + ruta, cuerpo, {"Content-Type": "application/json"}, method=metodo)
        with urllib.request.urlopen(pedido, timeout=30) as respuesta:
            return json.load(respuesta)["value"]

    proceso = subprocess.Popen([driver, f"--port={puerto_driver}"], stdout=subprocess.DEVNULL)
    try:
        for _ in range(100):
            try:
                if orden("GET", "/status")["ready"]:
                    break
            except OSError:
                time.sleep(0.1)
        opciones = {"args": ["--headless=new", "--no-sandbox"]}
        sesion = orden("POST", "/session", {"capabilities": {"alwaysMatch": {"goog:chromeOptions": opciones}}})
        print("Chrome", sesion["capabilities"]["browserVersion"])
        ruta_sesion = f"/session/{sesion['sessionId']}"

        def filas():
            return orden("POST", ruta_sesion + "/execute/sync", {"args": [], "script":
                         "return [...document.querySelectorAll('tbody tr')].map(f => f.innerText)"})

        with tempfile.TemporaryDirectory() as tmp:
            lugar = copia(tmp, "navegador")
            comando(lugar)
            with Servidor(lugar, puerto):
                orden("POST", ruta_sesion + "/url", {"url": f"http://127.0.0.1:{puerto}/arreglos"})
                vacia = filas()
                exigir(len(vacia) == 1 and "Todavía no hay arreglos" in vacia[0], f"en Chrome, vacía: {vacia}")
                correr(lugar, "cargar.py")
                orden("POST", ruta_sesion + "/refresh", {})
                llena = filas()
                exigir(len(llena) == 5 and "en_curso" in llena[2], f"en Chrome, al recargar: {llena}")
                correr(lugar, "cambiar.py", "9", "cerrado", entrada="\n")
                orden("POST", ruta_sesion + "/refresh", {})
                exigir("cerrado" in filas()[2], "en Chrome, el cambio confirmado aparece al recargar")
        orden("DELETE", ruta_sesion)
    finally:
        proceso.terminate()
        proceso.wait()


if __name__ == "__main__":
    orden_pedida, *resto = sys.argv[1:]
    if orden_pedida == "resolver":
        resolver(TRABAJO, *resto)
    else:
        {"variantes": variantes, "salidas": salidas, "lecturas": lecturas, "caso": caso, "preguntas": preguntas,
         "afirmaciones": afirmaciones, "navegador": navegador}[orden_pedida](*resto)
