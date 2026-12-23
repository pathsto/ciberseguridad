"""Mantenimiento: corre lo que publica la clase, compara sus salidas, mira la página en
Chrome y en Firefox si están, y prueba el verificador."""
import json
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

lab, tmp = Path(sys.argv[1]), Path(sys.argv[2])
sys.dont_write_bytecode = True
sys.path.insert(0, str(lab))
import navegador  # noqa: E402

clase = lab.parent.parent / "clases" / "07-cabeceras-que-limitan"
inicial = lab / "inicial"
BLOQUE = re.compile(r"^( *)```(python|html|js)\n(.*?)^ *```$", re.M | re.S)
problemas = []


def leer(nombre, sufijo=""):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def bloques(archivo, sufijo=""):
    return [re.sub(rf"^{margen}", "", texto, flags=re.M)
            for margen, _, texto in BLOQUE.findall(leer(archivo, sufijo))]


def bloque(archivo, marca):
    hallados = [b for b in bloques(archivo) if marca in b]
    assert len(hallados) == 1, f"{archivo}: {len(hallados)} bloques con {marca!r}"
    return hallados[0]


def pedir(condicion, texto):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)


def mostrar(titulo, salida):
    print(f"\n--- {titulo}\n{salida}", end="", flush=True)
    for sufijo in ("", ".en"):
        if f"```text\n{salida}```" not in leer("solucion-practica", sufijo):
            problemas.append(f"solucion-practica{sufijo}.md no trae la salida de «{titulo}»")


def correr(carpeta, *args):
    return subprocess.run([sys.executable, "-X", "utf8", *args], cwd=carpeta, text=True,
                          encoding="utf-8", timeout=120, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT).stdout


def cambiar(texto, viejo, nuevo):
    assert texto.count(viejo) == 1, f"{texto.count(viejo)} veces: {viejo!r}"
    return texto.replace(viejo, nuevo)


print(sys.version, "| Flask", version("flask"), "| Werkzeug", version("werkzeug"))
for archivo in ("lectura-1", "lectura-2", "lectura-3", "practica", "solucion-practica"):
    pedir(bloques(archivo) == bloques(archivo, ".en"), f"{archivo}: mismos programas en ES y EN")

# --- Las piezas de la solución ---
S = "solucion-practica"
RECORRIDO = bloque(S, 'ana.get("/no-existe")')
AVISO = bloque(S, "def instalar(app):")
SIN_MARCO = cambiar(AVISO, '    respuesta.headers["Content-Security-Policy-Report-Only"] = POLITICA.format(nonce())\n',
                    next(b for b in bloques(S) if b.startswith('    respuesta.headers["Content-Security-Policy"]')))
FINAL = cambiar(AVISO, "POLITICA = \"script-src 'nonce-{}'; object-src 'none'; base-uri 'none'\"\n",
                bloque(S, "POLITICA = \"script-src 'nonce-{}'; object-src 'none'; base-uri 'none'; frame"))
FINAL = FINAL[:FINAL.index("def agregar")] + bloque(S, "def agregar(respuesta):\n    respuesta.headers[\"Content-Security-Policy\"]") \
    + FINAL[FINAL.index("\n\ndef instalar"):]
TRES = bloque(S, "def test_cada_respuesta_trae_las_tres_cabeceras")
CUARTA = bloque(S, "def test_un_comentario_sale_como_texto")
REPARACION = (inicial / "taller/templates/reparacion.html").read_text("utf-8")
NUEVA = (inicial / "taller/templates/nueva.html").read_text("utf-8")
SCRIPT = (inicial / "taller/static/reparacion.js").read_text("utf-8")
RUTAS = (inicial / "taller/reparaciones.py").read_text("utf-8")

boton = REPARACION[REPARACION.index('<button type="button" id="alternar"'):]
boton = boton[:boton.index("</button>") + len("</button>\n")]
adaptada = cambiar(REPARACION, boton, bloque(S, '<button type="button" id="alternar">'))
etiquetas = bloque(S, "filename='reparacion.js'")
adaptada = cambiar(adaptada, re.sub(r' nonce="\{\{ nonce\(\) \}\}"', "", etiquetas), etiquetas)
arreglada = cambiar(adaptada, "<li>{{ c.nombre }}: {{ c.texto | safe }}</li>", "<li>{{ c.nombre }}: {{ c.texto }}</li>")
pedir(bloque(S, "{% for c in comentarios %}") in arreglada, "la plantilla arreglada es la publicada")
etiqueta = bloque(S, "filename='costo.js'")
nueva = cambiar(NUEVA, re.sub(r' nonce="\{\{ nonce\(\) \}\}"', "", etiqueta), etiqueta)
script = SCRIPT + "\n" + bloque(S, 'getElementById("alternar").addEventListener')
corte = RUTAS.index("@rutas.after_request"), RUTAS.index("def visibles")
rutas = RUTAS[:corte[0]] + RUTAS[corte[1]:]
TEXTOS = [b.strip() for b in bloques("practica") if "document.title +=" in b or b.startswith("<strong>")]
assert len(TEXTOS) == 3, TEXTOS


def armar(nombre, cabeceras=None, pagina=None, pagina_nueva=None, js=None, pruebas=None, reparaciones=None,
          recorrido=True):
    carpeta = tmp / nombre
    shutil.copytree(inicial, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    for ruta, texto in (("taller/cabeceras.py", cabeceras), ("taller/templates/reparacion.html", pagina),
                        ("taller/templates/nueva.html", pagina_nueva), ("taller/static/reparacion.js", js),
                        ("taller/reparaciones.py", reparaciones)):
        if texto:
            (carpeta / ruta).write_text(texto, "utf-8")
    if recorrido:
        archivo = carpeta / "recorrer.py"
        texto = archivo.read_text("utf-8")
        nota = re.search(r"^    # Agregá acá.*\n", texto, re.M)[0]
        archivo.write_text(cambiar(texto, nota, RECORRIDO), "utf-8")
    if pruebas:
        archivo = carpeta / "pruebas" / "test_cabeceras.py"
        archivo.write_text(cambiar(archivo.read_text("utf-8"), "    # Escribí acá tus pruebas.\n",
                                   "\n".join(pruebas)), "utf-8")
    return carpeta


ADAPTADO = {"pagina": adaptada, "pagina_nueva": nueva, "js": script}
ARREGLADO = {**ADAPTADO, "pagina": arreglada, "reparaciones": rutas}


def unittest(carpeta):
    return re.sub(r"^(Ran \d+ tests?) in .*$", r"\1",
                  correr(carpeta, "-m", "unittest", "discover", "-s", "pruebas"), flags=re.M)


def renglones(salida):
    """Los que importan, con el nonce tapado: cambia cada vez."""
    salida = re.sub(r"nonce-[\w-]{22}'", "nonce-…'", salida)
    return "".join(re.findall(r"^(?:FAIL|ERROR|AssertionError|Ran|OK).*\n", salida, re.M))


# --- Las salidas publicadas ---
como_viene = armar("como-viene", recorrido=False)
print("\n--- recorrer.py, como viene\n" + correr(como_viene, "recorrer.py"))
pedir("FAIL: test_el_recorrido" in unittest(como_viene), "sin completar el recorrido, el control falla")
mostrar("antes.txt", correr(armar("antes"), "recorrer.py"))
print("\n--- recorrer.py, en solo aviso\n" + correr(armar("aviso-recorrido", AVISO), "recorrer.py"))
rojo = unittest(armar("rojo", SIN_MARCO, pruebas=[TRES], **ADAPTADO))
print("\n--- rojo.txt entero\n" + rojo)
mostrar("rojo.txt", renglones(rojo))
mostrar("después", correr(armar("despues", FINAL, **ARREGLADO), "recorrer.py"))
fijo = cambiar(FINAL, "secrets.token_urlsafe(16)", '"siempre-el-mismo-texto"')
mostrar("con un nonce fijo", renglones(unittest(armar("fijo", fijo, pruebas=[TRES, CUARTA], **ARREGLADO))))
con_falla = unittest(armar("con-falla", FINAL, pruebas=[TRES, CUARTA], **{**ARREGLADO, "pagina": adaptada}))
print("\n--- la cuarta prueba, antes de sacar safe\n" + renglones(con_falla))
pedir(con_falla.count("FAIL: ") == 1 and "FAIL: test_un_comentario" in con_falla, "la cuarta falla con | safe")
buena = armar("buena", FINAL, pruebas=[TRES, CUARTA], **ARREGLADO)
mostrar("las pruebas, al final", unittest(buena))


# --- En el navegador ---
ESTADO = """
const texto = (id) => (document.getElementById(id) || {}).textContent || "-";
const lista = document.getElementById("comentarios");
const antes = lista.hidden;
document.getElementById("alternar").click();
return [document.title, texto("paso"), texto("quedan"), lista.hidden !== antes ? "anda" : "no anda",
        lista.querySelector("strong") ? "negrita" : "texto"].join(" | ");
"""


def esperar(url):
    for _ in range(100):
        try:
            return urllib.request.urlopen(url, timeout=5).read()
        except OSError:
            time.sleep(0.1)
    raise RuntimeError("no contesta " + url)


def mirar(ventana, carpeta):
    """Entra como Ana, deja los tres comentarios y cuenta qué pasó en cada página."""
    (carpeta / "taller.db").unlink(missing_ok=True)
    taller = subprocess.Popen([sys.executable, "-u", "servir.py"], cwd=carpeta, text=True, encoding="utf-8",
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    otra = subprocess.Popen([sys.executable, "otra_pagina.py"], cwd=carpeta, stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL)
    try:
        clave = next(r.split()[1] for r in taller.stdout if r.split()[:1] == ["ana"])
        esperar("http://127.0.0.1:8018/ingresar")
        esperar("http://127.0.0.1:8019/")
        ventana.abrir("http://127.0.0.1:8018/ingresar", espera=0)
        ventana.escribir("[name=nombre]", "ana")
        ventana.escribir("[name=clave]", clave)
        ventana.apretar("form button:not([type])")
        for texto in TEXTOS:
            ventana.abrir("http://127.0.0.1:8018/reparaciones/1", espera=0)
            ventana.escribir("#texto", texto)
            ventana.apretar("form[action$=comentarios] button")
        ventana.consola()
        ventana.abrir("http://127.0.0.1:8018/reparaciones/1")
        avisos = {"reparación": ventana.consola()}
        visto = {"página": ventana.correr(ESTADO)}
        ventana.consola()
        ventana.abrir("http://127.0.0.1:8018/reparaciones/nueva")
        avisos["nueva"] = ventana.consola()
        visto["costo"] = ventana.correr("return document.getElementById('costo').textContent") or "-"
        ventana.abrir("http://127.0.0.1:8019/")
        avisos["marco"] = ventana.consola()
        adentro = ventana.en_el_marco("return document.body ? document.body.innerText : ''") or ""
        visto["marco"] = "se ve" if "Vidrio partido" in adentro else "no se ve"
        return visto, avisos
    finally:
        for proceso in (taller, otra):
            proceso.terminate()
            proceso.wait(timeout=10)


BIEN = "Paso 1 de 3. | Quedan 500. | anda"
ETAPAS = {
    "como viene": (como_viene, f"Reparación 1 A B | {BIEN} | negrita", "45000", "se ve"),
    "solo aviso": (armar("n-aviso", AVISO), f"Reparación 1 A B | {BIEN} | negrita", "45000", "se ve"),
    "solo aviso, adaptado": (armar("n-adaptado", AVISO, **ADAPTADO), f"Reparación 1 A B | {BIEN} | negrita", "45000", "se ve"),
    "activa sin adaptar": (armar("n-rota", SIN_MARCO), "Reparación 1 | - | - | no anda | negrita", "-", "se ve"),
    "activa": (armar("n-activa", SIN_MARCO, **ADAPTADO), f"Reparación 1 | {BIEN} | negrita", "45000", "se ve"),
    "con frame-ancestors": (armar("n-marco", FINAL, **ADAPTADO), f"Reparación 1 | {BIEN} | negrita", "45000", "no se ve"),
    "con frame-ancestors 'self'": (
        armar("n-self", cambiar(FINAL, "frame-ancestors 'none'", "frame-ancestors 'self'"), **ADAPTADO),
        f"Reparación 1 | {BIEN} | negrita", "45000", "no se ve"),
    "sin la falla": (armar("n-final", FINAL, **ARREGLADO), f"Reparación 1 | {BIEN} | texto", "45000", "no se ve"),
}

HUERTA = '''import json, secrets, sys
from pathlib import Path
from flask import Flask, make_response, render_template
app = Flask(__name__)
leer_avisos = lambda: json.loads(Path("avisos.json").read_text())
leer_pedidos = lambda: json.loads(Path("pedidos.json").read_text())
''' + bloque("practica", "NONCE = secrets") + '\napp.run(host="127.0.0.1", port=8018, debug=False)\n'


def mirar_huerta(ventana):
    carpeta = tmp / f"huerta-{ventana.cual}"
    (carpeta / "templates").mkdir(parents=True)
    for nombre, marca in (("inicio", "<title>Huerta"), ("pedidos", "<title>Pedidos")):
        (carpeta / "templates" / f"{nombre}.html").write_text(bloque("practica", marca), "utf-8")
    (carpeta / "huerta.py").write_text(HUERTA, "utf-8")

    def guardar(avisos):
        (carpeta / "avisos.json").write_text(json.dumps(avisos), "utf-8")
    guardar(["<script>document.title = 'A'</script>"])
    (carpeta / "pedidos.json").write_text(json.dumps(["<script>document.title = 'C'</script>"]), "utf-8")
    raiz = "http://127.0.0.1:8018"
    proceso = subprocess.Popen([sys.executable, "huerta.py"], cwd=carpeta, stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL)
    try:
        html = esperar(raiz + "/").decode()
        visto = {}
        ventana.abrir(raiz + "/")
        visto["A"] = ventana.correr("return document.title + ' ' + document.getElementById('fecha').textContent")
        copiado = re.search(r'nonce="([^"]+)"', html)[1]
        guardar([f'<script nonce="{copiado}">document.title = "B"</script>', "<h2>Hoy no se riega</h2>"])
        ventana.abrir(raiz + "/")
        visto["B"] = ventana.correr("return document.title")
        visto["D"] = ventana.correr("return document.querySelectorAll('li h2').length")
        visto["E"] = ventana.correr("const b = document.getElementById('regar'); b.click(); return b.textContent")
        ventana.abrir(raiz + "/pedidos")
        visto["C"] = ventana.correr("return document.title")
        ventana.abrir(raiz + "/no-existe")
        try:
            urllib.request.urlopen(raiz + "/no-existe")
        except urllib.error.HTTPError as error:
            visto["G"] = [error.code, *sorted(n for n in error.headers if n.startswith(("Content-Sec", "X-")))]
        otra = tmp / f"marco-{ventana.cual}.py"
        otra.write_text((inicial / "otra_pagina.py").read_text("utf-8").replace("/reparaciones/1", "/"), "utf-8")
        marco = subprocess.Popen([sys.executable, str(otra)], stdout=subprocess.DEVNULL)
        try:
            esperar("http://127.0.0.1:8019/")
            ventana.abrir("http://127.0.0.1:8019/")
            visto["F"] = "Turno de hoy" in (ventana.en_el_marco("return document.body.innerText") or "")
        finally:
            marco.terminate()
            marco.wait(timeout=10)
        return visto
    finally:
        proceso.terminate()
        proceso.wait(timeout=10)


for cual in navegador.CUALES:
    if not navegador.programa(cual):
        print(f"\naviso no encuentro el programa que maneja {cual}: no lo miro")
        continue
    ventana = navegador.Navegador(cual)
    print(f"\n--- En {ventana.version}: título | paso | contador | botón | tercer comentario")
    try:
        for etapa, (carpeta, pagina, costo, marco) in ETAPAS.items():
            visto, avisos = mirar(ventana, carpeta)
            pedir(visto == {"página": pagina, "costo": costo, "marco": marco}, f"{etapa}: {visto}")
            for donde, mensajes in avisos.items():
                for mensaje in mensajes:
                    print(f"      consola, {donde}: {mensaje}")
        visto = mirar_huerta(ventana)
        pedir(visto == {"A": "Huerta Turno de hoy", "B": "B", "C": "C", "D": 1, "E": "Hoy riego yo", "F": True,
                        "G": [404, "Content-Security-Policy-Report-Only"]}, f"la huerta: {visto}")
    finally:
        ventana.cerrar()


# --- El verificador ---
def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], text=True, encoding="utf-8",
                       timeout=600, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


def verificar_varias(carpetas):
    """Cada verificación usa su carpeta y no abre puertos: se pueden correr a la vez."""
    with ThreadPoolExecutor(4) as grupo:
        return list(grupo.map(verificar, carpetas))


codigo, texto = verificar(buena)
print("\n--- check.sh con la solución\n" + texto)
mostrar("check.sh, desde tus pruebas", texto[texto.index("== Tus pruebas"):])
pedir(codigo == 0 and texto.endswith("Todo bien.\n"), "acepta la solución")

DOS = (TRES, CUARTA)
MARCA = "    respuesta.headers[\"Referrer-Policy\"] = \"same-origin\"\n"
ESTRICTA = cambiar(FINAL, "'nonce-{}'; object", "'nonce-{}' 'strict-dynamic'; object")
ACEPTA = {
    "strict-dynamic": {"cabeceras": ESTRICTA, "pruebas": [cambiar(TRES, "\"script-src 'nonce-\"", "\"'nonce-\""), CUARTA]},
    "otra Referrer-Policy": {
        "cabeceras": cambiar(FINAL, '"same-origin"', '"strict-origin-when-cross-origin"'),
        "pruebas": [cambiar(TRES, '"same-origin"', '"strict-origin-when-cross-origin"'), CUARTA]},
    "frame-ancestors 'self'": {"cabeceras": cambiar(FINAL, "frame-ancestors 'none'", "frame-ancestors 'self'"),
                               "pruebas": [cambiar(TRES, "frame-ancestors 'none'", "frame-ancestors 'self'"), CUARTA]},
    "uuid4, y también solo aviso": {
        "cabeceras": cambiar(cambiar(FINAL, "secrets.token_urlsafe(16)", "str(uuid.uuid4())"), "import secrets\n", "import uuid\n")
        .replace(MARCA, MARCA + "    respuesta.headers[\"Content-Security-Policy-Report-Only\"] = \"default-src 'self'\"\n")},
    "un solo script, en un archivo": {
        "pagina": re.sub(r'<script nonce="\{\{ nonce\(\) \}\}">\n.*?</script>\n', "", arreglada, flags=re.S)},
    "default-src none y más directivas": {
        "cabeceras": cambiar(FINAL, "object-src 'none';", "default-src 'none'; img-src 'self'; form-action 'self';"),
        "pruebas": [cambiar(TRES, "\"object-src 'none'\"", "\"default-src 'none'\""), CUARTA]},
    "con el nosniff viejo puesto": {"reparaciones": RUTAS},
}


def variante(prefijo, numero, cambios):
    partes = {**ARREGLADO, "cabeceras": FINAL, "pruebas": DOS, **cambios}
    return armar(f"{prefijo}{numero}", **partes)


vistas = verificar_varias([variante("acepta", i, c) for i, c in enumerate(ACEPTA.values())])
for nombre, (codigo, texto) in zip(ACEPTA, vistas):
    pedir(codigo == 0, f"acepta: {nombre}" + ("" if codigo == 0 else "\n" + texto))

EN_VISTA = cambiar(FINAL, "    app.after_request(agregar)\n",
                   "    app.after_request_funcs.setdefault(\"reparaciones\", []).append(agregar)\n")
SOLO_200 = cambiar(FINAL, "def agregar(respuesta):\n", "def agregar(respuesta):\n    if respuesta.status_code != 200:\n        return respuesta\n")
MAL_APP = {
    "como viene": {"cabeceras": None, **dict.fromkeys(("pagina", "pagina_nueva", "js", "reparaciones"))},
    "solo aviso": {"cabeceras": AVISO},
    "solo en el blueprint": {"cabeceras": EN_VISTA},
    "solo con el 200": {"cabeceras": SOLO_200},
    "nonce fijo": {"cabeceras": fijo},
    "nonce corto": {"cabeceras": cambiar(FINAL, "token_urlsafe(16)", "token_urlsafe(4)")},
    "nonce que cambia solo al final": {
        "cabeceras": cambiar(FINAL, "secrets.token_urlsafe(16)", "'a' * 30 + secrets.token_hex(3)")},
    "unsafe-inline sin nonce": {"cabeceras": cambiar(FINAL, "'nonce-{}'", "'self' 'unsafe-inline'").replace(".format(nonce())", "")},
    "self además del nonce": {"cabeceras": cambiar(FINAL, "'nonce-{}'", "'nonce-{}' 'self'")},
    "atributos permitidos": {"cabeceras": cambiar(FINAL, "object-src", "script-src-attr 'unsafe-inline'; object-src")},
    "sin frame-ancestors": {"cabeceras": cambiar(FINAL, "; frame-ancestors 'none'", "")},
    "Referrer-Policy con la ruta": {"cabeceras": cambiar(FINAL, '"same-origin"', '"unsafe-url"')},
    "con la falla puesta": {"pagina": adaptada},
    "comentarios escondidos": {"pagina": cambiar(arreglada, "{{ c.texto }}", "{{ c.texto | striptags }}")},
    "la página nueva sin adaptar": {"pagina_nueva": NUEVA},
    "el botón sin adaptar": {"pagina": cambiar(arreglada, '<button type="button" id="alternar">', '<button type="button" id="alternar" onclick="1">')},
    "scripts borrados": {"pagina_nueva": cambiar(nueva, etiqueta, "")},
    "nonce agregado a cualquier script": {"cabeceras": cambiar(
        FINAL, "def agregar(respuesta):\n",
        "def agregar(respuesta):\n    if respuesta.mimetype == \"text/html\":\n"
        "        respuesta.set_data(respuesta.get_data(as_text=True).replace(\"<script>\", f'<script nonce=\"{nonce()}\">'))\n")},
}
vistas = verificar_varias([variante("app", i, c) for i, c in enumerate(MAL_APP.values())])
for nombre, (codigo, texto) in zip(MAL_APP, vistas):
    falla = "FALLA" in texto.split("== Tus pruebas")[0] and "no se pudo usar" not in texto
    pedir(codigo == 1 and falla, f"rechaza la aplicación: {nombre}" + ("" if codigo == 1 and falla else "\n" + texto))


def quitar(nombre):
    return [re.sub(rf"    def {nombre}\(self\):\n(?:        .*\n|\n)+?(?=    def |\Z)", "", p) for p in DOS]


solo_200 = [cambiar(TRES, "                politica = respuesta.headers.get(\"Content-Security-Policy\", \"\")\n                for",
                    "                if respuesta.status_code != 200:\n                    continue\n"
                    "                politica = respuesta.headers.get(\"Content-Security-Policy\", \"\")\n                for"), CUARTA]
MAL_PRUEBAS = {
    "solo el control": (None, 8),
    "sin la de las cabeceras": (quitar("test_cada_respuesta_trae_las_tres_cabeceras"), 3),
    "que mira solo el 200": (solo_200, 1),
    "sin la del nonce": (quitar("test_el_nonce_cambia_en_cada_respuesta"), 1),
    "sin la de los scripts": (quitar("test_los_scripts_llevan_el_nonce_de_su_cabecera"), 1),
    "sin la del comentario": (quitar("test_un_comentario_sale_como_texto"), 1),
    "que falla con el arreglo": ([cambiar(TRES, '"nosniff"', '"otra"'), CUARTA], 1),
}
vistas = verificar_varias([variante("pruebas", i, {"pruebas": p}) for i, (p, _) in enumerate(MAL_PRUEBAS.values())])
for (nombre, (_, cuantas)), (codigo, texto) in zip(MAL_PRUEBAS.items(), vistas):
    bien = codigo == 1 and texto.endswith(f"Para revisar: {cuantas}.\n") and "FALLA" not in texto.split("== Tus pruebas")[0]
    pedir(bien, f"rechaza las pruebas: {nombre}" + ("" if bien else "\n" + texto))

if problemas:
    print("\nPara corregir:")
    for problema in problemas:
        print("-", problema.splitlines()[0])
    sys.exit(1)
print("\nTodo bien.")
