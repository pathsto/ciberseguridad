"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Corre el código que publican los textos de clases/11-una-api, sin copiarlo acá, y compara
las salidas publicadas con las de esta corrida. Lo llama probar.sh, con el Python del entorno.
"""
import ast
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CLASE = AQUI.parents[1] / "clases/11-una-api"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
PUERTO = os.environ.get("PUERTO", "8111")
ENTORNO = {**os.environ, "PYTHONIOENCODING": "utf-8", "PUERTO": PUERTO, "no_proxy": "127.0.0.1", "PYTHONUNBUFFERED": "1",
           "ARREGLOS_SERVIDOR": f"http://127.0.0.1:{PUERTO}"}


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def bloques(archivo, lenguaje):
    texto = (CLASE / archivo).read_text(encoding="utf-8")
    return re.findall(rf"^```{lenguaje}\n(.*?)^```", texto, re.S | re.M)


def cambiar(ruta, antes, despues):
    texto = ruta.read_text(encoding="utf-8")
    if antes not in texto:
        falla(f"{ruta.name} no tiene: {antes}")
    ruta.write_text(texto.replace(antes, despues, 1), encoding="utf-8")


def poner_funciones(ruta, bloque):
    """Reemplaza en el archivo cada función que define el bloque."""
    for funcion in ast.parse(bloque).body:
        nuevo = ast.get_source_segment(bloque, funcion)
        texto = ruta.read_text(encoding="utf-8")
        viejo = [n for n in ast.parse(texto).body if getattr(n, "name", None) == funcion.name]
        if len(viejo) != 1:
            falla(f"{ruta.name}: {funcion.name}")
        cambiar(ruta, ast.get_source_segment(texto, viejo[0]), nuevo)


def resolver(carpeta, archivo="solucion-practica.md", partes="2346 5"):
    """Pone en `carpeta` la solución publicada, entera o hasta donde se pida."""
    cuentas, rol, acciones, api, reglas, pruebas, agente = bloques(archivo, "python")[:7]
    if "2" in partes:
        texto = (carpeta / "contrato.txt").read_text(encoding="utf-8")
        casos = bloques(archivo, "text")[0]
        for caso in casos.splitlines()[:16]:  # los pedidos tienen que ser los que trae el laboratorio
            if caso.rsplit("|", 1)[0].strip() + " |" not in texto:
                falla(f"contrato.txt no trae: {caso}")
        texto = re.sub(r"^\d+ \|.*\n", "", texto, flags=re.M) + casos
        texto = re.sub(r"^((?:GET|POST) \S+) \| \| \|$", r"\1 | a | b | c", texto, flags=re.M)
        (carpeta / "contrato.txt").write_text(texto, encoding="utf-8")
    if "3" in partes:
        poner_funciones(carpeta / "cuentas.py", cuentas)
        cambiar(carpeta / "permisos.py", "PERMISOS = {\n", "PERMISOS = {\n" + rol)
        cambiar(carpeta / "permisos.py", "RUTAS = {\n", "RUTAS = {\n" + acciones)
    if "4" in partes:
        (carpeta / "api.py").write_text(api, encoding="utf-8")
        poner_funciones(carpeta / "reglas.py", reglas)
        cambiar(carpeta / "test_api.py", '\n\nif __name__', "\n" + pruebas + '\n\nif __name__')
    if "5" in partes:
        (carpeta / "static/estado.js").write_text(bloques(archivo, "js")[0], encoding="utf-8")
    if "6" in partes:
        poner_funciones(carpeta / "agente.py", agente)


def copiar(destino):
    shutil.copytree(TRABAJO, destino, ignore=shutil.ignore_patterns(".venv", "__pycache__", "arreglos.db", "token-agente.txt"))
    return destino


def correr(carpeta, *orden, **mas):
    return subprocess.run([sys.executable, "-B", *map(str, orden)], cwd=carpeta, text=True, encoding="utf-8",
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env={**ENTORNO, "TRABAJO": str(carpeta), **mas})


# --- versiones válidas e inválidas

api, cuentas, permisos, reglas, boton = "api.py", "cuentas.py", "permisos.py", "reglas.py", "static/estado.js"
agente, contrato, pruebas = "agente.py", "contrato.txt", "test_api.py"
AUTH = '''        tipo, _, token = request.headers["Authorization"].partition(" ")
        return persona_del_token(token.strip()) if tipo.lower() == "bearer" else None
'''
PUBLICAR = "    return {campo: arreglo[campo] for campo in CAMPOS}"
CABECERA = '''            respuesta.headers["WWW-Authenticate"] = 'Bearer realm="arreglos"'
'''
CASO18 = '18 | mantenimiento | POST /api/arreglos/2/estado | texto | {"estado": "cerrado"} | 415\n'
CAMPOS_PRUEBA = "            self.assertEqual(set(arreglo), campos)"
FINAL = '''        despues = self.pedir("mantenimiento", "GET /api/arreglos/2").get_json()
        self.assertEqual(despues["estado"], "nuevo")
'''
EXCEPTO = '''    try:
        with urllib.request.urlopen(pedido, timeout=10) as respuesta:
            return respuesta.status, json.load(respuesta)
    except urllib.error.HTTPError as error:
        return error.code, json.load(error)'''
SIN_EXCEPTO = '''    with urllib.request.urlopen(pedido, timeout=10) as respuesta:
        return respuesta.status, json.load(respuesta)'''
CAMBIO = '''    codigo, datos = pedir("POST", f"/api/arreglos/{numero}/estado", {"estado": "cerrado"})
'''
CON_THEN = '''const boton = document.querySelector("#empezar");
if (boton) boton.addEventListener("click", function () {
  fetch(`/api/arreglos/${boton.dataset.numero}/estado`, {
    method: "POST", headers: { "content-type": "application/json" }, body: '{"estado": "en_curso"}' })
    .then((r) => r.json().then((d) => {
      // sin Authorization: va la cookie
      document.querySelector(r.status === 200 ? "#estado" : "#aviso").textContent = r.status === 200 ? d.estado : d.error;
    }));
});
'''

VALIDAS = {
    "request.authorization": [(cuentas, AUTH, '''        dado = request.authorization
        return persona_del_token(dado.token) if dado and dado.type == "bearer" and dado.token else None
''')],
    "error armado con jsonify": [
        (api, "        respuesta = error.get_response()\n", "        respuesta = jsonify(error=error.description)\n"
              "        respuesta.status_code = error.code\n"),
        (api, '        respuesta.data = app.json.dumps({"error": error.description})\n', "")],
    "abort con www_authenticate": [
        ("app.py", 'abort(401, description=', 'abort(401, www_authenticate=WWWAuthenticate("bearer", {"realm": "arreglos"}), description='),
        ("app.py", "from flask import", "from werkzeug.datastructures import WWWAuthenticate\nfrom flask import"),
        (api, CABECERA, "            pass\n")],
    "saca los que sobran": [(api, PUBLICAR, "    datos = dict(arreglo)\n    for sobra in ('creado_por', 'nombre', 'contacto'):\n"
                                             "        del datos[sobra]\n    return datos")],
    "con Location": [(api, "arreglo(numero))), 201", 'arreglo(numero))), 201, {"Location": url_for("api_ver", numero=numero)}'),
                     (api, "jsonify, request\n", "jsonify, request, url_for\n")],
    "422 sin campos": [(api, ", campos=errores)", ")")],
    "propiedad json": [(api, "request.get_json()", "request.json")],
    "otro nombre para el número": [(api, '"/api/arreglos/<int:numero>")', '"/api/arreglos/<int:n>")'),
                                             (api, "def api_ver(numero):\n        return jsonify(publicar(pedir_arreglo(numero)))",
                                              "def api_ver(n):\n        return jsonify(publicar(pedir_arreglo(n)))")],
    "permiso para cargar, propios": [(permisos, '"agente": {"listar": "todos", "ver": "todos", "cargar": "todos"}',
                                      '"agente": {"cargar": "propios", "ver": "todos", "listar": "todos"}')],
    "prueba con dos afirmaciones": [(pruebas, CAMPOS_PRUEBA, '            self.assertIn("titulo", arreglo)\n'
                                                            '            self.assertNotIn("contacto", arreglo)')],
    "prueba que mira la base": [(pruebas, FINAL, '''        import sqlite3
        base = sqlite3.connect(self.base)
        self.addCleanup(base.close)
        self.assertEqual(base.execute("SELECT estado FROM arreglos WHERE id = 2").fetchone()[0], "nuevo")
''')],
    "botón con then y status": [(boton, None, CON_THEN)],
    "agente que atrapa el 403 en main": [(agente, EXCEPTO, SIN_EXCEPTO), (agente, CAMBIO, '''    try:
        codigo, datos = pedir("POST", f"/api/arreglos/{numero}/estado", {"estado": "cerrado"})
    except urllib.error.HTTPError as error:
        codigo, datos = error.code, {}
''')],
    "un caso más, con una barra al final": [(contrato, CASO18, CASO18 + "19 | vive | GET /api/arreglos/1 | | | 200 |\n")],
    "los dos casos propios, otros": [(contrato, CASO18, '18 | nadie | GET /api/nada | | | 404\n')],
}
INVALIDAS = {
    "dict de la fila entera": [(api, PUBLICAR, "    return dict(arreglo)")],
    "sale creado_por": [(api, '"creado_en")', '"creado_en", "creado_por")')],
    "falta un campo": [(api, '"detalle", "sector", "estado", "creado_en")', '"sector", "estado", "creado_en")')],
    "force": [(api, "request.get_json()", "request.get_json(force=True)")],
    "silent": [(api, "request.get_json()", "request.get_json(silent=True)")],
    "no mira que sea un objeto": [(api, "if not isinstance(datos, dict)", "if False")],
    "Basic lo frena": [(cuentas, AUTH, "        return persona_del_token(request.authorization.token)\n")],
    "token sin mirar la base": [(cuentas, "tokens.persona_id WHERE hash_token = ?", "tokens.persona_id WHERE hash_token = ? OR 1")],
    "no usa el token": [(cuentas, 'if "Authorization" in request.headers', "if False")],
    "401 sin la cabecera": [(api, CABECERA, "            pass\n")],
    "Bearer sin parámetro": [(api, """'Bearer realm="arreglos"'""", '"Bearer"')],
    "el agente puede cambiar": [(permisos, '"cargar": "todos"},\n    "vive"', '"cargar": "todos", "cambiar_estado": "todos"},\n    "vive"')],
    "el agente ve solo los suyos": [(permisos, '"agente": {"listar": "todos", "ver": "todos"', '"agente": {"listar": "propios", "ver": "propios"')],
    "el agente no carga": [(permisos, '"ver": "todos", "cargar": "todos"},\n    "vive"', '"ver": "todos"},\n    "vive"')],
    "al cambiar, devuelve solo el estado": [(api, "        cambiar_estado(numero, estado)\n        return jsonify(publicar(buscar_arreglo(numero)))",
                                             "        cambiar_estado(numero, estado)\n        return jsonify(estado=estado)")],
    "falta en RUTAS": [(permisos, '    "api_ver": "ver",\n', "")],
    "la lista, pública": [(permisos, '"api_listar": "listar"', '"api_listar": PUBLICA')],
    "la ruta que no figura, abierta": [("app.py", 'abort(403, description="Esa ruta no figura en la lista de permisos.")', "return None")],
    "lista sin filtrar": [(api, "in visibles()", 'in __import__("base").listar_arreglos()')],
    "ve cualquiera": [(api, "publicar(pedir_arreglo(numero))", "publicar(buscar_arreglo(numero))")],
    "cambia antes de preguntar": [(api, '        pedir_arreglo(numero, "cambiar_estado")\n', '        cambiar_estado(numero, "cerrado")\n'
                                                                                      '        pedir_arreglo(numero, "cambiar_estado")\n')],
    "cambia sin preguntar cambiar": [(api, 'pedir_arreglo(numero, "cambiar_estado")', "pedir_arreglo(numero)")],
    "limpiar como venía": [(reglas, 'valor.strip() if isinstance(valor, str) else None', "valor.strip()")],
    "limpiar con str()": [(reglas, 'valor.strip() if isinstance(valor, str) else None', "str(valor).strip()")],
    "200 al crear": [(api, "arreglo(numero))), 201", "arreglo(numero))), 200")],
    "400 por una regla": [(api, "campos=errores), 422", "campos=errores), 400")],
    "sin validar": [(api, "        if errores:", "        if False:")],
    "creado_por del pedido": [(api, "guardar_arreglo(datos, g.persona)", 'guardar_arreglo(datos, {"id": request.get_json().get("creado_por", g.persona["id"])})')],
    "errores en HTML": [(api, "            return error\n", "            return error\n        return error\n")],
    "páginas con error en JSON": [(api, '        if not request.path.startswith("/api/"):\n            return error\n', "")],
    "lista sin envolver": [(api, "jsonify(arreglos=[publicar(arreglo) for arreglo in visibles()])", "jsonify([publicar(arreglo) for arreglo in visibles()])")],
    "sin la prueba de los campos": [(pruebas, CAMPOS_PRUEBA, "            pass")],
    "prueba que no ve el cambio de nombre": [(pruebas, CAMPOS_PRUEBA, '            self.assertNotIn("contacto", arreglo)')],
    "sin la prueba de la cabecera": [(pruebas, '        self.assertIn("Bearer"', '        (lambda *a: 0)("Bearer"')],
    "la prueba del 403 mira solo el código": [(pruebas, FINAL, "")],
    "una prueba que falla": [(pruebas, 'despues["estado"], "nuevo"', 'despues["estado"], "cerrado"')],
    "botón como venía": [(boton, None, (AQUI / "inicial/static/estado.js").read_text(encoding="utf-8"))],
    "botón que no mira ok": [(boton, "if (respuesta.ok)", "if (true)"), (boton, 'respuesta.status + "). "', '"). "')],
    "botón con token": [(boton, 'headers: { ', 'headers: { Authorization: "Bearer abc", ')],
    "agente sin token": [(agente, '{"Authorization": "Bearer " + leer_token()}', "{}")],
    "agente que se corta con el 403": [(agente, EXCEPTO, SIN_EXCEPTO)],
    "un código equivocado": [(contrato, '"roto"} | 422', '"roto"} | 400')],
    "un código en blanco": [(contrato, '"roto"} | 422', '"roto"} |')],
    "sin casos propios": [(contrato, CASO18, "")],
    "un caso repetido": [(contrato, CASO18, "18 | agente | GET /api/arreglos | | | 200\n")],
    "una operación sin completar": [(contrato, "| a | b | c", "| a | | c")],
}


def probar_variante(caso):
    nombre, cambios, sale = caso
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = copiar(Path(tmp) / "trabajo")
        for archivo, antes, despues in cambios:
            if antes is None:
                (carpeta / archivo).write_text(despues, encoding="utf-8")
            else:
                cambiar(carpeta / archivo, antes, despues)
        salida = correr(carpeta, AQUI / "laboratorio.py", "revisar")
    motivo = [renglon for renglon in salida.stdout.splitlines() if renglon.startswith("falta")]
    bien = salida.returncode == sale and "Traceback" not in salida.stdout and bool(motivo) == bool(sale)
    return bien, " | ".join(["rechaza" if sale else "acepta ", nombre, *motivo]), salida.stdout


def variantes():
    """Cada versión es independiente de las demás: corren a la vez, una por procesador."""
    casos = [(nombre, cambios, sale) for grupo, sale in ((VALIDAS, 0), (INVALIDAS, 1)) for nombre, cambios in grupo.items()]
    mal = []
    with ThreadPoolExecutor(os.cpu_count()) as grupo:
        for bien, renglon, salida in grupo.map(probar_variante, casos):
            print(renglon, flush=True)
            if not bien:
                mal.append(renglon)
                print(f"^^^ NO ES LO ESPERADO\n{salida}")
    if mal:
        falla("versiones mal juzgadas:\n" + "\n".join(mal))
    print(len(VALIDAS), "válidas y", len(INVALIDAS), "inválidas")


# --- las salidas publicadas

class Servidor:
    """El servidor de la práctica, con el comando que publica la clase."""

    def __init__(self, carpeta):
        self.archivo = tempfile.TemporaryFile("w+", encoding="utf-8")
        self.proceso = subprocess.Popen(
            [sys.executable, "-B", "-m", "flask", "--app", "app", "run", "--host", "127.0.0.1", "--port", PUERTO],
            cwd=carpeta, stdout=self.archivo, stderr=subprocess.STDOUT)
        for _ in range(100):
            if "Press CTRL+C" in self.registro() or self.proceso.poll() is not None:
                break
            time.sleep(0.1)
        if self.proceso.poll() is not None:
            falla("el servidor no arrancó\n" + self.registro())
        if "Debug mode: off" not in self.registro():
            falla(self.registro())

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


MAL = []


def contrastar(publicadas):
    """Cada salida tiene que estar, igual, en la práctica, en los dos idiomas. Si no, la anota."""
    for nombre, salida in publicadas.items():
        salida = "\n".join(renglon.rstrip() for renglon in salida.strip().splitlines())
        print(f"--- {nombre}\n{salida}")
        for archivo in ("practica.md", "practica.en.md"):
            if salida not in (CLASE / archivo).read_text(encoding="utf-8"):
                MAL.append(nombre)
                print(f"^^^ NO COINCIDE con {archivo}")


def crear_base(carpeta):
    salida = correr(carpeta, "-m", "flask", "--app", "app", "crear-base")
    if salida.returncode:
        falla(salida.stdout)
    claves = dict(renglon.split() for renglon in salida.stdout.splitlines())
    return salida.stdout, claves


def fallas(salida):
    return "\n".join(re.findall(r"^(?:FAILED.*|OK)$", salida.stdout, re.M))


def salidas():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        inicial = tmp / "trabajo"
        subprocess.run([sys.executable, "-B", AQUI / "laboratorio.py", "preparar"], check=True,
                       env={**ENTORNO, "TRABAJO": str(inicial)}, stdout=subprocess.DEVNULL)
        resolver(inicial, partes="2")
        antes = correr(inicial, "-m", "unittest", "test_contrato")
        print("Con el contrato y sin la API, estas fallan:", *re.findall(r"^FAIL: (test_\d+)", antes.stdout, re.M))
        contrastar({"contrato, sin la API": fallas(antes)})
        crear_base(inicial)
        with Servidor(inicial):
            print("El agente contra la versión inicial:", correr(inicial, "agente.py").stdout.splitlines()[-1])

        # Las reglas como venían: el título 5 frena el programa.
        media = copiar(tmp / "media")
        shutil.copy(AQUI / "inicial/reglas.py", media / "reglas.py")
        cinco = correr(media, "-m", "unittest", "test_contrato.Contrato.test_09")
        lineas = cinco.stdout.splitlines()
        contrastar({"caso 9": "\n".join([r for r in lineas if r.startswith("AttributeError")][:1]
                                        + [r for r in lineas if r.startswith("AssertionError")][:1])})

        lista = copiar(tmp / "lista")
        shutil.copy(AQUI / "inicial/agente.py", lista / "agente.py")
        base, _ = crear_base(lista)
        if "Ya existe" not in correr(lista, "-m", "flask", "--app", "app", "crear-base").stdout:
            falla("crear-base pisó una base")
        contrastar({"crear-base": re.sub(r"^(vera|omar|taller) +\S+$", lambda m: f"{m[1]:<7} […]", base, flags=re.M)})
        with Servidor(lista) as servidor:
            sin = correr(lista, "pedir.py", "GET", "/api/arreglos").stdout
            con = correr(lista, "pedir.py", "GET", "/api/arreglos", "--token").stdout
            uno = correr(lista, "agente.py").stdout.splitlines()[-1]
            cambiar(lista / "agente.py", "    cabeceras = {}\n", '    cabeceras = {"Authorization": "Bearer " + leer_token()}\n')
            dos = correr(lista, "agente.py").stdout.splitlines()
            resolver(lista, partes="6")
            tres = correr(lista, "agente.py").stdout
            nuevo = correr(lista, "pedir.py", "POST", "/api/arreglos", "--token", "--json", "nuevo.json").stdout
            registro = servidor.lineas()
        nuevo = re.sub(r'"creado_en":"[^"]*"', '"creado_en":"[…]"', nuevo)
        contrastar({"sin token": sin, "con token": con, "agente, uno": uno,
                    "agente, dos": "\n".join(dos[:2]) + "\n[…]\n" + dos[-1], "agente, tres": tres, "nuevo": nuevo,
                    "registro": "\n".join(registro[2:8])})

        for nombre, otra in (("agregar prioridad", PUBLICAR + ' | {"prioridad": "normal"}'),
                             ("titulo pasa a nombre", renombrar("titulo", "nombre")),
                             ("estado pasa a situacion", renombrar("estado", "situacion"))):
            carpeta = copiar(tmp / nombre)
            cambiar(carpeta / api, PUBLICAR, otra)
            crear_base(carpeta)
            with Servidor(carpeta):
                salida = correr(carpeta, "agente.py").stdout.splitlines()
            codigos, propias = (fallas(correr(carpeta, "-m", "unittest", m)) for m in ("test_contrato", "test_api"))
            print(f"{nombre}: agente -> {salida[-1]} | test_contrato {codigos} | test_api {propias}")
            contrastar({nombre: salida[-1]})


def renombrar(viejo, otro):
    """publicar(), con un campo que cambia de nombre."""
    return f'    datos = {{campo: arreglo[campo] for campo in CAMPOS}}\n    datos["{otro}"] = datos.pop("{viejo}")\n    return datos'


# --- el botón, en Chrome

class Chrome:
    def __init__(self):
        carpeta = os.environ.get("CHROMEWEBDRIVER")
        driver = shutil.which("chromedriver", path=carpeta) or shutil.which("chromedriver")
        puerto = str(int(PUERTO) + 1)
        self.raiz = f"http://127.0.0.1:{puerto}"
        self.sesion = ""
        self.proceso = subprocess.Popen([driver, f"--port={puerto}"], stdout=subprocess.DEVNULL) if driver else None

    def __enter__(self):
        if not self.proceso:
            return self
        for _ in range(100):
            try:
                if self.orden("GET", "/status")["ready"]:
                    break
            except OSError:
                time.sleep(0.1)
        abierta = self.orden("POST", "/session", {"capabilities": {"alwaysMatch": {
            "goog:chromeOptions": {"args": ["--headless=new", "--no-sandbox"]}, "goog:loggingPrefs": {"browser": "ALL"}}}})
        self.sesion = f"/session/{abierta['sessionId']}"
        print("Chrome", abierta["capabilities"]["browserVersion"])
        return self

    def __exit__(self, *_):
        if self.proceso:
            self.proceso.terminate()
            self.proceso.wait()

    def orden(self, metodo, ruta, datos=None):
        cuerpo = None if datos is None else json.dumps(datos).encode()
        pedido = urllib.request.Request(self.raiz + self.sesion + ruta, cuerpo, {"Content-Type": "application/json"}, method=metodo)
        with urllib.request.urlopen(pedido, timeout=30) as respuesta:
            return json.load(respuesta)["value"]

    def abrir(self, ruta):
        self.orden("POST", "/url", {"url": f"http://127.0.0.1:{PUERTO}{ruta}"})

    def js(self, codigo, *args):
        return self.orden("POST", "/execute/sync", {"script": codigo, "args": list(args)})

    def entrar(self, clave):
        self.abrir("/entrar")
        self.js("document.querySelector('#usuario').value = 'taller'; document.querySelector('#clave').value = arguments[0];"
                "document.querySelector('button').click()", clave)
        self.esperar("return location.pathname", "/arreglos")

    def esperar(self, codigo, valor):
        visto = None
        for _ in range(100):
            try:
                visto = self.js(codigo)
            except urllib.error.HTTPError:  # justo está cambiando de página
                pass
            if visto == valor:
                return
            time.sleep(0.1)
        falla(f"se esperaba {valor!r} y quedó {visto!r}")

    def apretar(self):
        self.js("document.querySelector('#aviso').textContent = ''; document.querySelector('#empezar').click()")
        for _ in range(100):
            aviso, estado = self.js("return ['#aviso', '#estado'].map((s) => document.querySelector(s).textContent)")
            if aviso not in ("", "Enviando…"):
                return aviso, estado
            time.sleep(0.1)
        falla(f"el aviso quedó en {aviso!r}")


def navegador():
    with Chrome() as chrome, tempfile.TemporaryDirectory() as tmp:
        if not chrome.proceso:
            print("Sin chromedriver: el botón no se probó.")
            return
        carpeta = copiar(Path(tmp) / "trabajo")
        shutil.copy(AQUI / "inicial/static/estado.js", carpeta / boton)
        _, claves = crear_base(carpeta)
        vistos = []

        def probar(que, espera):
            visto = chrome.apretar()
            vistos.append(f"{que}: {' | '.join(visto)}")
            print(vistos[-1])
            if visto != espera:
                falla(f"se esperaba {espera}")

        servidor = Servidor(carpeta)
        chrome.entrar(claves["taller"])
        chrome.abrir("/arreglos/2")
        probar("como viene", ("Listo.", "nuevo"))
        for final in (".en.md", ".md"):
            resolver(carpeta, "solucion-practica" + final, "5")
        chrome.abrir("/arreglos/2")
        probar("corregido", ("Listo.", "en_curso"))
        chrome.orden("POST", "/execute/async", {"args": [], "script":
                     "const fin = arguments[0]; fetch('/salir', {method: 'POST'}).then(() => fin(1))"})
        probar("sin sesión", ("No se cambió (401). Falta una sesión o un token válidos.", "en_curso"))
        lineas = [r for r in servidor.lineas() if "/estado HTTP" in r]
        print("La consola:", *[r["message"] for r in chrome.orden("POST", "/se/log", {"type": "browser"})], sep="\n  ")
        servidor.__exit__()
        probar("sin servidor", ("No sabemos si se cambió. Recargá la página para ver cómo quedó.", "en_curso"))
        contrastar({"registro del botón": "\n".join(lineas)})

        for viejo, otro, estado in (("titulo", "nombre", "en_curso"), ("estado", "situacion", "")):
            shutil.copy(TRABAJO / api, carpeta / api)
            cambiar(carpeta / api, PUBLICAR, renombrar(viejo, otro))
            with Servidor(carpeta):
                chrome.entrar(claves["taller"])
                chrome.abrir("/arreglos/2")
                probar(f"{viejo} pasa a {otro}", ("Listo.", estado))


# --- el código de las lecturas y de los casos en papel

def pedidos(app, *lista):
    for metodo, ruta, opciones, codigo, llega in lista:
        respuesta = app.test_client().open(ruta, method=metodo, **opciones)
        texto = respuesta.get_data(as_text=True)
        if respuesta.status_code != codigo or llega not in texto:
            falla(f"{metodo} {ruta} {opciones}: {respuesta.status_code}\n{texto}")
        print("bien", metodo, ruta, opciones, codigo, llega)


def textos():
    from types import SimpleNamespace

    import flask
    from werkzeug.exceptions import HTTPException
    dado = {n: getattr(flask, n) for n in ("abort", "jsonify", "request")} | {"HTTPException": HTTPException}
    for final in (".md", ".en.md"):
        # La semilla del ejemplo, con el hueco de la lectura 2 completado: retirar, 422 y 201.
        app = flask.Flask("semillas")
        semilla = {"id": 4, "nombre": "Zapallo", "sobres": 12, "telefono": "555"}
        nombres = {**dado, "app": app, "pedir_semilla": lambda numero, accion: None, "guardar_retiro": lambda numero, datos: None,
                   "buscar_errores": lambda datos: {"sobres": "mal"} if datos["sobres"] < 1 else {},
                   "buscar_semilla": lambda numero: semilla}
        entera, publicar = bloques("lectura-1" + final, "python")
        errores, hueco = bloques("lectura-2" + final, "python")
        for vale in ('"retirar"', "422", "201"):
            hueco = re.sub(r'"…"|…', vale, hueco, count=1)
        for codigo in (publicar, errores, hueco):
            exec(codigo, nombres)
        app.add_url_rule("/entera", "entera", lambda: eval(entera.split("return ")[1].split("#")[0], nombres, {"semilla": semilla}))
        ruta = "/api/semillas/4/retiros"
        pedidos(app, ("GET", "/entera", {}, 200, "telefono"), ("POST", ruta, {"json": {"sobres": 2}}, 201, '"sobres":12'),
                ("POST", ruta, {"json": {"sobres": -3}}, 422, "campos"), ("POST", ruta, {"data": '{"sobres": 2}'}, 415, "error"),
                ("POST", ruta, {"data": '{"sob', "content_type": "application/json"}, 400, "error"),
                ("GET", "/api/nada", {}, 404, "error"), ("GET", "/nada", {}, 404, "<!doctype html>"))

        # La sala de ensayo, como viene y corregida.
        caso = [b for b in bloques("practica" + final, "python") if "reserva" in b][0]
        arreglo = [b for b in bloques("solucion-practica" + final, "python") if "reserva" in b][0]
        for codigo, cancela, telefono, sin_motivo, no_esta in ((caso, True, True, 200, 200), (arreglo, False, False, 415, 404)):
            app = flask.Flask("ensayo")
            hechas = []
            exec(codigo, {**dado, "app": app, "g": SimpleNamespace(persona="puerta"), "puede": lambda persona, accion: puerta[0],
                          "cancelar": lambda numero, motivo: hechas.append((numero, motivo)),
                          "buscar_reserva": lambda n: None if n == 90 else {"id": n, "sala": "A", "hora": "20", "grupo": "x", "telefono": "555"}})
            puerta = [False]
            pedidos(app, ("GET", "/api/reservas/31", {}, 200, '"telefono"' if telefono else '"sala"'),
                    ("POST", "/api/reservas/31/cancelar", {"json": {"motivo": "m"}}, 403, ""), ("GET", "/api/reservas/90", {}, 404, ""))
            if bool(hechas) != cancela or telefono != ("telefono" in app.test_client().get("/api/reservas/31").get_json()):
                falla("la sala de ensayo no hace lo que dice la solución")
            puerta[0] = True
            pedidos(app, ("POST", "/api/reservas/32/cancelar", {}, sin_motivo, ""),
                    ("POST", "/api/reservas/32/cancelar", {"json": {"motivo": "m"}}, 200, "cancelada"),
                    ("POST", "/api/reservas/90/cancelar", {"json": {"motivo": "m"}}, no_esta, ""))

        # La última pregunta de la autoevaluación.
        nombre = "autoevaluacion" + final.replace(".md", ".json")
        preguntas = json.loads((CLASE / nombre).read_text(encoding="utf-8"))["preguntas"]
        abierta = preguntas["final-5"] if final == ".en.md" else preguntas[-1]
        app = flask.Flask("paquetes")
        app.logger.disabled = True
        exec(re.search(r"```python\n(.*?)```", abierta["enunciado"], re.S)[1], {
            **dado, "app": app, "guardar_paquete": lambda depto, detalle: 1, "buscar_paquete": lambda numero: {"id": 1, "telefono": "555"}})
        bueno = '{"depto": 3, "detalle": "caja"}'
        pedidos(app, ("POST", "/api/paquetes", {"data": bueno, "content_type": "application/json"}, 200, "telefono"),
                ("POST", "/api/paquetes", {"data": bueno, "content_type": "text/plain"}, 200, "telefono"),
                ("POST", "/api/paquetes", {"data": '{"detalle": "caja"}'}, 500, ""))


if __name__ == "__main__":
    orden_pedida, *resto = sys.argv[1:]
    if orden_pedida == "resolver":
        resolver(TRABAJO, *resto)
    else:
        for parte in {"variantes": [variantes], "salidas": [navegador, salidas], "textos": [textos]}[orden_pedida]:
            parte()
        if MAL:
            falla("hay salidas publicadas que no son las de esta corrida: " + ", ".join(MAL))
