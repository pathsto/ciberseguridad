"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Hace la práctica con los comandos de la clase, comprueba lo que afirman los textos y
compara las salidas publicadas con las de esta corrida. Baja paquetes de PyPI.
Uso: python3 mantenimiento.py <carpeta temporal>. Lo llama probar.sh.
"""
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CLASE = AQUI.parents[1] / "clases/13-dependencias"
TMP = Path(sys.argv[1]).resolve()
TRABAJO = TMP / "trabajo"
RAMA = "actualizar-flask"
LIMITE = '    app.config["MAX_CONTENT_LENGTH"] = 500_000\n'
CONFIG = '    app.config["BASE"] = AQUI / "arreglos.db"\n'
PIDEN = {"Flask": "yo", "Werkzeug": "Flask", "Jinja2": "Flask", "MarkupSafe": "Flask, Jinja2, Werkzeug",
         "itsdangerous": "Flask", "click": "Flask", "blinker": "Flask"}
SALIDAS = {}
ORDENES = set()
MAL = []


def exigir(condicion, texto):
    print("bien " if condicion else "FALLA", texto, flush=True)
    if not condicion:
        MAL.append(texto)


def correr(*orden, carpeta=TRABAJO, entorno=None, espera=0):
    """Corre una orden. `espera` es el código de salida previsto; None acepta cualquiera."""
    limpio = {k: v for k, v in os.environ.items() if not k.startswith(("PIP_", "GIT_"))}
    limpio.update(PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1", PIP_DISABLE_PIP_VERSION_CHECK="1",
                  LC_ALL="C.UTF-8", NO_COLOR="1", COLUMNS="200", **(entorno or {}))
    hecho = subprocess.run([str(parte) for parte in orden], cwd=carpeta, env=limpio, encoding="utf-8", errors="replace",
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if espera is not None and hecho.returncode != espera:
        print(hecho.stdout)
        raise SystemExit(f"FALLA: {' '.join(map(str, orden))} salió con {hecho.returncode}, no con {espera}")
    return hecho.stdout


def paso(clave, *orden, **opciones):
    """Corre una orden de la práctica, la muestra y guarda lo que contestó."""
    SALIDAS[clave] = correr(*orden, **opciones)
    print(f"--- {clave}: {' '.join(Path(str(o)).name if str(o).startswith(str(TMP)) else str(o) for o in orden)}\n{SALIDAS[clave]}", flush=True)
    return SALIDAS[clave]


def entorno(nombre, carpeta=TRABAJO):
    correr(sys.executable, "-m", "venv", nombre, carpeta=carpeta)
    return Path(carpeta) / nombre / "bin/python"


def cambiar(ruta, *pares):
    texto = ruta.read_text(encoding="utf-8")
    for viejo, nuevo in pares:
        if texto.count(viejo) != 1:
            raise SystemExit(f"FALLA: {ruta.name}: «{viejo}» aparece {texto.count(viejo)} veces")
        texto = texto.replace(viejo, nuevo)
    ruta.write_text(texto, encoding="utf-8")


def escribir_tabla(carpeta, piden=PIDEN):
    tabla = carpeta / "paquetes.txt"
    tabla.write_text(tabla.read_text(encoding="utf-8") + "".join(f"{p} | {q} | algo\n" for p, q in piden.items()), encoding="utf-8")


def orden(clave, texto, python=None, **opciones):
    """Corre una orden escrita como en la práctica, con el Python del entorno que toca."""
    ORDENES.add(texto)
    partes = shlex.split(texto)
    return paso(clave, *([python] if partes[0] == "python" else partes[:1]), *partes[1:], **opciones)


def practica():
    v1 = entorno("venv-1")
    orden("instalar-1", "python -m pip install -r requirements.txt", v1)
    orden("lista-1", "python -m pip list", v1)
    nuevas = dict(re.findall(r"^(\S+) +(\d\S+)$", SALIDAS["lista-1"], re.M))
    for linea in (TRABAJO / "en-uso.txt").read_text(encoding="utf-8").replace("Werkzeug==3.1.8", "Werkzeug==3.1.9").split():
        nombre, version = linea.split("==")
        if nuevas.get(nombre) != version:  # salió una versión nueva: lo publicado es de otra fecha
            print(f"aviso  hoy {nombre} es {nuevas.get(nombre)}; la salida publicada dice {version}")
            SALIDAS["lista-1"] = re.sub(rf"^({nombre} +)\S+$", rf"\g<1>{version}", SALIDAS["lista-1"], flags=re.M)
    exigir(len(set(nuevas) - {"Package", "pip"}) == 7, "al pedir Flask se instalan siete paquetes")
    exigir(nuevas["Werkzeug"] != "3.1.8", "Werkzeug no quedó en la versión en uso")
    orden("show-markupsafe", "python -m pip show MarkupSafe", v1)
    orden("show-flask", "python -m pip show Flask", v1)
    escribir_tabla(TRABAJO)
    shutil.copy(TRABAJO / "en-uso.txt", TRABAJO / "requirements.txt")
    orden("bajar", "python -m pip download --only-binary :all: -r requirements.txt -d paquetes", v1)
    paso("ls", "ls", "paquetes")
    orden("hash", "python -m pip hash paquetes/click-8.5.1-py3-none-any.whl", v1)
    orden("huellas", "python huellas.py paquetes", v1)
    paso("lista-fija", "cat", "requirements.txt")
    with urllib.request.urlopen("https://pypi.org/pypi/click/8.5.1/json", timeout=30) as respuesta:
        publicados = json.load(respuesta)
    exigir(any(u["digests"]["sha256"] in SALIDAS["hash"] for u in publicados["urls"]), "el hash de click está en la página de PyPI")
    orden("add-1", "git add requirements.txt paquetes.txt")
    orden("staged-1", "git diff --staged")
    orden("commit-1", 'git commit -m "Fijar las siete versiones con sus hashes"')
    v2 = entorno("venv-2")
    orden("instalar-2", "python -m pip install --no-index --find-links paquetes -r requirements.txt", v2)
    exigir(orden("freeze-2", "python -m pip freeze", v2) == (TRABAJO / "en-uso.txt").read_text(encoding="utf-8"), "venv-2 tiene lo que dice en-uso.txt")
    orden("pruebas-2", "python -m unittest", v2)
    orden("mirar-2", "python mirar.py", v2)

    # Quitar un hash
    lista = (TRABAJO / "requirements.txt").read_text(encoding="utf-8")
    sin_uno = re.sub(r"(MarkupSafe==3\.0\.4) \\\n    --hash=\S+", r"\1", lista)
    exigir(sin_uno != lista, "se quitó el hash de MarkupSafe")
    (TRABAJO / "sin-uno.txt").write_text(sin_uno, encoding="utf-8")
    bajar = ("-m", "pip", "download", "--no-index", "--find-links", "paquetes", "-d", "aparte", "-r")
    orden("sin-uno", "python -m pip download --no-index --find-links paquetes -d aparte -r sin-uno.txt", v2, espera=1)
    exigir(not list((TRABAJO / "aparte").glob("*")), "con un hash menos no guardó ningún paquete")
    orden("sin-uno-instalado", "python -m pip install --no-index --find-links paquetes -r sin-uno.txt", v2)
    (TMP / "sin-linea.txt").write_text(re.sub(r"MarkupSafe==3\.0\.4 \\\n    --hash=\S+\n", "", lista), encoding="utf-8")
    paso("sin-linea", v2, *bajar, TMP / "sin-linea.txt", espera=1)
    vacio = entorno("vacio", TMP)
    paso("sin-uno-vacio", vacio, "-m", "pip", "install", "--no-index", "--find-links", TRABAJO / "paquetes", "-r", "sin-uno.txt", espera=1)
    exigir(correr(vacio, "-m", "pip", "freeze").strip() == "", "en un entorno vacío, con un hash menos, no instaló ninguno")

    # Un hash que no coincide, en un entorno que ya tiene los paquetes y en uno que no
    otro = re.sub(r"(click==8\.5\.1 \\\n    --hash=sha256:)\S+", r"\g<1>" + "0" * 64, lista)
    (TMP / "otro.txt").write_text(otro, encoding="utf-8")
    paso("otro-instalado", v2, "-m", "pip", "install", "--no-index", "--find-links", "paquetes", "-r", TMP / "otro.txt")
    paso("otro-vacio", vacio, "-m", "pip", "install", "--no-index", "--find-links", TRABAJO / "paquetes", "-r", TMP / "otro.txt", espera=1)
    (TMP / "windows.txt").write_text(re.search(r"MarkupSafe==.*\n.*\n", lista)[0], encoding="utf-8")
    paso("windows", v2, "-m", "pip", "download", "--platform", "win_amd64", "--python-version", "3.12", "--only-binary", ":all:", "--no-deps",
         "-d", TMP / "win", "-r", TMP / "windows.txt", espera=1)
    paso("otro-python", v2, "-m", "pip", "download", "--no-index", "--find-links", "paquetes", "--python-version", "3.13", "--only-binary", ":all:",
         "-d", TMP / "py", "-r", "requirements.txt", espera=1)

    # Actualizar
    orden("switch", f"git switch -c {RAMA}")
    shutil.copy(TRABAJO / "requirements.txt", TMP / "hashes-viejos.txt")
    cambiar(TMP / "hashes-viejos.txt", ("Flask==3.1.2", "Flask==3.1.3"), ("Werkzeug==3.1.8", "Werkzeug==3.1.9"))
    paso("bajar-hashes-viejos", v2, "-m", "pip", "download", "--only-binary", ":all:", "-r", TMP / "hashes-viejos.txt", "-d", TMP / "nada", espera=1)
    shutil.copy(TRABAJO / "en-uso.txt", TRABAJO / "nuevas.txt")
    cambiar(TRABAJO / "nuevas.txt", ("Flask==3.1.2", "Flask==3.1.3"), ("Werkzeug==3.1.8", "Werkzeug==3.1.9"))
    orden("bajar-nuevos", "python -m pip download --only-binary :all: -r nuevas.txt -d paquetes-nuevos", v2)
    shutil.copy(TRABAJO / "nuevas.txt", TRABAJO / "requirements.txt")
    orden("huellas-nuevas", "python huellas.py paquetes-nuevos", v2)
    orden("diff", "git diff")
    v3 = entorno("venv-3")
    orden("instalar-3", "python -m pip install --no-index --find-links paquetes-nuevos -r requirements.txt", v3)
    orden("pruebas-3", "python -m unittest", v3, espera=1)
    orden("mirar-3", "python mirar.py", v3)
    limite = re.search(r"^```python\n(.*?)^```", (CLASE / "solucion-practica.md").read_text(encoding="utf-8"), re.S | re.M)[1]
    exigir(limite == LIMITE, "la solución publica el renglón que se prueba acá")
    cambiar(TRABAJO / "app.py", (CONFIG, CONFIG + limite))
    orden("pruebas-3-bien", "python -m unittest", v3)
    orden("mirar-3-bien", "python mirar.py", v3)
    paso("pruebas-viejas-con-limite", v2, "-m", "unittest")
    orden("add-2", "git add requirements.txt app.py")
    orden("staged-2", "git diff --staged")
    orden("commit-2", 'git commit -m "Pasar Flask a 3.1.3 y Werkzeug a 3.1.9" -m "…"')
    orden("a-main", "git switch main")
    orden("merge", f"git merge {RAMA}")
    paso("revisar", "bash", AQUI / "check.sh", entorno={"TRABAJO": str(TRABAJO)})
    exigir(correr("git", "status", "--porcelain").strip() == "", "no queda nada suelto en el repositorio")

    # Deshacer el commit no toca el entorno
    copia = TMP / "copia"
    shutil.copytree(TRABAJO, copia, ignore=shutil.ignore_patterns("venv-*", "paquetes*"))
    correr("git", "revert", "--no-edit", "HEAD", carpeta=copia)
    paso("mirar-revert", v3, "mirar.py", carpeta=copia)
    return v2, v3


def lectura_1():
    """El ejemplo de la lectura 1: Jinja2 y lo que trae."""
    carpeta = TMP / "menu"
    carpeta.mkdir()
    python = entorno("venv", carpeta)
    paso("jinja-instalar", python, "-m", "pip", "install", "Jinja2==3.1.6", carpeta=carpeta)
    paso("jinja-lista", python, "-m", "pip", "list", carpeta=carpeta)
    paso("jinja-show", python, "-m", "pip", "show", "Jinja2", "MarkupSafe", carpeta=carpeta)


def teatro():
    """La parte 6: un formulario de 800 kB con las versiones de antes y con las nuevas."""
    carpeta = TMP / "teatro"
    carpeta.mkdir()
    programa = """
import sys
from flask import Flask, request
app = Flask(__name__)
if len(sys.argv) > 1:
    app.config[sys.argv[1]] = 1_000_000
@app.post('/guiones')
def guardar():
    return str(len(request.form['texto']))
c = app.test_client()
def pedir(n):
    r = c.post('/guiones', data={'texto': 'a' * n})
    return r.status_code
print(pedir(300_000), pedir(800_000), pedir(1_200_000))
"""
    (carpeta / "guiones.py").write_text(programa, encoding="utf-8")
    dicho = {}
    for flask, werkzeug, ajustes in (("3.0.3", "3.0.6", [""]), ("3.1.0", "3.1.0", ["", "MAX_FORM_MEMORY_SIZE", "MAX_CONTENT_LENGTH"]),
                                     ("3.1.3", "3.1.9", ["", "MAX_FORM_MEMORY_SIZE"])):
        python = entorno(f"venv-{flask}", carpeta)
        correr(python, "-m", "pip", "install", f"Flask=={flask}", f"Werkzeug=={werkzeug}", carpeta=carpeta)
        for ajuste in ajustes:
            dicho[flask, ajuste] = correr(python, "guiones.py", *([ajuste] if ajuste else []), carpeta=carpeta).strip()
    print("--- teatro:", *dicho.values(), sep="\n")
    exigir([dicho["3.0.3", ""], dicho["3.1.0", ""], dicho["3.1.0", "MAX_FORM_MEMORY_SIZE"], dicho["3.1.0", "MAX_CONTENT_LENGTH"], dicho["3.1.3", ""]]
           == ["200 200 200", "200 413 413", "200 200 413", "200 413 413", "200 200 200"], "los guiones de 300, 800 y 1200 kB, con cada versión")


def afirmaciones(v2, v3):
    """Lo que dicen las preguntas y la solución y no sale en la práctica."""
    programa = """
from app import crear_base, create_app
crear_base('x.db')
c = create_app({'BASE': 'x.db', 'MAX_CONTENT_LENGTH': 200_000}).test_client()
print(c.post('/arreglos', data={'titulo': 'a', 'sector': 'Patio', 'detalle': 'a' * 300_000}).status_code, c.get('/arreglos/' + '9' * 30).status_code)
"""
    carpeta = TMP / "huerta"
    shutil.copytree(AQUI / "inicial", carpeta)
    cambiar(carpeta / "app.py", ("<int:numero>", "<int(max=9223372036854775807):numero>"))
    for python in (v2, v3):
        exigir(correr(python, "-c", programa, carpeta=carpeta).split() == ["413", "404"], "con un límite propio, 300 kB da 413; con un máximo en la ruta, 30 cifras da 404")
    (carpeta / "lista.txt").write_text("Flask==3.1.2\nWerkzeug==3.1.8\nJinja2==3.1.6 --hash=sha256:85ece4451f492d0c13c5dd7c13a64681a86afae63a5f347908daf103ce6d2f67\n", encoding="utf-8")
    vacio = entorno("vacio-2", TMP)
    paso("huerta-lista", vacio, "-m", "pip", "install", "-r", "lista.txt", carpeta=carpeta, espera=1)
    exigir(correr(vacio, "-m", "pip", "freeze").strip() == "", "la lista de la huerta no instala nada")
    # La misma lista con Werkzeug 3.1.9, en un entorno que ya tiene los siete con la 3.1.8.
    cambiar(carpeta / "lista.txt", ("Werkzeug==3.1.8", "Werkzeug==3.1.9"))
    antes = correr(v2, "-m", "pip", "freeze")
    dijo = paso("huerta-de-siempre", v2, "-m", "pip", "install", "-r", "lista.txt", carpeta=carpeta, espera=1)
    exigir("Hashes are required" in dijo and correr(v2, "-m", "pip", "freeze") == antes, "la lista nueva de la huerta tampoco se instala en el entorno de siempre")
    signos = "from jinja2 import Environment as E; print(*(E(**o).from_string('{{ p }}').render(p='<b>') for o in ({}, {'autoescape': True})))"
    exigir(correr(v2, "-c", signos).split() == ["<b>", "&lt;b&gt;"], "Jinja2 reemplaza los signos solo con autoescape=True")
    # Volver a main con el cambio en un commit devuelve la lista.
    leo = TMP / "leo"
    leo.mkdir()
    def git(*partes):
        return correr("git", "-c", "user.name=x", "-c", "user.email=x@example.org", *partes, carpeta=leo)
    git("init", "-q", "-b", "main")
    lista = leo / "requirements.txt"
    for texto, pasos in (("X==1\n", [("add", "."), ("commit", "-qm", "uno"), ("switch", "-qc", "rama")]),
                         ("X==2\n", [("commit", "-qam", "dos"), ("switch", "-q", "main")])):
        lista.write_text(texto, encoding="utf-8")
        for partes in pasos:
            git(*partes)
    exigir(lista.read_text(encoding="utf-8") == "X==1\n", "con el cambio en un commit, main conserva la lista vieja")


def textos():
    """Cada salida publicada está en la corrida, y cada orden de la práctica se corrió."""
    reales = [linea.rstrip() for salida in SALIDAS.values() for linea in salida.splitlines()]
    propias = {"cd trabajo", "python3 laboratorio.py preparar", "python3 laboratorio.py preparar en", "python ../laboratorio.py revisar", "python3 -m venv venv-1", "py -m venv venv-1",
               "source venv-1/bin/activate", "venv-1\\Scripts\\activate"}
    for archivo in sorted(CLASE.glob("*.md")):
        texto = archivo.read_text(encoding="utf-8")
        total = 0
        for bloque in re.findall(r"^```text\n(.*?)^```", texto, re.S | re.M):
            for linea in bloque.splitlines():
                publicada = linea.rstrip()
                if not publicada or publicada == "[…]" or publicada.startswith("$ "):
                    continue
                total += 1
                principio, corte, _ = publicada.partition("[…]")
                if not any(real.startswith(principio.rstrip()) if corte else real == publicada for real in reales):
                    exigir(False, f"{archivo.name}: esta línea no salió en la corrida: {publicada}")
        if total:
            exigir(True, f"{archivo.name}: {total} líneas de salida comparadas")
        if archivo.name.startswith("practica"):
            ordenes = {linea.strip() for bloque in re.findall(r"^ *```sh\n(.*?)^ *```", texto, re.S | re.M) for linea in bloque.splitlines()}
            def sin_mensaje(textos):  # el mensaje del commit cambia con el idioma
                return {re.sub(r'-m "[^"]*"', '-m "…"', texto) for texto in textos}
            faltan = sin_mensaje(ordenes) - sin_mensaje(ORDENES) - propias
            exigir(not faltan, f"{archivo.name}: {len(ordenes)} órdenes, todas corridas {faltan or ''}")


# --- El revisor, con respuestas válidas e inválidas

def armar(nombre, pasos):
    """Una copia del trabajo justo después de fijar, a la que se le aplican los pasos."""
    carpeta = TMP / "variantes" / nombre
    shutil.copytree(TRABAJO, carpeta, ignore=shutil.ignore_patterns("venv-*", "aparte", "__pycache__"))
    fijado = correr("git", "log", "--format=%H", "--reverse", carpeta=carpeta).split()[1]
    correr("git", "reset", "--hard", fijado, carpeta=carpeta)
    correr("git", "branch", "-D", RAMA, carpeta=carpeta)
    correr("git", "reflog", "expire", "--expire=now", "--all", carpeta=carpeta)
    for uno in pasos:
        uno(carpeta)
    return carpeta


def g(*orden):
    return lambda carpeta: correr("git", *orden, carpeta=carpeta)


def commit(texto="cambio"):
    return lambda carpeta: (correr("git", "add", "--all", carpeta=carpeta), correr("git", "commit", "-m", texto, carpeta=carpeta))


def editar(archivo, *pares):
    return lambda carpeta: cambiar(carpeta / archivo, *pares)


def poner(archivo, texto):
    return lambda carpeta: (carpeta / archivo).write_text(texto(carpeta) if callable(texto) else texto, encoding="utf-8")


def lista_nueva(carpeta):
    (carpeta / "requirements.txt").write_text(correr("git", "show", "main:requirements.txt"), encoding="utf-8")


def variantes(python):
    rama, a_main = g("switch", "-c", RAMA), [g("switch", "main"), g("merge", RAMA)]
    limite = editar("app.py", (CONFIG, CONFIG + LIMITE))
    normal = [rama, lista_nueva, limite, commit(), *a_main]
    fijada = correr("git", "show", "main~1:requirements.txt")
    nueva = correr("git", "show", "main:requirements.txt")
    todos = (AQUI.parent / "06-de-la-base-a-la-pagina/inicial/requirements.txt").read_text(encoding="utf-8")
    solo_flask = nueva.replace(re.search(r"Werkzeug==.*\n.*\n", nueva)[0], re.search(r"Werkzeug==.*\n.*\n", fijada)[0])
    sin_hash = re.sub(r"(blinker==1\.9\.0) \\\n    --hash=\S+", r"\1", nueva)
    mal_hash = re.sub(r"(blinker==1\.9\.0 \\\n    --hash=sha256:)\S+", r"\g<1>" + "a" * 64, nueva)
    de_mas = nueva + "colorama==0.4.6 \\\n    --hash=sha256:" + "" + "0" * 64 + "\n"
    prueba_floja = editar("test_arreglos.py", ('"a" * 500_000), 413)', '"a" * 500_000), 422)'))
    antes = '    @app.before_request\n    def tamaño():\n        if (request.content_length or 0) > 500_000:\n            abort(413)\n\n'
    RUTA = '    @app.get("/arreglos")\n'
    entero = ('"/arreglos/<int:numero>"', '"/arreglos/<int(max=9223372036854775807):numero>"')
    piden_mal = {**PIDEN, "MarkupSafe": "Jinja2"}

    def rehacer_tabla(piden, guardar=True):
        def hacer(carpeta):
            encabezado = [l for l in (carpeta / "paquetes.txt").read_text(encoding="utf-8").splitlines(True) if l.startswith("#")]
            (carpeta / "paquetes.txt").write_text("".join(encabezado), encoding="utf-8")
            escribir_tabla(carpeta, piden)
            if guardar:
                commit("tabla")(carpeta)
        return hacer

    validas = {
        "la solución": normal,
        "unión con commit propio y rama borrada": [rama, lista_nueva, limite, commit(), g("switch", "main"), g("merge", "--no-ff", "-m", "unir", RAMA), g("branch", "-d", RAMA)],
        "fast-forward y rama borrada": [*normal, g("branch", "-d", RAMA)],
        "squash": [rama, lista_nueva, limite, commit(), g("switch", "main"), g("merge", "--squash", RAMA), commit()],
        "el límite en un commit anterior": [rama, limite, commit("límite"), lista_nueva, commit(), *a_main],
        "el límite antes, en main": [limite, commit("límite"), rama, lista_nueva, commit(), *a_main],
        "un límite más bajo": [rama, lista_nueva, editar("app.py", (CONFIG, CONFIG + LIMITE.replace("500_000", "64 * 1024"))), commit(), *a_main],
        "before_request con 413": [rama, lista_nueva, editar("app.py", (RUTA, antes + RUTA)), commit(), *a_main],
        "el número largo, en otro commit": [*normal, editar("app.py", entero), commit("404 para números que no entran en la base")],
        "hashes de todos los sistemas": [rama, poner("requirements.txt", todos), limite, commit(), *a_main],
        "--require-hashes y comentarios": [rama, poner("requirements.txt", "--require-hashes\n# fijadas\n" + nueva), limite, commit(), *a_main],
        "un hash por renglón único": [rama, poner("requirements.txt", nueva.replace(" \\\n   ", "")), limite, commit(), *a_main],
        "una prueba más": [rama, lista_nueva, limite, editar("test_arreglos.py", ('if __name__', 'class Otra(unittest.TestCase):\n    def test_nada(self):\n        pass\n\n\nif __name__')), commit(), *a_main],
        "un intento deshecho y otro": [rama, lista_nueva, commit("intento"), g("revert", "--no-edit", "HEAD"), lista_nueva, limite, commit(), *a_main],
        "tabla escrita de otra manera": [*normal, rehacer_tabla({"flask": "nosotros", "WERKZEUG": "flask", "jinja2": "Flask", "markupsafe": "jinja2, werkzeug y flask",
                                                                 "ItsDangerous": "Flask", "Click": "Flask", "blinker==1.9.0": "Flask"})],
    }
    invalidas = {
        "sin el límite": [rama, lista_nueva, commit(), *a_main],
        "sin el límite y con la prueba cambiada": [rama, lista_nueva, prueba_floja, commit(), *a_main],
        "sin el límite y sin la prueba": [rama, lista_nueva, poner("test_arreglos.py", "import unittest\n"), commit(), *a_main],
        "el límite en un commit posterior": [rama, lista_nueva, commit(), limite, commit("límite"), *a_main],
        "un límite que no deja pasar un detalle válido": [rama, lista_nueva, editar("app.py", (CONFIG, CONFIG + LIMITE.replace("500_000", "10_000"))), commit(), *a_main],
        "un límite de más": [rama, lista_nueva, editar("app.py", (CONFIG, CONFIG + LIMITE.replace("500_000", "5_000_000"))), commit(), *a_main],
        "Flask y Werkzeug en dos commits": [rama, limite, poner("requirements.txt", solo_flask), commit(), lista_nueva, commit(), *a_main],
        "solo Flask": [rama, limite, poner("requirements.txt", solo_flask), commit(), *a_main],
        "con un cambio de estilo": [rama, lista_nueva, limite, editar("static/estilos.css", ("45rem", "50rem")), commit(), *a_main],
        "con el arreglo del número largo": [rama, lista_nueva, limite, editar("app.py", entero), commit(), *a_main],
        "sin un hash": [rama, poner("requirements.txt", sin_hash), limite, commit(), *a_main],
        "con un hash que no es": [rama, poner("requirements.txt", mal_hash), limite, commit(), *a_main],
        "con un paquete de más": [rama, poner("requirements.txt", de_mas), limite, commit(), *a_main],
        "directo en main": [lista_nueva, limite, commit()],
        "sin unir": [rama, lista_nueva, limite, commit(), g("switch", "main")],
        "sin guardar": [*normal, editar("app.py", (LIMITE, ""))],
        "los paquetes en Git": [*normal, poner(".gitignore", "venv-*/\n"), commit()],
        "MarkupSafe pedido solo por Jinja2": [*normal, rehacer_tabla(piden_mal)],
        "tabla vacía": [*normal, rehacer_tabla({})],
        "tabla sin para qué": [*normal, lambda c: cambiar(c / "paquetes.txt", ("click | Flask | algo", "click | Flask |")), commit()],
        "la lista en uso, sin hashes": [g("reset", "--hard", "HEAD~1"), lambda c: escribir_tabla(c), poner("requirements.txt", (AQUI / "inicial/en-uso.txt").read_text(encoding="utf-8")), commit(), *normal],
    }

    def una(caso):
        esperado, nombre, pasos = caso
        try:
            carpeta = armar(re.sub(r"\W+", "-", nombre), pasos)
        except SystemExit as error:
            return False, f"{nombre}: no se pudo armar: {error}", ""
        hecho = subprocess.run([python, "-B", AQUI / "laboratorio.py", "revisar"], env={**os.environ, "TRABAJO": str(carpeta)},
                               encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        faltas = [l for l in hecho.stdout.splitlines() if not l.startswith("bien") and l]
        return (hecho.returncode == 0) == esperado and "Traceback" not in hecho.stdout, nombre, "\n      ".join(faltas)

    casos = [(True, n, p) for n, p in validas.items()] + [(False, n, p) for n, p in invalidas.items()]
    with ThreadPoolExecutor(4) as grupo:
        for (esperado, *_), (bien, nombre, faltas) in zip(casos, grupo.map(una, casos)):
            exigir(bien, f"{'acepta' if esperado else 'rechaza'} «{nombre}»\n      {faltas}")


def main():
    v2, v3 = practica()
    # Estas partes no dependen entre sí: corren a la vez y se informan todas.
    with ThreadPoolExecutor(4) as grupo:
        partes = [grupo.submit(lectura_1), grupo.submit(teatro), grupo.submit(afirmaciones, v2, v3), grupo.submit(variantes, v3)]
    for parte in partes:
        try:
            parte.result()
        except (Exception, SystemExit) as error:
            exigir(False, f"una parte se frenó: {error!r}")
    textos()
    if MAL:
        raise SystemExit("FALLA:\n" + "\n".join(MAL))


if __name__ == "__main__":
    main()
