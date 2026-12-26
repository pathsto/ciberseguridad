"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador."""
import http.cookiejar
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

lab, tmp = Path(sys.argv[1]), Path(sys.argv[2])
clase = lab.parent.parent / "clases" / "15-fallar-sin-abrir-la-puerta"
inicial = lab / "inicial"
problemas = []


def leer(nombre, sufijo=""):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def bloques(archivo, sufijo="", lenguaje="python"):
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", leer(archivo, sufijo), re.M | re.S)


def bloque(archivo, marca, lenguaje="python"):
    hallados = [b for b in bloques(archivo, lenguaje=lenguaje) if marca in b]
    assert len(hallados) == 1, f"{archivo}: {len(hallados)} bloques con {marca!r}"
    return hallados[0]


def pedir(condicion, texto):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)


def normal(texto):
    """Lo que cambia en cada corrida, con un nombre fijo: rutas, horas, referencias y sesiones."""
    texto = re.sub(r'(File ")[^"]*?((?:taller|site-packages)[\\/])', r"\1RUTA/\2", texto)
    texto = re.sub(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d", "HORA", texto)
    texto = re.sub(r"\b\d\d/\d\d \d\d:\d\d(?= (?:-|ana|tomas) )", "HORA", texto)
    texto = re.sub(r"\b[0-9a-f]{12}\b", "REFERENCIA", texto)
    texto = re.sub(r"sesion=[\w-]{43}", "sesion=SESION", texto)
    return re.sub(r"^(Ran \d+ tests?) in .*$", r"\1", texto, flags=re.M)


def mostrar(titulo, salida, archivo="solucion-practica"):
    print(f"\n--- {titulo}\n{salida}--- fin", flush=True)
    for sufijo in ("", ".en"):
        if normal(salida) not in [normal(b) for b in bloques(archivo, sufijo, "text")]:
            problemas.append(f"{archivo}{sufijo}.md no trae la salida de «{titulo}»")


def correr(carpeta, *args):
    return subprocess.run([sys.executable, "-X", "utf8", *args], cwd=carpeta, text=True, encoding="utf-8",
                          timeout=120, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout


def cambiar(texto, viejo, nuevo):
    assert texto.count(viejo) == 1, f"{texto.count(viejo)} veces: {viejo!r}"
    return texto.replace(viejo, nuevo)


print(sys.version, "| SQLite", sqlite3.sqlite_version, "| Flask", version("flask"), "| Werkzeug", version("werkzeug"))

for archivo in ("lectura-1", "lectura-2", "lectura-3", "practica", "solucion-practica"):
    for lenguaje in ("python", "sh", "json", "html"):
        pedir(bloques(archivo, lenguaje=lenguaje) == bloques(archivo, ".en", lenguaje),
              f"{archivo}: mismos bloques {lenguaje} en ES y EN")

# Las piezas de la solución. Cada una es el archivo entero.
ORIGINAL = {ruta: (inicial / ruta).read_text("utf-8") for ruta in (
    "taller/permisos.py", "taller/trabajo.py", "taller/errores.py", "taller/registro.py",
    "taller/ingreso.py", "taller/reparaciones.py", "taller/templates/error.html", "pruebas/test_fallas.py")}
P_FALLAS = bloque("solucion-practica", "def test_sin_repuesto_no_queda")
P_REGISTRO = bloque("solucion-practica", "def test_un_salto_de_linea")


def con_funcion(base, nueva):
    """El archivo con una función cambiada por otra del mismo nombre, que es la última."""
    nombre = re.match(r"def (\w+)", nueva)[1]
    return base[:base.index(f"def {nombre}(")] + nueva


def con_pruebas(*partes):
    return cambiar(ORIGINAL["pruebas/test_fallas.py"], "    # Escribí acá tus ocho pruebas.\n", "\n".join(partes))


ERROR_HTML = re.sub(r'<p role="alert">.*</pre>\n', lambda _: bloque("solucion-practica", "{{ referencia }}", "html"),
                    ORIGINAL["taller/templates/error.html"], flags=re.S)
PARTE3 = {
    "taller/permisos.py": con_funcion(ORIGINAL["taller/permisos.py"], bloque("solucion-practica", "def puede_ver")),
    "taller/trabajo.py": con_funcion(ORIGINAL["taller/trabajo.py"], bloque("solucion-practica", "def terminar(")),
    "taller/errores.py": bloque("solucion-practica", "def preparar(app)"),
    "taller/templates/error.html": ERROR_HTML,
}
REGISTRO = con_funcion(ORIGINAL["taller/registro.py"], bloque("solucion-practica", "def anotar("))
REGISTRO = cambiar(REGISTRO, "import secrets\n", "import json\nimport secrets\n")
REGISTRO = cambiar(REGISTRO, "from datetime import datetime\n", "from datetime import datetime, timezone\n")
INGRESO = cambiar(ORIGINAL["taller/ingreso.py"], ', detalle=f"clave={clave}")', ")")
INGRESO = cambiar(INGRESO, ', detalle=f"sesion={sesion}")', ")")
BUENA = {
    **PARTE3,
    "taller/permisos.py": cambiar(
        cambiar(PARTE3["taller/permisos.py"], "import json\n", "import json\n\nfrom .registro import anotar\n"),
        "    except Exception:\n        return False\n", bloque("solucion-practica", '"comprobar permiso"')),
    "taller/errores.py": cambiar(
        cambiar(PARTE3["taller/errores.py"], "import render_template\n", "import render_template, request\n")
        .replace("import referencia\n", "import anotar, referencia\n"),
        '        return render_template("error.html", referencia=referencia()), 500\n',
        bloque("solucion-practica", "anotar(request.method")),
    "taller/registro.py": REGISTRO,
    "taller/ingreso.py": INGRESO,
    "pruebas/test_fallas.py": con_pruebas(P_FALLAS, P_REGISTRO),
}


def armar(nombre, cambios):
    carpeta = tmp / nombre
    shutil.copytree(inicial, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    for ruta, texto in cambios.items():
        (carpeta / ruta).write_text(texto, "utf-8")
    return carpeta


def unittest(carpeta):
    return correr(carpeta, "-m", "unittest", "discover", "-s", "pruebas")


def renglones(salida):
    """Los que importan, cortados: un AssertionError puede traer la página entera."""
    hallados = re.findall(r"^(?:FAIL|ERROR|AssertionError|IndexError|Ran|OK).*", salida, re.M)
    return "".join(re.sub(r"^(AssertionError.{85}).+", r"\1…", r) + "\n" for r in hallados)


pedir(bloque("lectura-1", "def test_un_permiso_que") in (inicial / "pruebas" / "test_modelo.py").read_text("utf-8"),
      "la prueba de la lectura 1 es la del laboratorio")
mostrar("provocar.py, antes", correr(armar("antes", {}), "provocar.py"))
mostrar("antes-fallas.txt", renglones(unittest(armar("rojo1", {"pruebas/test_fallas.py": con_pruebas(P_FALLAS)}))))
mostrar("después de la parte 3", renglones(unittest(armar("verde1", {**PARTE3, "pruebas/test_fallas.py": con_pruebas(P_FALLAS)}))))
mostrar("antes-registro.txt", renglones(unittest(armar("rojo2", {**PARTE3, "pruebas/test_fallas.py": BUENA["pruebas/test_fallas.py"]}))))
buena = armar("buena", BUENA)
mostrar("despues.txt", unittest(buena))
mostrar("provocar.py, después", correr(buena, "provocar.py"))


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], text=True, encoding="utf-8",
                       timeout=600, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


codigo, texto = verificar(buena)
print("\n--- check.sh con la solución\n" + texto)
pedir(codigo == 0 and texto.endswith("Todo bien.\n"), "acepta la solución")
print("\n--- check.sh con la copia inicial\n" + verificar(armar("como-viene", {}))[1])

# --- Lo que afirman las lecturas, el error plantado y la parte 6 ---
espacio = {"json": json}
exec(bloque("lectura-1", "def puede_ver("), espacio)
bruno, ana = {"id": 2}, {"id": 1}
pedir(espacio["puede_ver"](ana, {"cliente_id": 2, "autorizadas": ""}), "lectura 1: con la lista vacía, deja pasar")
pedir(not espacio["puede_ver"](ana, {"cliente_id": 2, "autorizadas": "[5]"}), "lectura 1: con la lista sana, no")
exec(bloque("lectura-1", "def puede_exportar("), espacio)
exportar = espacio["puede_exportar"]
pedir((exportar({"nombre": "carla"}, {"carla": ["exportar"]}), exportar({"nombre": "ana"}, {"ana": []}),
       exportar({"nombre": "ana"}, {})) == (True, False, False), "lectura 1: el ejemplo resuelto anda")
salida = subprocess.run([sys.executable, "-c", bloque("lectura-3", "json.dumps(")], capture_output=True, text=True).stdout
mostrar("lectura 3", salida, "lectura-3")
base = sqlite3.connect(":memory:")
base.executescript("CREATE TABLE t (n INTEGER CHECK (n >= 0)); INSERT INTO t VALUES (1);")
try:
    with base:
        base.execute("UPDATE t SET n = 0")
        base.execute("UPDATE t SET n = -1")
    siguio = False
except sqlite3.IntegrityError:
    siguio = True
pedir(siguio and base.execute("SELECT n FROM t").fetchone() == (1,), "with con: deshace y la excepción sigue")
try:
    int("tornillo-verde-83")
except ValueError as error:
    pedir("tornillo-verde-83" in str(error), f"error plantado: el mensaje trae el dato: {error}")
espacio = {"anotar": lambda *_: None}
exec(bloque("practica", "def puede_renovar("), espacio)


def sin_respuesta(_socio):
    raise TimeoutError


resultados = []
for consulta in (lambda s: 0, lambda s: 300, sin_respuesta):
    espacio["consultar_deuda"] = consulta
    resultados.append(espacio["puede_renovar"](9))
pedir(resultados == [True, False, True], f"parte 6: sin deuda, con deuda y sin respuesta: {resultados}")
exec(bloque("solucion-practica", "def puede_renovar("), espacio)
espacio["consultar_deuda"] = sin_respuesta
pedir(espacio["puede_renovar"](9) is False, "parte 6: con el arreglo, sin respuesta no renueva")
eventos = [json.loads(r) for r in bloque("practica", "prestamo:31", "json").splitlines()]
pedir([e["referencia"] for e in eventos if e["objeto"] == "/prestamos/18/renovar"] == ["73c8d41e5f02"], "parte 6: la referencia de Olmo")
pedir([(e["actor"], e["a_nombre_de"]) for e in eventos if e["accion"] == "cambiar fecha"] == [("agente", "nuria")],
      "parte 6: quién cambió la fecha")
pedir(not [e for e in eventos if e["accion"] == "borrar"], "parte 6: nadie borró")
pedir(len({e["referencia"] for e in eventos}) == len(eventos) and [e["hora"] for e in eventos] == sorted(e["hora"] for e in eventos),
      "parte 6: referencias distintas y horas en orden")

# --- El servidor optativo, por HTTP y solo en 127.0.0.1 ---
RAIZ = "http://127.0.0.1:8018"


def entrar(nombre, clave):
    """Una función que pide páginas con la cuenta que entró, como un navegador."""
    abrir = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())).open

    def ir(ruta, datos=None):
        cuerpo = None if datos is None else urllib.parse.urlencode(datos).encode()
        try:
            r = abrir(urllib.request.Request(RAIZ + ruta, cuerpo, {"Origin": RAIZ}), timeout=10)
        except urllib.error.HTTPError as error:
            r = error
        return r.status, r.read().decode()
    ir("/ingresar", {"nombre": nombre, "clave": clave})
    return ir


carpeta = armar("servir", BUENA)
proceso = subprocess.Popen([sys.executable, "-u", "servir.py"], cwd=carpeta, text=True, encoding="utf-8",
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
try:
    claves, renglon = {}, proceso.stdout.readline()
    while renglon and "Running on" not in renglon:
        if len(renglon.split()) == 2:
            claves.update([renglon.split()])
        renglon = proceso.stdout.readline()
    pedir(RAIZ in renglon, "servir.py escucha en 127.0.0.1:8018")
    ana, tomas = entrar("ana", claves["ana"]), entrar("tomas", claves["tomas"])
    pedir(ana("/reparaciones/4")[0] == 404 and ana("/reparaciones/2")[0] == 200, "Ana ve la 2 y no la 4")
    codigo, pagina = tomas("/reparaciones/3/terminar", {})
    ultimo = json.loads((carpeta / "registro.txt").read_text("utf-8").splitlines()[-1])
    pedir(codigo == 500 and ultimo["referencia"] in pagina and ultimo["error"] == "IntegrityError en trabajo.py, terminar",
          f"Tomás ve la referencia de su evento: {ultimo}")
    pedir("en curso" in tomas("/reparaciones/3")[1], "y la 3 sigue en curso")
finally:
    proceso.terminate()
    proceso.wait(timeout=10)

# --- Versiones válidas distintas de la solución ---


def con(**cambios):
    """La solución con otros archivos: permisos, trabajo, errores, registro, ingreso o pruebas."""
    rutas = {"pruebas": "pruebas/test_fallas.py", "pagina": "taller/templates/error.html"}
    return {**BUENA, **{rutas.get(k, f"taller/{k}.py"): v for k, v in cambios.items()}}


def en(nombre, *pares):
    texto = BUENA[nombre if "/" in nombre else f"taller/{nombre}.py"]
    for viejo, nuevo in pares:
        texto = cambiar(texto, viejo, nuevo)
    return texto


TODO_ADENTRO = con_funcion(BUENA["taller/permisos.py"], '''def puede_ver(cuenta, reparacion):
    try:
        autorizadas = json.loads(reparacion["autorizadas"])
        return (cuenta["rol"] == "coordinacion"
                or cuenta["id"] in (reparacion["cliente_id"], reparacion["tecnico_id"])
                or cuenta["id"] in autorizadas)
    except (ValueError, TypeError) as error:
        anotar("comprobar permiso", f"reparacion:{reparacion['id']}", "error", error)
        return False
''')
CUERPO = bloque("solucion-practica", "def terminar(").split("    with con:\n")[1]
SIN_WITH = con_funcion(BUENA["taller/trabajo.py"], bloque("solucion-practica", "def terminar(").split("    with con:\n")[0]
                       + re.sub(r"^    ", "", CUERPO, flags=re.M))
UN_COMMIT = SIN_WITH + "    con.commit()\n"
CON_ROLLBACK = con_funcion(BUENA["taller/trabajo.py"], bloque("solucion-practica", "def terminar(").split("    with con:\n")[0]
                           + "    try:\n" + CUERPO + "        con.commit()\n    except Exception:\n        con.rollback()\n        raise\n")
MANEJA_500 = '''from flask import render_template, request

from .registro import anotar, referencia


def preparar(app):
    @app.errorhandler(500)
    def algo_fallo(error):
        anotar(request.method, request.path, "error", getattr(error, "original_exception", None) or error)
        return render_template("error.html", referencia=referencia()), 500
'''
SOLO_ERRORES = en("registro", ("resultado, error=None):", 'resultado, error=None, detalle=""):'))
HORA_Z = en("registro", ('datetime.now(timezone.utc).isoformat(timespec="seconds")', 'datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")'))
PRUEBAS_Z = en("pruebas/test_fallas.py", ('endswith("+00:00")', 'endswith("Z")'))
ACENTOS = en("registro", ("json.dumps(evento)", "json.dumps(evento, ensure_ascii=False)"))
MISMA_PERSONA = en("registro", ('persona if por_agente else None', "persona"))
PRUEBAS_MISMA = en("pruebas/test_fallas.py", ('self.assertIsNone(evento["a_nombre_de"])', 'self.assertEqual(evento["a_nombre_de"], "ana")'))
SIN_SALTOS = en("registro", ('"objeto": objeto,', '"objeto": " ".join(objeto.split()),'))
PRUEBAS_SIN_SALTOS = en("pruebas/test_fallas.py", ('"cuenta:" + nombre)', '"cuenta:" + nombre.replace("\\n", " "))'))
CON_409 = cambiar(ORIGINAL["taller/reparaciones.py"], "    terminar(abierta(), reparacion, cuenta)\n", '''    try:
        terminar(abierta(), reparacion, cuenta)
    except sqlite3.IntegrityError as error:
        if "cantidad" not in str(error):
            raise  # se rompió otra regla, no la del depósito
        anotar("terminar", f"reparacion:{numero}", "negado")
        return pagina(reparacion, "No queda ese repuesto."), 409
''').replace("from datetime import date,", "import sqlite3\nfrom datetime import date,")
OTRA_FALLA = '''self.taller.en_la_base("DROP TABLE comentarios")
        respuesta = self.ana.get("/reparaciones/1")'''
PRUEBAS_409 = BUENA["pruebas/test_fallas.py"].replace('respuesta = self.tomas.post("/reparaciones/3/terminar")', OTRA_FALLA)
ACEPTA = {
    "un 409 con su mensaje cuando no hay repuesto": con(reparaciones=CON_409, pruebas=PRUEBAS_409),
    "todo adentro del try, con las dos excepciones": con(permisos=TODO_ADENTRO),
    "un solo commit al final": con(trabajo=UN_COMMIT),
    "rollback a mano": con(trabajo=CON_ROLLBACK),
    "página de error por el código 500": con(errores=MANEJA_500),
    "detalle ignorado en el registro, sin tocar ingreso.py": con(registro=SOLO_ERRORES, ingreso=ORIGINAL["taller/ingreso.py"]),
    "hora terminada en Z": con(registro=HORA_Z, pruebas=PRUEBAS_Z),
    "JSON con acentos sin escapar": con(registro=ACENTOS),
    "a nombre de sí misma": con(registro=MISMA_PERSONA, pruebas=PRUEBAS_MISMA),
    "saltos de línea cambiados por espacios": con(registro=SIN_SALTOS, pruebas=PRUEBAS_SIN_SALTOS),
}

# --- Versiones que no cumplen ---
AL_REVES = con_funcion(BUENA["taller/trabajo.py"], bloque("solucion-practica", "def terminar(").split("    with con:\n")[0] + '''
    con.execute("UPDATE repuestos SET cantidad = cantidad - 1 WHERE tipo = ?", (tipo,))
    con.commit()
    con.execute("UPDATE reparaciones SET estado = 'terminada' WHERE id = ?", (numero,))
    con.commit()
    con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, ?, ?)",
                (numero, cuenta["id"], "Lista para retirar."))
    con.commit()
''')
CALLADA = CON_ROLLBACK.replace("        con.rollback()\n        raise\n", "        con.rollback()\n")
SIGUE = con_funcion(BUENA["taller/permisos.py"], '''def puede_ver(cuenta, reparacion):
    autorizadas = json.loads(reparacion["autorizadas"])
    return (cuenta["rol"] == "coordinacion"
            or cuenta["id"] in (reparacion["cliente_id"], reparacion["tecnico_id"])
            or cuenta["id"] in autorizadas)
''')
A_MANO = en("registro", ('hoja.write(json.dumps(evento) + "\\n")',
                         'hoja.write("{" + ", ".join(f\'"{k}": "{v}"\' for k, v in evento.items()) + "}\\n")'))
POR_ERROR = en("registro", ("resultado, error=None):", 'resultado, error=None, detalle=""):'),
               ("    if error is not None:\n", '    if detalle:\n        evento["detalle"] = detalle\n    if error is not None:\n'))
MAL_APP = {
    "permiso sin arreglo": con(permisos=ORIGINAL["taller/permisos.py"]),
    "permiso que solo prevé el texto que no es JSON": con(permisos=en("permisos", ("except Exception as", "except ValueError as"))),
    "permiso sin try": con(permisos=SIGUE),
    "permiso que no anota": con(permisos=PARTE3["taller/permisos.py"]),
    "permiso que olvida a las autorizadas": con(permisos=en("permisos", ('cuenta["id"] in json.loads(reparacion["autorizadas"])', "False"))),
    "operación sin arreglo": con(trabajo=ORIGINAL["taller/trabajo.py"]),
    "operación con el repuesto primero": con(trabajo=AL_REVES),
    "operación que se calla el error": con(trabajo=CALLADA),
    "operación sin commit": con(trabajo=SIN_WITH),
    "página sin arreglo": con(errores=ORIGINAL["taller/errores.py"], pagina=ORIGINAL["taller/templates/error.html"]),
    "página que no anota": con(errores=PARTE3["taller/errores.py"]),
    "página con la excepción": con(errores=en("errores", ("referencia=referencia())", 'referencia=f"{referencia()} {error}")'))),
    "página con otra referencia": con(errores=en("errores", ("referencia=referencia())", 'referencia="ABC-1")'))),
    "página que también tapa los 404": con(errores=en("errores", ("        if isinstance(error, HTTPException):\n            return error  # un 403 o un 404: ya es una respuesta, no una falla\n", ""))),
    "página con la dirección completa en el registro": con(errores=en("errores", ("request.path", "request.full_path"))),
    "registro sin arreglo": con(registro=ORIGINAL["taller/registro.py"].replace('detalle=""', 'detalle="", *_'), ingreso=ORIGINAL["taller/ingreso.py"]),
    "registro con JSON armado a mano": con(registro=A_MANO),
    "registro con los secretos": con(registro=POR_ERROR, ingreso=ORIGINAL["taller/ingreso.py"]),
    "registro con la hora local": con(registro=en("registro", ("datetime.now(timezone.utc)", "datetime.now()"))),
    "registro con la hora local y su zona": con(registro=en("registro", ("datetime.now(timezone.utc)", "datetime.now().astimezone()"))),
    "registro con la hora local y una Z": con(registro=en("registro", ('datetime.now(timezone.utc).isoformat(timespec="seconds")', 'datetime.now().isoformat(timespec="seconds") + "Z"'))),
    "registro sin el agente": con(registro=en("registro", ('"agente" if por_agente else persona', "persona"))),
    "registro que culpa al nombre escrito": con(registro=en("registro", ('else None\n    por_agente', 'else objeto.partition(":")[2]\n    por_agente'))),
    "registro con una referencia por evento": con(registro=en("registro", ('"referencia": referencia()', '"referencia": secrets.token_hex(6)'))),
}


def quitar(nombre):
    texto = re.sub(rf"    def {nombre}\(self\):\n(?:        .*\n|\n)+?(?=    def |\n*if __name__)", "", BUENA["pruebas/test_fallas.py"])
    assert texto != BUENA["pruebas/test_fallas.py"], nombre
    return texto


MAL_PRUEBAS = {
    "sin ninguna": (ORIGINAL["pruebas/test_fallas.py"], 10),
    "sin la de la operación": (quitar("test_sin_repuesto_no_queda_nada_a_medias"), 1),
    "sin la de la página": (quitar("test_la_pagina_de_error_no_muestra_nada_interno"), 1),
    "sin la de la comprobación anotada": (quitar("test_la_comprobacion_que_falla_queda_anotada"), 1),
    "sin la de la referencia": (quitar("test_la_pagina_trae_la_referencia_de_su_evento"), 1),
    "sin la de los campos": (quitar("test_un_evento_tiene_todos_los_campos"), 1),
    "sin la del salto de línea": (quitar("test_un_salto_de_linea_no_inventa_un_evento"), 1),
    "sin la de los secretos": (quitar("test_ni_las_claves_ni_la_cookie_se_anotan"), 2),
    "sin la del agente": (quitar("test_el_agente_actua_a_nombre_de_ana"), 1),
    "una que falla con el arreglo": (cambiar(BUENA["pruebas/test_fallas.py"], '["reparacion:4"]', "[]"), 1),
    "archivo con un error": ("import nada_que_exista\n", 1),
}


def caso_acepta(i, nombre, cambios):
    codigo, texto = verificar(armar(f"acepta{i}", cambios))
    return codigo == 0, f"acepta: {nombre}", texto


def caso_app(i, nombre, cambios):
    codigo, texto = verificar(armar(f"app{i}", cambios))
    fallas = re.findall(r"^FALLA (.*)", texto.split("== Tus pruebas")[0], re.M)
    return codigo == 1 and bool(fallas), f"rechaza la aplicación: {nombre} ({len(fallas)}: {fallas[:1] and fallas[0][:110]})", texto


def caso_pruebas(i, nombre, prueba, cuantas):
    codigo, texto = verificar(armar(f"pruebas{i}", con(pruebas=prueba)))
    bien = codigo == 1 and texto.endswith(f"Para revisar: {cuantas}.\n") and "FALLA" not in texto.split("== Tus pruebas")[0]
    return bien, f"rechaza las pruebas: {nombre}", texto


with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as grupo:
    tareas = [grupo.submit(caso_acepta, i, n, d) for i, (n, d) in enumerate(ACEPTA.items())]
    tareas += [grupo.submit(caso_app, i, n, d) for i, (n, d) in enumerate(MAL_APP.items())]
    tareas += [grupo.submit(caso_pruebas, i, n, *d) for i, (n, d) in enumerate(MAL_PRUEBAS.items())]
    for tarea in tareas:
        bien, texto, detalle = tarea.result()
        pedir(bien, texto if bien else texto + "\n" + detalle)

if problemas:
    print("\nPara corregir:")
    for problema in problemas:
        print("-", problema.splitlines()[0])
    sys.exit(1)
print("\nTodo bien.")
