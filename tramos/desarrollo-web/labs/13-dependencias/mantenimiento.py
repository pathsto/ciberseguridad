"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Hace la práctica con los comandos de la clase, comprueba lo que afirman los textos y
compara las salidas publicadas con las de esta corrida. Baja paquetes de PyPI.
Uso: python3 mantenimiento.py <carpeta temporal>. Lo llama probar.sh.
"""
import json
import os
import re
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


def practica():
    v1 = entorno("venv-1")
    paso("instalar-1", v1, "-m", "pip", "install", "-r", "requirements.txt")
    paso("lista-1", v1, "-m", "pip", "list")
    paso("show-markupsafe", v1, "-m", "pip", "show", "MarkupSafe")
    paso("show-flask", v1, "-m", "pip", "show", "Flask")
    escribir_tabla(TRABAJO)
    shutil.copy(TRABAJO / "en-uso.txt", TRABAJO / "requirements.txt")
    paso("bajar", v1, "-m", "pip", "download", "--only-binary", ":all:", "-r", "requirements.txt", "-d", "paquetes")
    paso("ls", "ls", "paquetes")
    paso("hash", v1, "-m", "pip", "hash", next((TRABAJO / "paquetes").glob("click*")).relative_to(TRABAJO))
    paso("huellas", v1, "huellas.py", "paquetes")
    paso("lista-fija", "cat", "requirements.txt")
    paso("status", "git", "status", "--short")
    correr("git", "add", "requirements.txt", "paquetes.txt")
    correr("git", "commit", "-m", "Fijar las siete versiones con sus hashes")
    v2 = entorno("venv-2")
    paso("instalar-2", v2, "-m", "pip", "install", "--no-index", "--find-links", "paquetes", "-r", "requirements.txt")
    paso("freeze-2", v2, "-m", "pip", "freeze")
    paso("pruebas-2", v2, "-m", "unittest")
    paso("mirar-2", v2, "mirar.py")

    # Quitar un hash
    lista = (TRABAJO / "requirements.txt").read_text(encoding="utf-8")
    sin_uno = re.sub(r"(MarkupSafe==3\.0\.4) \\\n    --hash=\S+", r"\1", lista)
    exigir(sin_uno != lista, "se quitó el hash de MarkupSafe")
    (TRABAJO / "sin-uno.txt").write_text(sin_uno, encoding="utf-8")
    bajar = ("-m", "pip", "download", "--no-index", "--find-links", "paquetes", "-d", "aparte", "-r")
    paso("sin-uno", v2, *bajar, "sin-uno.txt", espera=1)
    exigir(not list((TRABAJO / "aparte").glob("*")), "con un hash menos no guardó ningún paquete")
    paso("sin-uno-instalado", v2, "-m", "pip", "install", "--no-index", "--find-links", "paquetes", "-r", "sin-uno.txt", espera=None)
    (TMP / "sin-linea.txt").write_text(re.sub(r"MarkupSafe==3\.0\.4 \\\n    --hash=\S+\n", "", lista), encoding="utf-8")
    paso("sin-linea", v2, *bajar, TMP / "sin-linea.txt", espera=1)
    vacio = entorno("vacio", TMP)
    paso("sin-uno-vacio", vacio, "-m", "pip", "install", "--no-index", "--find-links", TRABAJO / "paquetes", "-r", "sin-uno.txt", espera=1)
    exigir(correr(vacio, "-m", "pip", "freeze").strip() == "", "en un entorno vacío, con un hash menos, no instaló ninguno")

    # Un hash que no coincide, en un entorno que ya tiene los paquetes y en uno que no
    otro = re.sub(r"(click==8\.5\.1 \\\n    --hash=sha256:)\S+", r"\g<1>" + "0" * 64, lista)
    (TMP / "otro.txt").write_text(otro, encoding="utf-8")
    paso("otro-instalado", v2, "-m", "pip", "install", "--no-index", "--find-links", "paquetes", "-r", TMP / "otro.txt", espera=None)
    paso("otro-vacio", vacio, "-m", "pip", "install", "--no-index", "--find-links", TRABAJO / "paquetes", "-r", TMP / "otro.txt", espera=1)
    (TMP / "windows.txt").write_text(re.search(r"MarkupSafe==.*\n.*\n", lista)[0], encoding="utf-8")
    paso("windows", v2, "-m", "pip", "download", "--platform", "win_amd64", "--python-version", "3.12", "--only-binary", ":all:", "--no-deps",
         "-d", TMP / "win", "-r", TMP / "windows.txt", espera=1)
    paso("otro-python", v2, "-m", "pip", "download", "--no-index", "--find-links", "paquetes", "--python-version", "3.13", "--only-binary", ":all:",
         "-d", TMP / "py", "-r", "requirements.txt", espera=1)

    # Actualizar
    paso("switch", "git", "switch", "-c", RAMA)
    cambiar(TRABAJO / "requirements.txt", ("Flask==3.1.2", "Flask==3.1.3"), ("Werkzeug==3.1.8", "Werkzeug==3.1.9"))
    paso("bajar-viejos-hashes", v2, "-m", "pip", "download", "--only-binary", ":all:", "-r", "requirements.txt", "-d", TMP / "nada", espera=1)
    shutil.copy(TRABAJO / "en-uso.txt", TMP / "sin-hashes.txt")
    cambiar(TMP / "sin-hashes.txt", ("Flask==3.1.2", "Flask==3.1.3"), ("Werkzeug==3.1.8", "Werkzeug==3.1.9"))
    shutil.copy(TMP / "sin-hashes.txt", TRABAJO / "requirements.txt")
    paso("bajar-nuevos", v2, "-m", "pip", "download", "--only-binary", ":all:", "-r", "requirements.txt", "-d", "paquetes-nuevos")
    paso("huellas-nuevas", v2, "huellas.py", "paquetes-nuevos")
    v3 = entorno("venv-3")
    paso("instalar-3", v3, "-m", "pip", "install", "--no-index", "--find-links", "paquetes-nuevos", "-r", "requirements.txt")
    paso("diff", "git", "diff", "--stat")
    paso("pruebas-3", v3, "-m", "unittest", espera=1)
    paso("mirar-3", v3, "mirar.py")
    cambiar(TRABAJO / "app.py", (CONFIG, CONFIG + LIMITE))
    paso("pruebas-3-bien", v3, "-m", "unittest")
    paso("mirar-3-bien", v3, "mirar.py")
    paso("pruebas-viejas-con-limite", v2, "-m", "unittest")
    paso("mirar-2-con-limite", v2, "mirar.py")
    correr("git", "add", "requirements.txt", "app.py")
    paso("staged", "git", "diff", "--staged")
    paso("commit", "git", "commit", "-m", "Pasar Flask a 3.1.3 y Werkzeug a 3.1.9", "-m", "Un número muy largo en la dirección da 404 y no 500.")
    correr("git", "switch", "main")
    paso("merge", "git", "merge", RAMA)
    paso("revisar", v3, "../laboratorio.py", "revisar") if False else paso("revisar", "bash", AQUI / "check.sh", entorno={"TRABAJO": str(TRABAJO)})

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
from importlib.metadata import version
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
print(version('flask'), version('werkzeug'), sys.argv[1:], pedir(300_000), pedir(800_000), pedir(1_200_000))
"""
    for flask, werkzeug, ajustes in (("3.0.3", "3.0.6", [""]), ("3.1.0", "3.1.0", ["", "MAX_FORM_MEMORY_SIZE", "MAX_CONTENT_LENGTH"]),
                                     ("3.1.3", "3.1.9", ["", "MAX_FORM_MEMORY_SIZE"])):
        python = entorno(f"venv-{flask}", carpeta)
        correr(python, "-m", "pip", "install", f"Flask=={flask}", f"Werkzeug=={werkzeug}", carpeta=carpeta)
        for ajuste in ajustes:
            paso(f"teatro-{flask}-{ajuste}", python, "-c", programa, *([ajuste] if ajuste else []), carpeta=carpeta)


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
    _, v3 = practica()
    lectura_1()
    teatro()
    variantes(v3)
    if MAL:
        raise SystemExit("FALLA:\n" + "\n".join(MAL))


if __name__ == "__main__":
    main()
