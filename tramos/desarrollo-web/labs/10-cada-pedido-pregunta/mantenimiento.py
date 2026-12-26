"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Prueba el código que publican los textos de clases/10-cada-pedido-pregunta, sin copiarlo
acá, y compara las salidas publicadas con las de esta corrida.
Uso, con el Python del entorno: mantenimiento.py <orden> [argumentos]. Lo llama probar.sh.
"""
import ast
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CLASE = AQUI.parents[1] / "clases/10-cada-pedido-pregunta"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def bloques(archivo, lenguaje="python"):
    texto = (CLASE / archivo).read_text(encoding="utf-8")
    return [textwrap.dedent(b) for b in re.findall(rf"^ *```{lenguaje}\n(.*?)^ *```", texto, re.S | re.M)]


def bloque(archivo, comienzo):
    encontrados = [b for b in bloques(archivo) if b.lstrip().startswith(comienzo)]
    if not encontrados:
        falla(f"{archivo} no tiene un bloque que empiece con {comienzo}")
    return encontrados[0]


def nombre_de(nodo):
    if isinstance(nodo, ast.Assign):
        return getattr(nodo.targets[0], "id", None)
    return getattr(nodo, "name", None)


def poner(ruta, codigo):
    """Reemplaza en `ruta` cada función o variable que define `codigo`, esté donde esté."""
    for nuevo in ast.parse(codigo).body:
        lineas = ruta.read_text(encoding="utf-8").splitlines(keepends=True)
        viejos = [n for n in ast.walk(ast.parse("".join(lineas)))
                  if isinstance(n, (ast.Assign, ast.FunctionDef)) and nombre_de(n) == nombre_de(nuevo)]
        if len(viejos) != 1:
            falla(f"{nombre_de(nuevo)} está {len(viejos)} veces en {ruta.name}")
        viejo = viejos[0]
        texto = "\n".join(codigo.splitlines()[nuevo.lineno - 1:nuevo.end_lineno]) + "\n"
        lineas[viejo.lineno - 1:viejo.end_lineno] = [textwrap.indent(texto, " " * viejo.col_offset)]
        ruta.write_text("".join(lineas), encoding="utf-8")


def cambiar(ruta, antes, despues):
    texto = ruta.read_text(encoding="utf-8")
    if antes not in texto:
        falla(f"no encontré en {ruta.name}: {antes}")
    ruta.write_text(texto.replace(antes, despues, 1), encoding="utf-8")


def resolver(carpeta, archivo="solucion-practica.md", hasta=5):
    """Deja en `carpeta` la solución publicada, hasta el final de esa parte."""
    pruebas = []
    poner(carpeta / "tabla.py", bloque(archivo, "TABLA"))
    if hasta >= 2:
        detalle = carpeta / "templates/detalle.html"
        condicion = "puede_cambiar" if hasta >= 4 else 'persona.rol == "mantenimiento"'
        cambiar(detalle, "      <form", f"      {{% if {condicion} %}}\n      <form")
        cambiar(detalle, "</form>\n", "</form>\n      {% endif %}\n")
    if hasta >= 3:
        poner(carpeta / "permisos.py", bloque(archivo, "def puede(persona, accion, arreglo=None)"))
        pruebas.append(bloque(archivo, "def test_funcion"))
    if hasta >= 4:
        for nombre in ("pedir_arreglo", "ver_lista", "ver_arreglo"):
            poner(carpeta / "app.py", bloque(archivo, f"def {nombre}"))
        pruebas.append(bloque(archivo, "def test_pedidos"))
    if hasta >= 5:
        poner(carpeta / "permisos.py", bloque(archivo, "RUTAS"))
        poner(carpeta / "app.py", bloque(archivo, "def controlar"))
        pruebas.append(bloque(archivo, "def test_ruta_que_no_figura"))
    agregar_pruebas(carpeta, pruebas)


def agregar_pruebas(carpeta, pruebas):
    cuerpo = "".join("\n" + textwrap.indent(prueba, "    ") for prueba in pruebas)
    cambiar(carpeta / "pruebas.py", '\n\nif __name__', cuerpo + '\n\nif __name__')


def copia(tmp, desde=None):
    carpeta = Path(tmp) / "trabajo"
    shutil.copytree(desde or TRABAJO, carpeta, ignore=shutil.ignore_patterns(".venv", "__pycache__", "*.db"))
    return carpeta


def inicial(tmp):
    return copia(tmp, AQUI / "inicial")


def correr(carpeta, *orden):
    return subprocess.run([sys.executable, "-B", *orden], cwd=carpeta, text=True, encoding="utf-8",
                          env={**os.environ, "TRABAJO": str(carpeta), "PYTHONIOENCODING": "utf-8"},
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def fallas_de(carpeta):
    salida = correr(carpeta, "pruebas.py").stdout
    if "ERROR:" in salida or "Traceback" in salida and "AssertionError" not in salida:
        falla(f"las pruebas se cortaron\n{salida}")
    return re.findall(r"^FAIL: (\w+) .*?(?:\((quien.*)\))?$", salida, re.M), salida.strip().splitlines()[-1]


def etapas():
    """Cuántas filas fallan en cada parte, como dice la solución."""
    for archivo in ("solucion-practica.md", "solucion-practica.en.md"):
        funcion, pedidos = bloque(archivo, "def test_funcion"), bloque(archivo, "def test_pedidos")
        ruta = bloque(archivo, "def test_ruta_que_no_figura")
        for hasta, pruebas, espera in (
                (2, [funcion], {"test_funcion": 15}),
                (3, [pedidos], {"test_pedidos": 10, "test_lista": 1}),
                (4, [], {"test_pedidos": 3}),
                (4, [ruta], {"test_pedidos": 3, "test_ruta_que_no_figura": 1}),
                (5, [], {})):
            with tempfile.TemporaryDirectory() as tmp:
                carpeta = inicial(tmp)
                resolver(carpeta, archivo, hasta)
                if pruebas:
                    agregar_pruebas(carpeta, pruebas)
                fallan, final = fallas_de(carpeta)
            cuenta = {}
            for prueba, _ in fallan:
                cuenta[prueba] = cuenta.get(prueba, 0) + 1
            print(f"{archivo}, parte {hasta}: {final}")
            print(*[f"   {prueba} {fila}" for prueba, fila in fallan if hasta >= 3], sep="\n")
            if cuenta != espera:
                falla(f"se esperaba {espera} y llegó {cuenta}")




def con_contactos(carpeta):
    """Suma la ruta de la parte 5, tal como la publica la práctica."""
    ruta = bloque("practica.md", '@app.get("/contactos")')
    if ruta != bloque("practica.en.md", '@app.get("/contactos")'):
        falla("la ruta de contactos no es la misma en los dos idiomas")
    cambiar(carpeta / "app.py", "\n    return app\n", "\n" + textwrap.indent(ruta, "    ") + "\n    return app\n")


NO_VE = 'if not encontrados or not puede(persona, "ver", encontrados[0]):'
FILTRO = '                if puede(persona, "ver", arreglo)]\n'
app, permisos, tabla, detalle, pruebas = "app.py", "permisos.py", "tabla.py", "templates/detalle.html", "pruebas.py"

VALIDAS = {
    "la ruta de contactos quedó, sin figurar": [con_contactos],
    "contactos, con una acción nueva de mantenimiento": [
        con_contactos, (permisos, '    "entrar": PUBLICA,\n', '    "entrar": PUBLICA,\n    "ver_contactos": "ver_contactos",\n'),
        (permisos, '("listar", "ver", "cambiar_estado")', '("listar", "ver", "cambiar_estado", "ver_contactos")')],
    "primero la sesión, después la lista": [
        (app, '        if accion is None:\n', '        if accion != PUBLICA:\n            sesiones.con_sesion()\n        if accion is None:\n'),
        (pruebas, '("nadie", "vive", "mantenimiento"):\n                self', '("vive", "mantenimiento"):\n                self')],
    "la plantilla pregunta por el rol": [(detalle, "puede_cambiar", 'persona.rol == "mantenimiento"')],
    "la lista filtra en la consulta": [(app, FILTRO, '                if persona["rol"] == "mantenimiento" or arreglo["creado_por"] == persona["id"]]\n')],
    "puede con un diccionario de reglas": [(permisos, '    if persona["rol"] == "mantenimiento":\n        return accion in ("listar", "ver", "cambiar_estado")\n',
                                            '    siempre = {"mantenimiento": {"listar", "ver", "cambiar_estado"}}\n    if accion in siempre.get(persona["rol"], ()):\n        return True\n')],
    "puede devuelve None en vez de False": [(permisos, "            return arreglo[\"creado_por\"] == persona[\"id\"]\n    return False\n",
                                             "            return arreglo[\"creado_por\"] == persona[\"id\"]\n"),
                                            (pruebas, "self.assertEqual(puede(", "self.assertEqual(bool(puede("), (pruebas, "cual)), esperado)", "cual))), esperado)")],
    "salir, marcada como pública": [(permisos, '"salir": "salir"', '"salir": PUBLICA')],
    "in en vez de get": [(app, "        accion = RUTAS.get(request.endpoint)\n        if accion is None:\n",
                          "        if request.endpoint not in RUTAS:\n"),
                         (app, "        if accion == PUBLICA:\n", "        accion = RUTAS[request.endpoint]\n        if accion == PUBLICA:\n")],
    "RUTAS.keys()": [(app, "        if accion is None:\n", "        if request.endpoint not in RUTAS.keys():\n")],
    "list(RUTAS)": [(app, "        if accion is None:\n", "        if request.endpoint not in list(RUTAS):\n")],
    "RUTAS.items()": [(app, "        accion = RUTAS.get(request.endpoint)\n",
                       "        accion = None\n        for nombre, suya in RUTAS.items():\n"
                       "            if nombre == request.endpoint:\n                accion = suya\n")],
    "el 404 nombra el número": [(app, "abort(404, description=NO_ESTA)", 'abort(404, description=f"No hay un arreglo {numero}.")')],
    "mira el estado antes que el permiso, igual para todos": [
        (app, '        pedir_arreglo(persona, "cambiar_estado", numero)\n        nuevo = request.form.get("estado")\n',
         '        nuevo = request.form.get("estado")\n'),
        (app, '        base.guardar("UPDATE', '        pedir_arreglo(persona, "cambiar_estado", numero)\n        base.guardar("UPDATE')],
    "filas de la tabla en otro orden": [(tabla, '    ("nadie", "listar", None, False, 303),\n', ""),
                                        (tabla, '    ("vive", "listar"', '    ("nadie", "listar", None, False, 303),\n    ("vive", "listar"')],
}
INVALIDAS = {
    "tabla sin completar": [(tabla, '"vive", "ver", "ajeno", False, 404', '"vive", "ver", "ajeno", FALTA, FALTA')],
    "tabla: 403 por uno ajeno": [(tabla, '"vive", "ver", "ajeno", False, 404', '"vive", "ver", "ajeno", False, 403')],
    "tabla: 404 por el propio": [(tabla, '"cambiar_estado", "propio", False, 403', '"cambiar_estado", "propio", False, 404')],
    "tabla: falta una fila": [(tabla, '    ("vive", "ver", "ajeno", False, 404),\n', "")],
    "función: deja pasar lo no previsto": [(permisos, "\n    return False\n", '\n    return persona["rol"] != "agente"\n')],
    "función: mantenimiento, todo menos cargar": [(permisos, '    if persona["rol"] == "mantenimiento":\n        return accion in ("listar", "ver", "cambiar_estado")\n',
                                          '    if persona["rol"] == "mantenimiento":\n        return accion != "cargar"\n')],
    "función: el propio, de cualquier rol": [(permisos, '    if persona["rol"] == "vive":\n', '    if accion == "ver" and arreglo and arreglo["creado_por"] == persona["id"]:\n        return True\n    if persona["rol"] == "vive":\n')],
    "función: no cuida None": [(permisos, "    if persona is None:\n        return False\n", "")],
    "no pregunta si puede ver": [(app, NO_VE, "if not encontrados:")],
    "el 404 ajeno tiene otro texto": [(app, NO_VE, 'if encontrados and not puede(persona, "ver", encontrados[0]):\n        abort(404, description="Ese arreglo no es tuyo.")\n    if not encontrados:')],
    "la lista muestra todos": [(app, FILTRO, "                ]\n")],
    "guarda antes de preguntar": [(app, '        pedir_arreglo(persona, "cambiar_estado", numero)\n', ""),
                                  (app, "        return redirect(f\"/arreglos/{numero}\", 303)\n\n    return", '        pedir_arreglo(persona, "cambiar_estado", numero)\n        return redirect(f"/arreglos/{numero}", 303)\n\n    return')],
    "el formulario quedó a la vista": [(detalle, "{% if puede_cambiar %}", "{% if persona %}")],
    "sin control": [(app, "        if request.endpoint is None:\n            return None\n", "        return None\n")],
    "el control deja pasar lo que no figura": [(app, '            abort(403, description="Esta ruta no tiene un permiso asignado.")\n', "            return None\n")],
    "el control tapa el 404": [(app, "        if request.endpoint is None:\n            return None\n", "")],
    "el control no pregunta la acción": [(app, "        if accion not in SOBRE_UN_ARREGLO and not puede(persona, accion):\n", "        if False:\n")],
    "falta static": [(permisos, '    "static": PUBLICA,\n', "")],
    "la página del formulario, con una acción inventada": [(permisos, '"ver_formulario": "cargar"', '"ver_formulario": "ver_formulario"')],
    "la página del formulario no figura": [(permisos, '    "ver_formulario": "cargar",\n', "")],
    "la página del formulario, pública": [(permisos, '"ver_formulario": "cargar"', '"ver_formulario": PUBLICA')],
    "la página del formulario, con listar": [(permisos, '"ver_formulario": "cargar"', '"ver_formulario": "listar"')],
    "contactos, marcada como pública": [con_contactos, (permisos, '    "entrar": PUBLICA,\n', '    "entrar": PUBLICA,\n    "ver_contactos": PUBLICA,\n')],
    "pruebas: solo la función": [(pruebas, "    def test_pedidos", "    def otra_cosa")],
    "pruebas: la lista no se mira": [(pruebas, "    def test_lista", "    def otra_cosa")],
    "pruebas: nadie mira la ruta nueva": [(pruebas, "    def test_ruta_que_no_figura", "    def otra_cosa")],
    "pruebas: lo esperado sale de puede": [
        (pruebas, "el_arreglo(quien, cual)), esperado)", "el_arreglo(quien, cual)), puede(la_persona(quien), accion, el_arreglo(quien, cual)))"),
        (pruebas, "(codigo, esperado)", "(resultado.codigo, puede(la_persona(quien), accion, el_arreglo(quien, cual)))")],
    "pruebas: solo los sí": [(pruebas, "        for quien, accion, cual, esperado, _ in TABLA:", "        for quien, accion, cual, esperado, _ in [f for f in TABLA if f[3]]:"),
                             (pruebas, "        for quien, accion, cual, esperado, codigo in TABLA:", "        for quien, accion, cual, esperado, codigo in [f for f in TABLA if f[3]]:")],
    "pruebas: solo los no": [(pruebas, "        for quien, accion, cual, esperado, _ in TABLA:", "        for quien, accion, cual, esperado, _ in [f for f in TABLA if not f[3]]:"),
                             (pruebas, "        for quien, accion, cual, esperado, codigo in TABLA:", "        for quien, accion, cual, esperado, codigo in [f for f in TABLA if not f[3]]:")],
    "error de sintaxis": [(permisos, "def puede(persona, accion, arreglo=None):", "def puede(persona, accion, arreglo=None)")],
}


def revisar_variante(cambios):
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = copia(tmp)
        for cambio in cambios:
            if callable(cambio):
                cambio(carpeta)
            else:
                cambiar(carpeta / cambio[0], *cambio[1:])
        return correr(carpeta, str(AQUI / "laboratorio.py"), "revisar")


def variantes():
    mal = []
    casos = [(nombre, cambios, sale) for grupo, sale in ((VALIDAS, 0), (INVALIDAS, 1)) for nombre, cambios in grupo.items()]
    with ThreadPoolExecutor(min(4, os.cpu_count() or 1)) as grupo:  # cada una, en su propia carpeta
        resultados = list(grupo.map(revisar_variante, [cambios for _, cambios, _ in casos]))
    for (nombre, _, sale), salida in zip(casos, resultados):
        motivo = [renglon for renglon in salida.stdout.splitlines() if renglon.startswith("falta")]
        print("rechaza" if sale else "acepta ", nombre, *motivo[:1], sep=" | ")
        if salida.returncode != sale or "Traceback" in salida.stdout or len(motivo) != sale:
            mal.append(nombre)
            print(f"^^^ MAL: salió con {salida.returncode}\n{salida.stdout}")
    if mal:
        falla(f"variantes: {mal}")


class Servidor:
    """El servidor de la práctica, con el comando que publica la clase."""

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
            falla("el servidor no arrancó\n" + self.registro())

    def registro(self):
        # Con os.pread, y no con seek: el servidor escribe desde esa misma posición, y si se mueve pisa lo anterior.
        texto = os.pread(self.archivo.fileno(), os.fstat(self.archivo.fileno()).st_size, 0).decode("utf-8")
        return texto

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.proceso.terminate()
        self.proceso.wait()


def contrastar(archivos, publicadas):
    """Cada salida tiene que estar, igual, en cada archivo. Si no, la muestra."""
    mal = False
    for nombre, salida in publicadas.items():
        salida = "\n".join(renglon.rstrip() for renglon in salida.strip().splitlines())
        print(f"--- {nombre}\n{salida}")
        for archivo in archivos:
            if salida not in (CLASE / archivo).read_text(encoding="utf-8"):
                mal = True
                print(f"^^^ NO COINCIDE con {archivo}")
    if mal:
        falla("hay salidas publicadas que no son las de esta corrida")


CAMBIO = ("rsolis", "POST", "/arreglos/7/estado", "estado=en_curso")


def salidas(puerto):
    os.environ["PUERTO"] = puerto
    publicadas = {}

    def pedidos(hasta, contactos, *lista):
        with tempfile.TemporaryDirectory() as tmp:
            carpeta = inicial(tmp)
            resolver(carpeta, hasta=hasta)
            if contactos:
                con_contactos(carpeta)
            base = correr(carpeta, "crear_base.py")
            if base.returncode or "personas: 4, arreglos: 5" not in base.stdout:
                falla(base.stdout)
            if correr(carpeta, "crear_base.py").returncode != 1 or correr(carpeta, "crear_base.py", "--de-nuevo").returncode:
                falla("crear_base.py no cuidó la base que ya estaba")
            with Servidor(carpeta, puerto):
                return "\n\n".join(correr(carpeta, "pedir.py", *pedido).stdout.strip() for pedido in lista)

    publicadas["parte 2"] = pedidos(2, False, CAMBIO, ("rsolis", "GET", "/arreglos/7"))
    publicadas["parte 4"] = pedidos(4, False, CAMBIO, ("rsolis", "GET", "/arreglos/13"), ("rsolis", "GET", "/arreglos/99"))
    contactos = [(quien, "GET", "/contactos") for quien in ("nadie", "taller")]
    publicadas["parte 5, sin el control"] = pedidos(4, True, contactos[0])
    publicadas["parte 5, con el control"] = pedidos(5, True, *contactos, ("nadie", "GET", "/no-existe"))
    print(pedidos(5, True, ("nadie", "GET", "/static/estilos.css"), ("nadie", "GET", "/arreglos"), ("rsolis", "GET", "/arreglos"),
                  ("agente", "GET", "/arreglos"), ("taller", "GET", "/arreglos/7")))
    contrastar(["practica.md", "practica.en.md"], publicadas)


def caso():
    """La academia de la parte 6: el código dado y el corregido, en los dos idiomas."""
    from flask import Flask, abort, redirect, render_template_string, request
    personas = {"Tomás": {"id": 1, "rol": "estudiante"}, "Lara": {"id": 2, "rol": "estudiante"},
                "Ciro": {"id": 3, "rol": "docente"}, "Berta": {"id": 4, "rol": "direccion"},
                "Otra": {"id": 5, "rol": "docente"}, None: None}
    informes = {31: {"id": 31, "estudiante_id": 1, "docente_id": 3}, 32: {"id": 32, "estudiante_id": 2, "docente_id": 3}}
    pedidos = [("Tomás", "GET", "/informes/31", 200, 200), ("Tomás", "GET", "/informes/32", 404, 404),
               ("Tomás", "GET", "/informes/32/imprimir", 200, 404), ("Tomás", "POST", "/informes/32", 403, 404),
               ("Tomás", "POST", "/informes/31", 403, 403), ("Berta", "POST", "/informes/31", 303, 403),
               ("Berta", "GET", "/planilla", 403, 403), (None, "GET", "/informes/31", 303, 303),
               # De acá para abajo no están en la consigna: comprueban que el cambio no cierre de más.
               ("Tomás", "GET", "/informes/31/imprimir", 200, 200), ("Berta", "GET", "/informes/32/imprimir", 200, 200),
               ("Ciro", "POST", "/informes/32", 303, 303), ("Otra", "GET", "/informes/31", 404, 404),
               ("Otra", "GET", "/informes/31/imprimir", 200, 404), ("Tomás", "GET", "/informes/99/imprimir", 404, 404)]
    for final in (".md", ".en.md"):
        dado = [b for b in bloques("practica" + final) if "informe" in b][0]
        corregido = [b for b in bloques("solucion-practica" + final) if "informe" in b][0]
        for cual, codigo in ((3, dado), (4, dado + "\n\n" + corregido)):
            app = Flask("academia")
            quien, guardados = [None], []
            if cual == 4:  # las rutas corregidas reemplazan a las dadas, no se suman
                nombres = {n.name for n in ast.parse(corregido).body}
                partes = [n for n in ast.parse(dado).body if nombre_de(n) not in nombres]
                codigo = "\n\n".join(textos(dado, partes)) + "\n\n" + corregido
            espacio = {"app": app, "abort": abort, "redirect": redirect, "request": request, "PUBLICA": "publica",
                       "persona_actual": lambda: personas[quien[0]], "buscar": informes.get, "todos": informes.values,
                       "guardar": lambda informe, datos: guardados.append(informe["id"]),
                       "render_template": lambda nombre, **datos: render_template_string("página")}
            exec(codigo, espacio)
            for fila in pedidos:
                quien[0], antes = fila[0], len(guardados)
                llego = app.test_client().open(fila[2], method=fila[1]).status_code
                if llego != fila[cual] or (len(guardados) > antes) != (fila[1] == "POST" and fila[cual] == 303):
                    falla(f"{final} {fila}: {llego}")
                print("bien", final, "dado" if cual == 3 else "corregido", *fila[:3], llego)


def lecturas():
    """Los ejemplos de la sala de ensayo y la pregunta abierta, en los dos idiomas."""
    from flask import Flask, abort, redirect, request
    banda, otra, sala = {"id": 1, "rol": "banda"}, {"id": 2, "rol": "banda"}, {"id": 3, "rol": "sala"}
    reservas = {40: {"id": 40, "pedida_por": 1}, 41: {"id": 41, "pedida_por": 2}}
    for final in (".md", ".en.md"):
        quien = [None]
        app = Flask("sala")
        espacio = {"app": app, "abort": abort, "redirect": redirect, "request": request, "PUBLICA": "publica",
                   "buscar": reservas.get, "persona_actual": lambda: quien[0], "todas_las_bandas": lambda: [],
                   "render_template": lambda *_, **__: "teléfonos"}
        exec(bloque("lectura-1" + final, "def puede"), espacio)
        exec(bloque("lectura-2" + final, "def pedir_reserva"), espacio)
        exec(bloque("lectura-3" + final, '@app.get("/telefonos")'), espacio)
        app.add_url_rule("/entrar", "entrar", lambda: "x")
        app.add_url_rule("/reservas/<int:numero>", "ver_reserva",
                         lambda numero: str(espacio["pedir_reserva"](quien[0], "ver", numero)["id"]))
        app.add_url_rule("/reservas/<int:numero>/confirmar", "confirmar_reserva", methods=["POST"],
                         view_func=lambda numero: str(espacio["pedir_reserva"](quien[0], "confirmar", numero)["id"]))
        app.add_url_rule("/reservas/<int:numero>/imprimir", "imprimir_reserva", lambda numero: str(reservas[numero]["id"]))
        if app.test_client().get("/telefonos").status_code != 200:
            falla("sin el control, /telefonos no contestó 200")
        app = espacio["app"] = Flask("sala2")  # una aplicación que ya atendió no acepta cambios
        exec(bloque("lectura-3" + final, "RUTAS"), espacio)
        espacio["RUTAS"]["imprimir_reserva"] = "ver"
        exec(bloque("lectura-3" + final, '@app.get("/telefonos")'), espacio)
        for ruta, nombre, accion in (("", "ver_reserva", "ver"), ("/confirmar", "confirmar_reserva", "confirmar")):
            app.add_url_rule(f"/reservas/<int:numero>{ruta}", nombre, methods=["GET", "POST"],
                             view_func=lambda numero, accion=accion: str(espacio["pedir_reserva"](quien[0], accion, numero)["id"]))
        app.add_url_rule("/reservas/<int:numero>/imprimir", "imprimir_reserva", lambda numero: str(reservas[numero]["id"]))
        for persona, ruta, espera in (
                (None, "/telefonos", 403), (sala, "/telefonos", 403), (None, "/no-existe", 404), (None, "/reservas/40", 303),
                (banda, "/reservas/40", 200), (banda, "/reservas/41", 404), (banda, "/reservas/99", 404),
                (banda, "/reservas/40/confirmar", 403), (banda, "/reservas/41/confirmar", 404), (sala, "/reservas/41/confirmar", 200),
                ({"id": 9, "rol": "equipos"}, "/reservas/40", 404), (banda, "/reservas/41/imprimir", 200), (None, "/static/x.css", 403)):
            quien[0] = persona
            llego = app.test_client().get(ruta).status_code
            if llego != espera:
                falla(f"lecturas {final}: {persona} {ruta}: {llego}, no {espera}")
            print("bien lectura", final, persona and persona["rol"], ruta, llego)
        if espacio["puede"](otra, "ver", reservas[40]) or not espacio["puede"](banda, "pedir") or espacio["puede"](sala, "pedir"):
            falla("la función de la lectura 1 no coincide con su tabla")
        datos = json.loads((CLASE / f"autoevaluacion{final[:-2]}json").read_text(encoding="utf-8"))["preguntas"]
        abierta = datos["final-6"] if isinstance(datos, dict) else datos[-1]
        codigo = re.search(r"```python\n(.*?)```", abierta["enunciado"], re.S)[1]
        for nombre, persona, espera in (("Abril", {"id": 1, "rol": "lee"}, 303), ("Bruno", {"id": 2, "rol": "lee"}, 403),
                                        ("Inés", {"id": 3, "rol": "coordina"}, 303)):
            club, borradas = Flask("club"), []
            exec(codigo, {"app": club, "abort": abort, "redirect": redirect, "PUBLICA": "publica",
                          "buscar": lambda numero: {"id": numero, "autor_id": 1}, "borrar": borradas.append,
                          "persona_actual": lambda persona=persona: persona})
            llego = club.test_client().post("/notas/5/borrar").status_code
            if llego != espera or len(borradas) != 1:
                falla(f"final-6, {nombre}: {llego}, borradas {len(borradas)}")
            print("bien final-6", final, nombre, llego, "borrada")


def error():
    """Las pruebas mínimas del error plantado."""
    def pedir_en(carpeta, *pedidos):
        guion = ("import apoyo\nwith apoyo.aplicacion() as app:\n"
                 f"    print(*[apoyo.pedir(app, *p).status_code for p in {pedidos!r}])")
        return correr(carpeta, "-c", guion).stdout.strip()

    with tempfile.TemporaryDirectory() as tmp:  # 2 y 5
        carpeta = copia(tmp)
        cambiar(carpeta / app, "\n    return app\n", '\n    @app.get("/arreglos/<int:numero>/imprimir")\n'
                '    def imprimir(numero):\n        return base.filas("SELECT * FROM arreglos WHERE id = ?", (numero,))[0]["titulo"]\n'
                '\n    return app\n')
        cambiar(carpeta / permisos, '    "entrar": PUBLICA,\n', '    "entrar": PUBLICA,\n    "imprimir": "ver",\n')
        llego = pedir_en(carpeta, ("vive", "POST", "/arreglos/7/estado", {"estado": "cerrado"}),
                         ("vive", "GET", "/arreglos/13/imprimir"), ("vive", "GET", "/arreglos/13"))
        print("error 2 y 5:", llego)
        if llego != "403 200 404":
            falla("el error plantado, 2 o 5")
    with tempfile.TemporaryDirectory() as tmp:  # 7
        carpeta = copia(tmp)
        cambiar(carpeta / app, 'pedir_arreglo(persona, "ver", numero)',
                'base.filas("SELECT * FROM arreglos WHERE id = ?", (numero,))[0]')
        llego = pedir_en(carpeta, ("vive", "GET", "/arreglos/13"))
        fallan, final = fallas_de(carpeta)
        print("error 7:", llego, final, sorted({prueba for prueba, _ in fallan}))
        if llego != "200" or [prueba for prueba, _ in fallan] != ["test_pedidos"] * 3:
            falla("el error plantado, 7")
    with tempfile.TemporaryDirectory() as tmp:  # 9
        carpeta = copia(tmp)
        cambiar(carpeta / permisos, '("listar", "ver", "cambiar_estado")', '("listar", "ver", "cambiar_estado", "cargar")')
        cambiar(carpeta / tabla, '("mantenimiento", "cargar", None, False, 403)', '("mantenimiento", "cargar", None, True, 303)')
        fallan, final = fallas_de(carpeta)
        print("error 9:", final)
        if fallan:
            falla("el error plantado, 9")


def textos(codigo, nodos):
    lineas = codigo.splitlines()
    for nodo in nodos:
        desde = min([nodo.lineno] + [d.lineno for d in getattr(nodo, "decorator_list", [])])
        yield "\n".join(lineas[desde - 1:nodo.end_lineno])


def navegador(puerto):
    """Entra con Chrome, sin ventana, y mira si está el formulario. Con WebDriver."""
    carpeta_driver = os.environ.get("CHROMEWEBDRIVER")
    driver = shutil.which("chromedriver", path=carpeta_driver) or shutil.which("chromedriver")
    if not driver:
        print("Sin chromedriver: esta parte no se probó.")
        return
    puerto_driver = str(int(puerto) + 1)  # el servidor usa «puerto»

    def orden(metodo, ruta, datos=None):
        cuerpo = None if datos is None else json.dumps(datos).encode()
        pedido = urllib.request.Request(f"http://127.0.0.1:{puerto_driver}{ruta}", cuerpo,
                                        {"Content-Type": "application/json"}, method=metodo)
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
        for hasta, usuario, formularios, enlaces in ((1, "rsolis", 1, 5), (2, "rsolis", 0, 5), (5, "rsolis", 0, 2), (5, "taller", 1, 5)):
            opciones = {"args": ["--headless=new", "--no-sandbox"]}
            sesion = orden("POST", "/session", {"capabilities": {"alwaysMatch": {"goog:chromeOptions": opciones}}})
            raiz = f"/session/{sesion['sessionId']}"

            def ejecutar(guion, *args):
                return orden("POST", raiz + "/execute/sync", {"script": guion, "args": list(args)})

            def abrir(ruta):
                orden("POST", raiz + "/url", {"url": f"http://127.0.0.1:{puerto}{ruta}"})

            with tempfile.TemporaryDirectory() as tmp:
                carpeta = inicial(tmp)
                resolver(carpeta, hasta=hasta)
                correr(carpeta, "crear_base.py")
                with Servidor(carpeta, puerto):
                    abrir("/entrar")
                    ejecutar("usuario.value = arguments[0]; clave.value = arguments[1]", usuario, "solo-para-practicar")
                    boton = orden("POST", raiz + "/element", {"using": "css selector", "value": "main button"})
                    orden("POST", f"{raiz}/element/{next(iter(boton.values()))}/click", {})
                    for _ in range(50):
                        if ejecutar("return location.pathname") == "/arreglos":
                            break
                        time.sleep(0.1)
                    visto = (ejecutar("return document.querySelectorAll('tbody a').length"),
                             ejecutar("return getComputedStyle(document.querySelector('table')).borderCollapse"))
                    abrir("/arreglos/7")
                    hay = ejecutar("return document.querySelectorAll('form[action$=\"/estado\"]').length")
                    galleta = ejecutar("return document.cookie")
            orden("DELETE", raiz)
            print("Chrome", sesion["capabilities"]["browserVersion"], f"parte {hasta}", usuario, visto, hay, repr(galleta))
            if (visto, hay, galleta) != ((enlaces, "collapse"), formularios, ""):
                falla("el navegador muestra otra cosa")
    finally:
        proceso.terminate()
        proceso.wait()


if __name__ == "__main__":
    orden_pedida, *resto = sys.argv[1:]
    if orden_pedida == "resolver":
        resolver(TRABAJO, *resto)
    else:
        {"variantes": variantes, "etapas": etapas, "salidas": salidas, "caso": caso, "lecturas": lecturas, "error": error,
         "navegador": navegador}[orden_pedida](*resto)
