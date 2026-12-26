"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Prueba el código que publican los textos de clases/05-un-servidor-que-arma-la-respuesta,
sin copiarlo acá, y compara las salidas publicadas con las de esta corrida.
Uso, con el Python del entorno: mantenimiento.py <orden> [argumentos]. Lo llama probar.sh.
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CLASE = AQUI.parents[1] / "clases/05-un-servidor-que-arma-la-respuesta"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()

TABLA = """\
GET /arreglos | 200 | 200 | funcion
GET /arreglo | 404 | 404 | flask
GET /arreglos/99 | 404 | 404 | funcion
GET /arreglos/siete | 404 | 404 | flask
POST /arreglos/7 | 405 | 405 | flask
GET /arreglos/12 | 200 | 200 | funcion
/arreglos/12 | texto
/pegado/12 | elemento
"""


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def bloques(archivo, lenguaje):
    texto = (CLASE / archivo).read_text(encoding="utf-8")
    return re.findall(rf"```{lenguaje}\n(.*?)```", texto, re.S)


def resolver(carpeta, archivo="solucion-practica.md"):
    """Pone en `carpeta` la solución publicada."""
    (carpeta / "app.py").write_text(bloques(archivo, "python")[0], encoding="utf-8")
    filas, principal = bloques(archivo, "html")[:2]
    for plantilla, etiqueta, nuevo in (("lista", "tbody", filas), ("detalle", "main", principal)):
        ruta = carpeta / f"templates/{plantilla}.html"
        html, veces = re.subn(rf" *<{etiqueta}>.*</{etiqueta}>\n", lambda _: nuevo,
                              ruta.read_text(encoding="utf-8"), flags=re.S)
        if veces != 1:
            falla(f"no encontré {etiqueta} en {plantilla}.html")
        ruta.write_text(html, encoding="utf-8")
    (carpeta / "pedidos.txt").write_text(TABLA, encoding="utf-8")


def revisar(carpeta):
    return subprocess.run([sys.executable, "-B", AQUI / "laboratorio.py", "revisar"], text=True,
                          env={**os.environ, "TRABAJO": str(carpeta)},
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


BUSCAR = '''        for arreglo in ARREGLOS:
            if arreglo["id"] == numero:
                return render_template("detalle.html", arreglo=arreglo)
        abort(404, description="Ese arreglo no está en la lista.")
'''
RUTA = '    @app.get("/arreglos/<int:numero>")\n'
LISTA = '        return render_template("lista.html", arreglos=ARREGLOS)\n'
FILA4 = "GET /arreglos/siete | 404 | 404 | flask"
app, lista, detalle, tabla = "app.py", "templates/lista.html", "templates/detalle.html", "pedidos.txt"

VALIDAS = {
    "enlace con url_for": [(lista, "/arreglos/{{ arreglo.id }}", "{{ url_for('ver_arreglo', numero=arreglo.id) }}")],
    "enlace relativo": [(lista, "/arreglos/{{ arreglo.id }}", "arreglos/{{ arreglo['id'] }}")],
    "diccionario por id": [
        (app, "def create_app", 'POR_ID = {a["id"]: a for a in ARREGLOS}\n\n\ndef create_app'),
        (app, BUSCAR, '        if numero not in POR_ID:\n            abort(404)\n'
                      '        return render_template("detalle.html", arreglo=POR_ID[numero])\n')],
    "next y sin description": [(app, BUSCAR, '        a = next((a for a in ARREGLOS if a["id"] == numero), None)\n'
                                '        if a is None:\n            abort(404)\n'
                                '        return render_template("detalle.html", arreglo=a)\n')],
    "404 devuelto, sin abort": [(app, '        abort(404, description="Ese arreglo no está en la lista.")',
                                 '        return "<p>No está.</p>", 404')],
    "app.route": [(app, '@app.get("/arreglos")', '@app.route("/arreglos", methods=["GET"])')],
    "estado en palabras": [(detalle, "{{ arreglo.estado }}", "{{ arreglo.estado|replace('_', ' ')|capitalize }}")],
    "orden por número": [(app, "arreglos=ARREGLOS", 'arreglos=sorted(ARREGLOS, key=lambda a: a["id"])')],
    "sin int, comprobado a mano": [
        (app, RUTA, '    @app.get("/arreglos/<numero>")\n'),
        (app, BUSCAR, "        if not numero.isdecimal():\n            abort(404)\n        numero = int(numero)\n" + BUSCAR),
        (tabla, FILA4, FILA4.replace("flask", "funcion"))],
    "previsión equivocada": [(tabla, "GET /arreglo | 404", "GET /arreglo | 500")],
    "tabla escrita de otra manera": [
        (tabla, "GET /arreglos | 200 | 200 | funcion", "get  /arreglos|200|200|  Función |"),
        (tabla, "/arreglos/12 | texto", "/arreglos/12 | «Texto»")],
    "tabla en inglés": [(tabla, "GET /arreglos/99 | 404 | 404 | funcion", "GET /arreglos/99 | 404 | 404 | function"),
                        (tabla, "elemento", "element")],
}
INVALIDAS = {
    "busca por posición": [(app, BUSCAR, '        return render_template("detalle.html", arreglo=ARREGLOS[numero - 1])\n')],
    "|safe en la lista": [(lista, "{{ arreglo.titulo }}", "{{ arreglo.titulo|safe }}")],
    "|safe en el detalle": [(detalle, "{{ arreglo.detalle }}", "{{ arreglo.detalle|safe }}")],
    "arma la lista sumando": [(app, LISTA, '        return "".join(f"<a href=/arreglos/{a[\'id\']}>{a[\'titulo\']}</a>" for a in ARREGLOS)\n')],
    "200 cuando no está": [(app, '        abort(404, description="Ese arreglo no está en la lista.")', '        return "No está"')],
    "nada cuando no está": [(app, '        abort(404, description="Ese arreglo no está en la lista.")\n', "")],
    "compara texto con número": [(app, RUTA, '    @app.get("/arreglos/<numero>")\n')],
    "fila escrita a mano": [(lista, "{{ arreglo.titulo }}", "Luz quemada en el pasillo")],
    "quedó la fila de ejemplo": [(lista, "        </tbody>", '<tr><td><a href="/arreglos/3">Baldosa floja en la entrada</a></td></tr></tbody>')],
    "enlaces iguales": [(lista, "{{ arreglo.id }}", "7")],
    "falta el sector": [(detalle, "{{ arreglo.sector }}", "")],
    "dato mal escrito": [(detalle, "{{ arreglo.detalle }}", "{{ arreglo.detale }}")],
    "for sin endfor": [(lista, "          {% endfor %}\n", "")],
    "acepta POST": [(app, RUTA, RUTA.replace("app.get(", "app.route(").replace('>")', '>", methods=["GET", "POST"])'))],
    "barra al final": [(app, '"/arreglos")', '"/arreglos/")')],
    "no devuelve app": [(app, "\n    return app\n", "\n")],
    "error de sintaxis": [(app, 'def ver_lista():', "def ver_lista()")],
    "modo debug": [(app, "    return app\n", "    app.debug = True\n    return app\n")],
    "app.run con debug": [(app, "    return app\n", '    return app\n\n\nif __name__ == "__main__":\n    create_app().run(debug=True)\n')],
    "todas las interfaces": [(app, "    return app\n", '    return app\n\n\nif __name__ == "__main__":\n    create_app().run(host="0.0.0.0")\n')],
    "observado que no llegó": [(tabla, "| 405 | 405 |", "| 405 | 404 |")],
    "contestó la otra": [(tabla, "GET /arreglos/99 | 404 | 404 | funcion", "GET /arreglos/99 | 404 | 404 | flask")],
    "contestó la otra, siete": [(tabla, FILA4, FILA4.replace("flask", "funcion"))],
    "previsto vacío": [(tabla, "GET /arreglo | 404 |", "GET /arreglo | |")],
    "falta un pedido": [(tabla, "POST /arreglos/7 | 405 | 405 | flask\n", "")],
    "las dos páginas al revés": [(tabla, "elemento", "texto")],
    "la plantilla, como elemento": [(tabla, "/arreglos/12 | texto", "/arreglos/12 | elemento")],
}


def variantes():
    for grupo, sale in ((VALIDAS, 0), (INVALIDAS, 1)):
        for nombre, cambios in grupo.items():
            with tempfile.TemporaryDirectory() as tmp:
                carpeta = Path(tmp) / "trabajo"
                shutil.copytree(TRABAJO, carpeta, ignore=shutil.ignore_patterns(".venv"))
                for archivo, antes, despues in cambios:
                    ruta = carpeta / archivo
                    texto = ruta.read_text(encoding="utf-8")
                    if antes not in texto:
                        falla(f"«{nombre}» no cambia nada en {archivo}")
                    ruta.write_text(texto.replace(antes, despues, 1), encoding="utf-8")
                salida = revisar(carpeta)
            if salida.returncode != sale or "Traceback" in salida.stdout:
                falla(f"«{nombre}»: salió con {salida.returncode}\n{salida.stdout}")
            motivo = [renglon for renglon in salida.stdout.splitlines() if renglon.startswith("falta")]
            print("rechaza" if sale else "acepta ", nombre, *motivo[:1], sep=" | ")


class Servidor:
    """El servidor de la práctica, con el comando que publica la clase."""

    def __init__(self, carpeta, puerto, app="app"):
        self.carpeta, self.puerto = carpeta, puerto
        self.archivo = tempfile.TemporaryFile("w+", encoding="utf-8")
        self.proceso = subprocess.Popen(
            [sys.executable, "-B", "-m", "flask", "--app", app, "run", "--host", "127.0.0.1", "--port", puerto],
            cwd=carpeta, stdout=self.archivo, stderr=subprocess.STDOUT)
        for _ in range(100):
            if "Press CTRL+C" in self.registro() or self.proceso.poll() is not None:
                break
            time.sleep(0.1)
        if self.proceso.poll() is not None:
            falla("el servidor no arrancó\n" + self.registro())

    def registro(self):
        # Con os.pread, y no con seek: el servidor escribe desde esa misma posición, y si se mueve pisa lo anterior.
        texto = os.pread(self.archivo.fileno(), os.fstat(self.archivo.fileno()).st_size, 0).decode("utf-8")
        return re.sub(r"\x1b\[[0-9;]*m", "", texto)  # sin los colores

    def lineas(self):
        """Las líneas de los pedidos, sin la dirección ni la fecha."""
        return re.findall(r'^127\.0\.0\.1 - - \[[^]]+\] (.*)$', self.registro(), re.M)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.proceso.terminate()
        self.proceso.wait()


def pedir(puerto, metodo, ruta):
    return subprocess.run([sys.executable, AQUI / "inicial/pedir.py", metodo, ruta, puerto],
                          stdout=subprocess.PIPE, text=True, encoding="utf-8",
                          env={**os.environ, "PYTHONIOENCODING": "utf-8"}).stdout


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


def salidas(puerto):
    paquetes = subprocess.run([sys.executable, "-m", "pip", "list", "--disable-pip-version-check"],
                              stdout=subprocess.PIPE, text=True, check=True).stdout
    with Servidor(TRABAJO, puerto) as servidor:
        portada = servidor.registro().replace(puerto, "8051")
        pegado7 = pedir(puerto, "GET", "/pegado/7")
        seis = [pedir(puerto, *fila.split(" | ")[0].split()) for fila in TABLA.splitlines()[:6]]
        pegado = pedir(puerto, "GET", "/pegado/12")
        lineas = servidor.lineas()
    for lugar, etiqueta in ((0, "tbody"), (5, "main")):  # de las páginas largas se publica una parte
        cabeza = seis[lugar].split("\n\n")[0]
        parte = re.search(rf"^ *<{etiqueta}>.*</{etiqueta}>$", seis[lugar], re.S | re.M)[0]
        seis[lugar] = f"{cabeza}\n\n[…]\n{parte}\n[…]"
    # Flask no fija el orden de Allow: cambia de una corrida a otra.
    seis[4] = re.sub(r"(?<=Allow: ).*", lambda m: ", ".join(sorted(m[0].split(", "))), seis[4])
    if "Debug mode: off" not in portada or "0.0.0.0" in portada:
        falla(portada)
    contrastar(["practica.md", "practica.en.md"], {
        "paquetes": paquetes, "servidor": portada, "pegado 7": pegado7,
        **{f"pedido {n}": texto for n, texto in enumerate(seis, 1)},
        "pegado 12": pegado, "registro": "\n".join(lineas[1:7])})
    cerrado = pedir(puerto, "GET", "/pegado/7")
    if "->" in cerrado:
        falla("con el servidor cerrado llegó un código")
    print(f"--- servidor cerrado\n{cerrado}")


def cargar(carpeta, archivo, codigo):
    ruta = carpeta / archivo
    ruta.write_text(codigo, encoding="utf-8")
    spec = importlib.util.spec_from_file_location(ruta.stem, ruta)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[ruta.stem] = modulo
    spec.loader.exec_module(modulo)
    return modulo


def ver(app, *pedidos):
    for metodo, ruta, codigo, *partes in pedidos:
        respuesta = app.test_client().open(ruta, method=metodo)
        texto = respuesta.get_data(as_text=True)
        if respuesta.status_code != codigo or any(parte not in texto for parte in partes):
            falla(f"{metodo} {ruta}: {respuesta.status_code}\n{texto}")
        print("bien", metodo, ruta, codigo, *partes)


def lecturas():
    """El ejemplo del club, el hueco del vivero y las afirmaciones de la lectura 3."""
    for final in (".md", ".en.md"):
        with tempfile.TemporaryDirectory() as tmp:
            carpeta = Path(tmp)
            (carpeta / "templates").mkdir()
            ficha, resultado, repetir = bloques("lectura-2" + final, "html")[:3]
            (carpeta / "templates/ficha.html").write_text(ficha, encoding="utf-8")
            modulo = cargar(carpeta, "herramientas.py", bloques("lectura-1" + final, "python")[0])
            app = modulo.app
            cuerpo = app.test_client().get("/herramientas/18").get_data(as_text=True)
            if cuerpo.strip() != resultado.strip():
                falla(f"la ficha publicada no es la que llega:\n{cuerpo}")
            ver(app, ("GET", "/herramientas/18", 200, "Taladro"),
                ("GET", "/herramientas/40", 404, "Esa herramienta no está en la lista."),
                ("GET", "/herramientas/taladro", 404, "The requested URL was not found"),
                ("GET", "/herramientas/-1", 404, "The requested URL was not found"),
                ("GET", "/herramienta/18", 404, "The requested URL was not found"),
                ("POST", "/herramientas/18", 405), ("POST", "/herramientas/40", 405))
            modulo.HERRAMIENTAS.append({"numero": 5, "nombre": "Llave <i>Allen</i>", "lugar": "Cajón"})
            ver(app, ("GET", "/herramientas/5", 200, "<h1>Llave &lt;i&gt;Allen&lt;/i&gt;</h1>"))
            from flask import Flask, render_template_string
            otra = Flask("otra")
            otra.add_url_rule("/nada", "nada", lambda: None)
            otra.add_url_rule("/safe", "safe", lambda: render_template_string("{{ t|safe }}", t="<i>"))
            otra.add_url_rule("/falta", "falta", lambda: render_template_string("[{{ h.lugr }}]", h={}))
            otra.add_url_rule("/entera", "entera", lambda: render_template_string("[{{ h.lugar }}]"))
            otra.add_url_rule("/lista", "lista", lambda: render_template_string(
                repetir, herramientas=modulo.HERRAMIENTAS))
            otra.logger.disabled = True
            ver(otra, ("GET", "/nada", 500), ("GET", "/safe", 200, "<i>"), ("GET", "/falta", 200, "[]"),
                ("GET", "/entera", 500), ("GET", "/lista", 200, "<li>Taladro</li>"))


def caso():
    """Los turnos de la veterinaria: el código dado y el corregido, en los dos idiomas."""
    from flask import Flask, abort, render_template
    for final in (".md", ".en.md"):
        dado = [b for b in bloques("practica" + final, "python") if "TURNOS" in b][0]
        corregido = [b for b in bloques("solucion-practica" + final, "python") if "TURNOS" in b][0]
        for codigo, falta, crudo in ((dado, 200, "<b>martes"), (corregido, 404, "&lt;b&gt;martes")):
            with tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "templates").mkdir()
                for nombre, texto in (("turno", "{{ turno.numero }}"), ("no-esta", "No está"),
                                      ("dia", "" if codigo is dado else "<h1>Turnos del {{ dia }}</h1>")):
                    (Path(tmp) / f"templates/{nombre}.html").write_text(texto, encoding="utf-8")
                app = Flask("turnos", root_path=tmp)
                exec(codigo, {"app": app, "abort": abort, "render_template": render_template,
                              "TURNOS": [{"numero": 7, "dia": "martes"}]})
                ver(app, ("GET", "/turnos/7", 200), ("GET", "/turnos/70", falta), ("GET", "/turnos/martes", 200),
                    ("GET", "/turno/7", 404), ("POST", "/turnos/7", 405), ("GET", "/turnos/<b>martes", 200, crudo),
                    ("GET", "/turnos/<b>martes</b>", 404))


def preguntas():
    """Lo que afirman las explicaciones de la autoevaluación."""
    from flask import Flask, render_template_string
    for final in ("json", "en.json"):
        datos = json.loads((CLASE / f"autoevaluacion.{final}").read_text(encoding="utf-8"))["preguntas"]
        abierta = datos["final-5"] if final == "en.json" else datos[-1]
        codigo = re.search(r"```python\n(.*?)```", abierta["enunciado"], re.S)[1]
        app = Flask("conciertos")
        app.logger.disabled = True
        exec(codigo, {"app": app, "CONCIERTOS": [
            {"id": 5, "titulo": "Cinco", "sala": "A"}, {"id": 8, "titulo": "Ocho", "sala": "A"},
            {"id": 2, "titulo": "Noche de <i>jazz</i>", "sala": "B"}]})
        app.add_url_rule("/tema", "tema", lambda: render_template_string("{{ t }}", t="Rock 'n' &lt;roll>"))
        ver(app, ("GET", "/conciertos/2", 200, "<i>jazz</i>"), ("GET", "/conciertos/8", 500),
            ("GET", "/conciertos/coro", 500), ("GET", "/concierto/2", 404), ("GET", "/conciertos/0", 200, "Cinco"),
            ("GET", "/tema", 200, "&amp;lt;roll&gt;"))


def navegador(puerto):
    """Abre las dos páginas en Chrome, sin ventana, con WebDriver."""
    carpeta = os.environ.get("CHROMEWEBDRIVER")
    driver = shutil.which("chromedriver", path=carpeta) or shutil.which("chromedriver")
    if not driver:
        print("Sin chromedriver: esta parte no se probó.")
        return
    puerto_driver = str(int(puerto) + 1)
    base = f"http://127.0.0.1:{puerto_driver}"

    def orden(metodo, ruta, datos=None):
        cuerpo = None if datos is None else json.dumps(datos).encode()
        pedido = urllib.request.Request(base + ruta, cuerpo, {"Content-Type": "application/json"}, method=metodo)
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
        with Servidor(TRABAJO, puerto) as servidor:
            for ruta, donde, se_ve, elementos in (
                    ("/arreglos", "tbody a", "Cambiar el cartel <b>SALIDA</b> del garaje", 0),
                    ("/arreglos/12", "h1", "Cambiar el cartel <b>SALIDA</b> del garaje", 0),
                    ("/pegado/12", "p", "Cambiar el cartel SALIDA del garaje", 1)):
                orden("POST", ruta_sesion + "/url", {"url": f"http://127.0.0.1:{puerto}{ruta}"})
                visto = orden("POST", ruta_sesion + "/execute/sync", {"args": [donde], "script": """
                    const e = document.querySelector(arguments[0]), b = e.querySelector('b')
                    return [e.innerText, e.querySelectorAll('b').length,
                            getComputedStyle(e).fontWeight, b && getComputedStyle(b).fontWeight]"""})
                print(ruta, visto)
                if visto[:2] != [se_ve, elementos]:
                    falla("el navegador muestra otra cosa")
            print("El registro con Chrome:", *servidor.lineas(), sep="\n")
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
         "navegador": navegador}[orden_pedida](*resto)
