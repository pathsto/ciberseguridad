"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Prueba el código que publican los textos de clases/07-formularios-decide-el-servidor,
sin copiarlo acá, y compara las salidas publicadas con las de esta corrida.
Uso, con el Python del entorno: mantenimiento.py <orden> [argumentos]. Lo llama probar.sh.
"""
import json
import os
import re
import shutil
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CLASE = AQUI.parents[1] / "clases/07-formularios-decide-el-servidor"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
PUERTO = "8057"
SITIO = f"http://127.0.0.1:{PUERTO}"

TABLA = """\
sin 1 | entra | 200 | nada
sin 2 | entra | 200 | nada
sin 3 | entra | 200 | nada
sin 4 | no entra | 500 | base
sin 5 | entra | 200 | nada
sin 6 | entra | 200 | nada
sin 7 | entra | 200 | nada
sin 8 | no entra | 500 | base
sin 9 | entra | 200 | nada
sin 10 | entra | 200 | nada
con 1 | 303 | 303 | 303 | nada
con 2 | 422 | 422 | no | navegador
con 3 | 422 | 422 | 422 | servidor
con 4 | 422 | 422 | no | navegador
con 5 | 303 | 303 | 303 | nada
con 6 | 422 | 422 | no | navegador
con 7 | 303 | 303 | 303 | nada
con 8 | 422 | 422 | no | navegador
con 9 | 303 | 303 | no | navegador
con 10 | 422 | 422 | no | navegador
sin reglas, programa | 8 | 8
con reglas, programa | 4 | 4
con reglas, pantalla | 3 | 3
"""


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def bloques(archivo, lenguaje):
    texto = (CLASE / archivo).read_text(encoding="utf-8")
    return re.findall(rf"```{lenguaje}\n(.*?)```", texto, re.S)


def uno(archivo, marca, lenguaje="python"):
    """El único bloque de ese archivo que contiene la marca."""
    hay = [b for b in bloques(archivo, lenguaje) if marca in b]
    if len(hay) != 1:
        falla(f"{archivo}: hay {len(hay)} bloques con {marca!r}")
    return hay[0]


def cambiar(ruta, patron, nuevo):
    texto, veces = re.subn(patron, lambda _: nuevo, ruta.read_text(encoding="utf-8"), flags=re.S)
    if veces != 1:
        falla(f"{ruta.name}: el lugar para la solución aparece {veces} veces")
    ruta.write_text(texto, encoding="utf-8")


def resolver_envios(carpeta, archivo):
    cambiar(carpeta / "envios.py", r"ENVIOS = \{.*\n\}\n", uno(archivo, "ENVIOS = {"))
    cambiar(carpeta / "enviar.py", r"def mandar\(.*?(?=\n\n\ndef main)", uno(archivo, "def mandar(").rstrip())


def resolver(carpeta, archivo="solucion-practica.md"):
    """Pone en `carpeta` la solución publicada."""
    resolver_envios(carpeta, archivo)
    cambiar(carpeta / "reglas.py", r"def revisar\(.*?(?=\n\n\nif __name__)", uno(archivo, "def revisar(").rstrip())
    cambiar(carpeta / "app.py", r'    @app\.post\("/arreglos"\)\n.*?(?=\n    return app\n)', uno(archivo, "def guardar():"))
    cambiar(carpeta / "templates/nuevo.html", r'        <p>\n          <label for="detalle">.*</select>\n        </p>\n',
            uno(archivo, "error-detalle", "html"))
    (carpeta / "envios.txt").write_text(TABLA, encoding="utf-8")


def revisar(carpeta):
    return subprocess.run([sys.executable, "-B", AQUI / "laboratorio.py", "revisar"], text=True, encoding="utf-8",
                          env={**os.environ, "TRABAJO": str(carpeta), "PYTHONIOENCODING": "utf-8"},
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


# --- Versiones válidas e inválidas ---

app, reglas, envios, enviar = "app.py", "reglas.py", "envios.py", "enviar.py"
nuevo, tabla = "templates/nuevo.html", "envios.txt"
GUARDA = "        numero = base.guardar(datos)\n        return redirect(f\"/arreglos/{numero}\", code=303)\n"
VUELVE = 'return render_template("nuevo.html", datos=datos, errores=errores, sectores=SECTORES), 422'
LISTA = 'if datos["sector"] not in SECTORES:'
ENVIO10 = '{"titulo": "Humedad en la pared", "detalle": "x" * 501, "sector": "Pasillo"}'
LEER = '        return respuesta.status, respuesta.headers.get("Location"), respuesta.read().decode("utf-8")'
FILAS = "sin reglas, programa | 8 | 8\ncon reglas, programa | 4 | 4\ncon reglas, pantalla | 3 | 3\n"

VALIDAS = {
    "a la lista": [(app, GUARDA, '        base.guardar(datos)\n        return redirect("/arreglos", code=303)\n')],
    "con url_for": [(app, "import Flask, abort, redirect, render_template, request",
                     "import Flask, abort, redirect, render_template, request, url_for"),
                    (app, 'redirect(f"/arreglos/{numero}", code=303)', 'redirect(url_for("ver_arreglo", numero=numero), 303)')],
    "vuelve request.form": [(app, "datos=datos, errores=errores", "datos=request.form, errores=errores")],
    "si no hay errores, primero": [(app, "        if errores:\n            " + VUELVE + "\n" + GUARDA,
                                    "        if not errores:\n            base.guardar(datos)\n"
                                    '            return redirect("/arreglos", 303)\n        ' + VUELVE + "\n")],
    "limpiar escrito de otra manera": [(reglas, 'formulario.get(campo, "")', '(formulario.get(campo) or "")')],
    "motivos con signos": [(reglas, '"Elegí un sector de la lista."', '"Elegí <uno> de la \\"lista\\" & listo."')],
    "un solo motivo por campo, en listas": [
        (reglas, "    errores = {}\n    if not datos[\"titulo\"]:",
         "    errores = {}\n    for campo, maximo in ((\"titulo\", 80), (\"detalle\", 500)):\n"
         "        if not 1 <= len(datos[campo]) <= maximo:\n"
         "            errores[campo] = f\"Usá de 1 a {maximo} caracteres.\"\n"
         "    if datos[\"sector\"] not in SECTORES:\n        errores[\"sector\"] = \"Elegí uno.\"\n    return errores\n"
         "    if not datos[\"titulo\"]:")],
    "el motivo antes del campo": [
        (nuevo, '          {% if errores.sector %}<strong class="error" id="error-sector">{{ errores.sector }}</strong>{% endif %}\n', ""),
        (nuevo, '          <label for="sector">Sector</label>\n',
         '          <label for="sector">Sector {% if errores.sector %}<em>Error: {{ errores.sector }}</em>{% endif %}</label>\n')],
    "opciones sin value": [(nuevo, '<option value="{{ sector }}" {% if', "<option {% if")],
    "resumen arriba, además": [(nuevo, '      <form method="post"', "      {% for m in errores.values() %}<p>{{ m }}</p>{% endfor %}\n      <form method=\"post\"")],
    "textarea con saltos": [(nuevo, ">{{ datos.detalle }}</textarea>", ">\n{{ datos.detalle }}\n</textarea>")],
    "code en vez de status": [(enviar, "respuesta.status", "getattr(respuesta, 'code', None) or respuesta.status")],
    "cerrar sin with": [(enviar, "    with respuesta:\n" + LEER,
                         '    html = respuesta.read().decode("utf-8")\n    respuesta.close()\n'
                         '    return respuesta.status, respuesta.headers["Location"], html')],
    "otro décimo, que entra": [
        (envios, ENVIO10, '{"titulo": "Cartel <SALIDA> caído", "detalle": "Estaba en\\r\\nla puerta.", "sector": "Garaje"}'),
        (tabla, "con 10 | 422 | 422 | no | navegador", "con 10 | 303 | 303 | 303 | nada"),
        (tabla, FILAS, "sin reglas, programa | 8 | 8\ncon reglas, programa | 5 | 5\ncon reglas, pantalla | 4 | 4\n")],
    "otro décimo, dos errores": [
        (envios, ENVIO10, '{"titulo": " ", "detalle": "  ", "sector": "Pasillo"}'),
        (tabla, "con 10 | 422 | 422 | no | navegador", "con 10 | 422 | 422 | 422 | servidor")],
    "octavo sin detalle": [(envios, '"detalle": "Es el tercero."', '"sector": "Entrada"')],
    "previsiones equivocadas": [(tabla, "sin 4 | no entra", "sin 4 | entra"), (tabla, "con 1 | 303", "con 1 | 200"),
                                (tabla, "programa | 8 | 8", "programa | 5 | 8")],
    "tabla escrita de otra manera": [(tabla, "sin 1 | entra | 200 | nada", "Sin 1|Entra|200|«Nada»|"),
                                     (tabla, "con 2 | 422 | 422 | no | navegador", "con  2 | 422 | 422 | NO | Navegador |")],
    "tabla en inglés": [(tabla, "sin 4 | no entra | 500 | base", "without 4 | stays out | 500 | database"),
                        (tabla, "con 1 | 303 | 303 | 303 | nada", "with 1 | 303 | 303 | 303 | nothing"),
                        (tabla, "con reglas, pantalla", "with rules, screen"),
                        (tabla, "sin reglas, programa", "without rules, program")],
}
INVALIDAS = {
    "302": [(app, ", code=303", "")],
    "200 con la página": [(app, GUARDA, '        base.guardar(datos)\n        return render_template("lista.html", arreglos=base.listar())\n')],
    "errores con 200": [(app, "sectores=SECTORES), 422", "sectores=SECTORES)")],
    "errores con 400": [(app, "sectores=SECTORES), 422", "sectores=SECTORES), 400")],
    "guarda antes de revisar": [(app, "        errores = revisar(datos)\n", "        numero = base.guardar(datos)\n        errores = revisar(datos)\n")],
    "revisa y no corta": [(app, "            " + VUELVE, "            pass")],
    "guarda lo que llegó y no lo limpio": [(app, "base.guardar(datos)", "base.guardar(request.form)")],
    "303 a un arreglo que no está": [(app, 'f"/arreglos/{numero}"', 'f"/arreglos/{numero + 1}"')],
    "303 al formulario": [(app, 'f"/arreglos/{numero}"', '"/arreglos/nuevo"')],
    "errores: redirige y pierde todo": [(app, VUELVE, 'return redirect("/arreglos/nuevo", code=303)')],
    "no devuelve los datos": [(app, "datos=datos, errores", "datos={}, errores")],
    "corchetes en limpiar": [(reglas, 'formulario.get(campo, "")', "formulario[campo]")],
    "sin strip": [(reglas, ".strip()", "")],
    "se frena en el primer error": [(reglas, '        errores["titulo"] = "Escribí qué hay que arreglar."\n',
                                     '        errores["titulo"] = "Escribí qué hay que arreglar."\n        return errores\n')],
    "80 no entra": [(reglas, '["titulo"]) > 80', '["titulo"]) >= 80')],
    "81 entra": [(reglas, '["titulo"]) > 80', '["titulo"]) > 81')],
    "sin máximo en el detalle": [(reglas, '["detalle"]) > 500', '["detalle"]) > 5000')],
    "prohíbe Sótano": [(reglas, LISTA, 'if datos["sector"] in ("", "Sótano"):')],
    "sector contenido en un texto": [(reglas, LISTA, 'if datos["sector"] not in " ".join(SECTORES) or not datos["sector"]:')],
    "rechaza el apóstrofo": [(reglas, 'if not datos["detalle"]:', 'if not datos["detalle"] or "\'" in datos["detalle"]:')],
    "rechaza todo": [(reglas, LISTA, "if True:")],
    "motivo vacío": [(reglas, '"Elegí un sector de la lista."', '""')],
    "devuelve una lista": [(reglas, "    return errores\n", "    return list(errores.values())\n")],
    "motivos solo arriba": [(nuevo, '          {% if errores.sector %}<strong class="error" id="error-sector">{{ errores.sector }}</strong>{% endif %}\n', ""),
                            (nuevo, '      <form method="post"', "      {% for m in errores.values() %}<p>{{ m }}</p>{% endfor %}\n      <form method=\"post\"")],
    "motivo en el campo de al lado": [(nuevo, ">{{ errores.titulo }}<", ">{{ errores.sector }}<"), (nuevo, ">{{ errores.sector }}</strong>{% endif %}\n        </p>\n        <p><button", ">{{ errores.titulo }}</strong>{% endif %}\n        </p>\n        <p><button")],
    "se pierde el detalle": [(nuevo, "{{ datos.detalle }}", "")],
    "se pierde el sector": [(nuevo, "{% if sector == datos.sector %}selected{% endif %}", "")],
    "selecciona cualquiera": [(nuevo, "{% if sector == datos.sector %}selected{% endif %}", "selected")],
    "|safe en el detalle": [(nuevo, "{{ datos.detalle }}", "{{ datos.detalle|safe }}")],
    "sin required": [(nuevo, 'rows="4" required', 'rows="4"')],
    "modo debug": [(app, "    return app\n", "    app.debug = True\n    return app\n")],
    "todas las interfaces": [(app, "    return app\n", '    return app\n\n\nif __name__ == "__main__":\n    create_app().run(host="0.0.0.0")\n')],
    "error de sintaxis en las reglas": [(reglas, "def revisar(datos):", "def revisar(datos)")],
    "mandar sigue el 303": [(enviar, "CLIENTE.open(", "urllib.request.urlopen(")],
    "mandar no atrapa el 422": [(enviar, "except urllib.error.HTTPError as error:\n        respuesta = error", "except ValueError as error:\n        respuesta = error")],
    "mandar pega los textos": [(enviar, "urlencode(campos).encode(\"ascii\")", '"&".join(f"{k}={v}" for k, v in campos.items()).encode("utf-8")')],
    "mandar hace un GET": [(enviar, "CLIENTE.open(direccion, data=cuerpo, timeout=10)", 'CLIENTE.open(direccion + "?" + cuerpo.decode(), timeout=10)')],
    "segundo sin campos": [(envios, '2: {"titulo": "", "detalle": "", "sector": ""}', "2: {}")],
    "tercero con dos errores": [(envios, '"detalle": "Se cayó una maceta."', '"detalle": ""')],
    "sexto de la lista": [(envios, "Sótano", "Patio")],
    "séptimo sin apóstrofo": [(envios, "D'Arco", "Arco")],
    "octavo vacío en vez de ausente": [(envios, '"detalle": "Es el tercero."}', '"detalle": "Es el tercero.", "sector": ""}')],
    "décimo repetido": [(envios, ENVIO10, '{"titulo": "", "detalle": "", "sector": ""}')],
    "código sin reglas que no llegó": [(tabla, "sin 8 | no entra | 500", "sin 8 | no entra | 422")],
    "sin reglas, frenó otro": [(tabla, "500 | base", "500 | nada")],
    "previsto vacío": [(tabla, "sin 1 | entra", "sin 1 | ")],
    "código con reglas que no llegó": [(tabla, "con 9 | 303 | 303", "con 9 | 303 | 422")],
    "la pantalla dejó": [(tabla, "con 4 | 422 | 422 | no | navegador", "con 4 | 422 | 422 | 303 | nada")],
    "frenó el servidor y no el navegador": [(tabla, "con 2 | 422 | 422 | no | navegador", "con 2 | 422 | 422 | no | servidor")],
    "la página no lo arma, y puso nada": [(tabla, "con 9 | 303 | 303 | no | navegador", "con 9 | 303 | 303 | no | nada")],
    "falta una línea": [(tabla, "con 7 | 303 | 303 | 303 | nada\n", "")],
    "cuenta de filas": [(tabla, "programa | 4 | 4", "programa | 4 | 5")],
}


def variantes():
    for grupo, sale in ((VALIDAS, 0), (INVALIDAS, 1)):
        for nombre, cambios in grupo.items():
            with tempfile.TemporaryDirectory() as tmp:
                carpeta = Path(tmp) / "trabajo"
                shutil.copytree(TRABAJO, carpeta, ignore=shutil.ignore_patterns(".venv", "*.db"))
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


# --- El código de los textos ---

def armar(codigo, esquema, nombre_tabla, plantillas, **mas):
    """Una aplicación con ese código, esa tabla y esas plantillas."""
    from flask import Flask, redirect, render_template, request
    tmp = tempfile.mkdtemp()
    (Path(tmp) / "templates").mkdir()
    for nombre, texto in plantillas.items():
        (Path(tmp) / f"templates/{nombre}.html").write_text(texto, encoding="utf-8")
    una = Flask("una", root_path=tmp)
    una.logger.disabled = True
    archivo = Path(tmp) / "una.db"
    conexion = sqlite3.connect(archivo)
    conexion.executescript(esquema)
    conexion.close()

    def guardar(*valores):
        columnas = list(valores[0]) if isinstance(valores[0], dict) else COLUMNAS[nombre_tabla]
        valores = list(valores[0].values()) if isinstance(valores[0], dict) else valores
        c = sqlite3.connect(archivo)
        try:
            with c:
                c.execute(f"INSERT INTO {nombre_tabla} ({', '.join(columnas)}) VALUES ({', '.join('?' * len(columnas))})", valores)
        finally:
            c.close()

    def filas():
        c = sqlite3.connect(archivo)
        try:
            return c.execute(f"SELECT * FROM {nombre_tabla}").fetchall()
        finally:
            c.close()

    exec(codigo, {"app": una, "request": request, "redirect": redirect, "render_template": render_template,
                  "guardar": guardar, **mas})
    una.filas = filas
    return una


COLUMNAS = {"reservas": ("nombre", "juego", "dias")}


def esperar(una, ruta, campos, codigo, suma, *partes):
    antes = len(una.filas())
    respuesta = una.test_client().post(ruta, data=campos)
    texto, sumo = respuesta.get_data(as_text=True), len(una.filas()) - antes
    if respuesta.status_code != codigo or sumo != suma or any(parte not in texto for parte in partes):
        falla(f"{ruta} {campos}: {respuesta.status_code}, {sumo} filas\n{texto}")
    print("bien", ruta, campos, codigo, f"+{suma}", *partes)


def lecturas():
    for final in (".md", ".en.md"):
        esquema = uno("lectura-1" + final, "CREATE TABLE", "sql")
        crudo = ('@app.post("/inscripciones")\ndef anotar():\n'
                 '    guardar({c: request.form.get(c) for c in ("nombre", "taller", "lugares")})\n    return "Listo"\n')
        sin = armar(crudo, esquema, "inscripciones", {})
        bien = {"nombre": "Nora", "taller": "Coro", "lugares": "2"}
        esperar(sin, "/inscripciones", {**bien, "lugares": "9"}, 500, 0, "Internal Server Error")
        esperar(sin, "/inscripciones", {**bien, "taller": "Buceo"}, 200, 1)
        esperar(sin, "/inscripciones", {**bien, "nombre": ""}, 200, 1)
        esperar(sin, "/inscripciones", {"taller": "Coro", "lugares": "2"}, 500, 0)

        codigo = uno("lectura-2" + final, "def limpiar") + "\n\n" + uno("lectura-2" + final, 'errores["taller"]')
        campo = uno("lectura-3" + final, "error-nombre", "html")
        con = armar(codigo + "\n\n" + uno("lectura-3" + final, "def anotar"), esquema, "inscripciones", {"nueva": campo})
        esperar(con, "/inscripciones", {**bien, "pagado": "si"}, 303, 1, "/inscripciones")
        esperar(con, "/inscripciones", {**bien, "nombre": "  D'Arco <b> "}, 303, 1)
        if con.filas()[-1][1:] != ("D'Arco <b>", "Coro", 2):
            falla(f"se guardó otra cosa: {con.filas()[-1]}")
        esperar(con, "/inscripciones", {**bien, "nombre": "   "}, 422, 0, 'aria-invalid="true"', 'id="error-nombre"')
        esperar(con, "/inscripciones", {**bien, "nombre": "D'Arco <b>", "lugares": "0"}, 422, 0, 'value="D&#39;Arco &lt;b&gt;"')
        esperar(con, "/inscripciones", {}, 422, 0)
        juego = {}
        exec(codigo, juego)
        if sorted(juego["revisar"]({"nombre": "", "taller": "Coro", "lugares": "9"})) != ["lugares", "nombre"]:
            falla("la función de la lectura 2 no da dos errores")

        hueco = uno("lectura-2" + final, "Norte")
        for relleno in ('("Norte", "Sur")', '("2", "3", "4", "5", "6", "7", "8")', 'len(datos["motivo"]) > 100'):
            hueco = hueco.replace("…", relleno, 1)
        exec(hueco, juego)
        casos = [({"sala": "Sur", "personas": "8", "motivo": ""}, []), ({"sala": "Sur", "personas": "1", "motivo": "x" * 101}, ["motivo", "personas"]),
                 ({"sala": "", "personas": "2", "motivo": "x" * 100}, ["sala"])]
        for datos, esperado in casos:
            if sorted(juego["revisar"](datos)) != esperado:
                falla(f"el hueco de la biblioteca: {datos}")

        def malas(datos):
            return {} if datos["cancha"] else {"cancha": "Falta."}
        cancha = armar(uno("lectura-3" + final, "def pedir_turno"), "CREATE TABLE turnos (cancha TEXT);", "turnos", {"listo": "Listo"},
                       limpiar=lambda f: {"cancha": f.get("cancha", "")}, revisar=malas)
        esperar(cancha, "/turnos", {"cancha": ""}, 303, 1)
        esperar(cancha, "/turnos", {"cancha": "1"}, 200, 1, "Listo")

    from flask import Flask, redirect
    with Flask("otra").test_request_context():
        if redirect("/x").status_code != 302:
            falla("redirect ya no contesta 302 por defecto")


ENVIOS_CASO = [("a", "Nora", "Damas", "3"), ("b", "Nora", "Ajedrez", "3"), ("c", "Tomás D'Amico", "Ludo", "7"),
               ("d", "   ", "Dominó", "2"), ("e", "Nora", "Damas", "0"), ("f", "Nora", "Damas", None)]


def caso():
    """Las reservas de la ludoteca: el código dado y el corregido, en los dos idiomas."""
    antes = {"a": (303, 1), "b": (303, 1), "c": (200, 0), "d": (303, 1), "e": (500, 0), "f": (400, 0)}
    despues = {"a": (303, 1), "b": (422, 0), "c": (303, 1), "d": (422, 0), "e": (422, 0), "f": (422, 0)}
    for final in (".md", ".en.md"):
        esquema = uno("practica" + final, "CREATE TABLE", "sql")
        for archivo, dado in (("practica", antes), ("solucion-practica", despues)):
            una = armar(uno(archivo + final, "def reservar"), esquema, "reservas", {"reserva": "{{ errores }}"})
            for letra, nombre, juego, dias in ENVIOS_CASO:
                campos = {"nombre": nombre, "juego": juego, **({} if dias is None else {"dias": dias})}
                esperar(una, "/reservas", campos, *dado[letra])
            if archivo.startswith("solucion"):
                esperar(una, "/reservas", {"nombre": " Nora ", "juego": "Ludo", "dias": "14"}, 303, 1)
                esperar(una, "/reservas", {"nombre": "Nora", "juego": "Ludo", "dias": "15"}, 422, 0)
                esperar(una, "/reservas", {"nombre": "Nora", "juego": "Ludo", "dias": "tres"}, 422, 0)
                if una.filas()[-1][1] != "Nora":
                    falla("el nombre quedó con espacios")


def preguntas():
    """Lo que afirman las explicaciones."""
    una = armar('@app.post("/museo")\ndef f():\n    guardar({"nombre": request.form.get("nombre")})\n    return "Listo"\n',
                "CREATE TABLE visitas (nombre TEXT NOT NULL);", "visitas", {})
    esperar(una, "/museo", {}, 500, 0)
    esperar(una, "/museo", {"nombre": ""}, 200, 1)
    esperar(una, "/museo", {"nombre": "   "}, 200, 1)
    una = armar('@app.post("/libros")\ndef f():\n    dias = request.form.get("dias", "")\n    if not dias:\n        return "Falta", 422\n'
                '    guardar({"dias": dias})\n    return redirect("/libros", 303)\n',
                "CREATE TABLE prestamos (dias INTEGER NOT NULL CHECK (dias BETWEEN 1 AND 30));", "prestamos", {})
    esperar(una, "/libros", {"dias": "12"}, 303, 1)
    una = armar('@app.post("/apodos")\ndef f():\n    apodo = request.form.get("apodo", "")\n    if len(apodo.strip()) > 20:\n'
                '        return "Largo", 422\n    guardar({"apodo": apodo})\n    return redirect("/apodos", 303)\n',
                "CREATE TABLE socios (apodo TEXT NOT NULL CHECK (length(apodo) <= 20));", "socios", {})
    esperar(una, "/apodos", {"apodo": "x" * 20 + "   "}, 500, 0)
    una = armar('@app.post("/refugio")\ndef f():\n    edad = request.form["edad"]\n    return "Escribí la edad en años", 422\n',
                "CREATE TABLE x (y);", "x", {})
    esperar(una, "/refugio", {}, 400, 0, "Bad Request")
    for final in ("json", "en.json"):
        datos = json.loads((CLASE / f"autoevaluacion.{final}").read_text(encoding="utf-8"))["preguntas"]
        abierta = datos["final-6"] if final == "en.json" else datos[-1]
        juego = {}
        exec(re.search(r"```python\n(.*?)```", abierta["respuesta_modelo"], re.S)[1], juego)
        for turno, raciones, nota, esperado in (("Noche", "6", "", []), ("Noche", "7", "", ["raciones"]), ("Merienda", "2", "", ["turno"]),
                                                ("Noche", "2", "x" * 121, ["nota"]), ("", "", "", ["raciones", "turno"])):
            if sorted(juego["revisar"]({"turno": turno, "raciones": raciones, "nota": nota})) != esperado:
                falla(f"el comedor: {turno} {raciones}")
        print("bien, el comedor")


# --- El servidor de la práctica ---

class Servidor:
    """El servidor, con el comando que publica la clase."""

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

    def registro(self):
        # Con os.pread, y no con seek: el servidor escribe desde esa misma posición, y si se mueve pisa lo anterior.
        texto = os.pread(self.archivo.fileno(), os.fstat(self.archivo.fileno()).st_size, 0).decode("utf-8")
        return re.sub(r"\x1b\[[0-9;]*m", "", texto)  # sin los colores

    def lineas(self):
        """Los pedidos, sin la dirección, la fecha ni la hoja de estilos."""
        todas = re.findall(r'^127\.0\.0\.1 - - \[[^]]+\] (.*)$', self.registro(), re.M)
        return [linea for linea in todas if "/static/" not in linea and "favicon" not in linea]

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.proceso.terminate()
        self.proceso.wait()


def correr(carpeta, *orden):
    return subprocess.run([sys.executable, "-B", *orden], cwd=carpeta, text=True, encoding="utf-8",
                          env={**os.environ, "PYTHONIOENCODING": "utf-8"},
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout


def copia(tmp, con_reglas):
    """La versión inicial, con los envíos y el programa hechos; o la solución completa."""
    carpeta = Path(tmp) / ("con" if con_reglas else "sin")
    shutil.copytree(TRABAJO if con_reglas else AQUI / "inicial", carpeta, ignore=shutil.ignore_patterns(".venv", "*.db", "__pycache__"))
    if not con_reglas:
        resolver_envios(carpeta, "solucion-practica.md")
    correr(carpeta, "base.py", "crear")
    return carpeta


def contrastar(salidas):
    """Cada salida tiene que estar, igual, en la práctica de los dos idiomas. Si no, la muestra."""
    mal = False
    for nombre, salida in salidas.items():
        salida = "\n".join(renglon.rstrip() for renglon in salida.strip("\n").splitlines())
        print(f"--- {nombre}\n{salida}")
        for archivo in ("practica.md", "practica.en.md"):
            if f"```text\n{salida}\n```" not in (CLASE / archivo).read_text(encoding="utf-8"):
                mal = True
                print(f"^^^ NO COINCIDE con {archivo}")
    if mal:
        falla("hay salidas publicadas que no son las de esta corrida")


def salidas():
    with tempfile.TemporaryDirectory() as tmp:
        sin, con = copia(tmp, False), copia(tmp, True)
        contar = correr(sin, "base.py", "contar")
        with Servidor(sin) as servidor:
            portada = servidor.registro()
            tanda = contar + correr(sin, "enviar.py") + correr(sin, "base.py", "contar")
            filas = correr(sin, "base.py", "ver")
            ocho = correr(sin, "enviar.py", "8")
            errores = [r for r in servidor.registro().splitlines() if r.startswith("sqlite3.IntegrityError")]
        if "Debug mode: off" not in portada or "0.0.0.0" in portada:
            falla(portada)
        reglas_solas = correr(con, "reglas.py")
        with Servidor(con) as servidor:
            tanda_con = correr(con, "base.py", "contar") + correr(con, "enviar.py") + correr(con, "base.py", "contar")
            filas_con = correr(con, "base.py", "ver")
            lineas = servidor.lineas()
            tres = correr(con, "enviar.py", "3")
            # Lo que dice la solución del error plantado.
            antes = correr(con, "base.py", "contar")
            dobles = correr(con, "enviar.py", "1") + correr(con, "enviar.py", "1")
            print(antes, re.findall(r"^ 1 .*", dobles, re.M), correr(con, "base.py", "contar"))
        cambiar(con / "reglas.py", re.escape('formulario.get(campo, "")'), "formulario[campo]")
        with Servidor(con) as servidor:
            corchetes = correr(con, "enviar.py", "8")
        if not corchetes.startswith(" 8  400"):
            falla(f"con corchetes, el envío 8 da otra cosa\n{corchetes}")
        cerrado = correr(con, "enviar.py", "1")
        if "Is the server running?" not in cerrado:
            falla(cerrado)
        vuelta = tres[tres.index("        <p>\n"):tres.index("        <p><button")]
        contrastar({"servidor": portada, "sin reglas": tanda, "errores": "\n".join(errores[:2]), "filas": filas, "el 8": ocho,
                    "reglas.py": reglas_solas, "con reglas": tanda_con, "registro": "\n".join(lineas),
                    "filas con": filas_con, "vuelve el 3": vuelta})


# --- Con navegador ---

ELEMENTO = "element-6066-11e4-a52e-4f735466cecf"
CTRL = "\ue009"


class Navegador:
    def __init__(self, nombre):
        self.nombre = nombre
        programa, variable, opciones = {
            "chrome": ("chromedriver", "CHROMEWEBDRIVER", {"goog:chromeOptions": {"args": ["--headless=new", "--no-sandbox"]}}),
            "firefox": ("geckodriver", "GECKOWEBDRIVER", {"moz:firefoxOptions": {"args": ["-headless"]}}),
        }[nombre]
        ruta = shutil.which(programa) or shutil.which(programa, path=os.environ.get(variable, ""))
        if not ruta:
            raise FileNotFoundError(programa)
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            self.puerto = s.getsockname()[1]
        self.proceso = subprocess.Popen([ruta, f"--port={self.puerto}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.sesion = ""
        for _ in range(100):
            try:
                self.pedir("GET", "/status")
                break
            except OSError:
                time.sleep(0.1)
        dio = self.pedir("POST", "/session", {"capabilities": {"alwaysMatch": {
            "browserName": nombre, "unhandledPromptBehavior": "accept", **opciones}}})
        self.version = dio["capabilities"]["browserVersion"]
        self.sesion = f"/session/{dio['sessionId']}"

    def pedir(self, metodo, ruta, cuerpo=None):
        datos = json.dumps(cuerpo or {}).encode() if metodo == "POST" else None
        pedido = urllib.request.Request(f"http://127.0.0.1:{self.puerto}{ruta}", datos, {"Content-Type": "application/json"}, method=metodo)
        try:
            with urllib.request.urlopen(pedido, timeout=60) as r:
                return json.load(r)["value"]
        except urllib.error.HTTPError as error:
            raise RuntimeError(json.load(error)["value"]["message"]) from None

    def abrir(self, ruta):
        self.pedir("POST", self.sesion + "/url", {"url": SITIO + ruta})

    def js(self, programa, *valores):
        return self.pedir("POST", self.sesion + "/execute/sync", {"script": programa, "args": list(valores)})

    def elemento(self, selector):
        return f"{self.sesion}/element/{self.pedir('POST', self.sesion + '/element', {'using': 'css selector', 'value': selector})[ELEMENTO]}"

    def escribir(self, selector, texto):
        self.pedir("POST", self.elemento(selector) + "/value", {"text": texto})

    def tocar(self, selector):
        self.pedir("POST", self.elemento(selector) + "/click")
        time.sleep(0.5)

    def recargar(self):
        """Recarga y, si el navegador pregunta antes de repetir un envío, acepta."""
        self.pedir("POST", self.sesion + "/refresh")
        for _ in range(10):
            time.sleep(0.1)
            try:
                aviso = self.pedir("GET", self.sesion + "/alert/text")
                self.pedir("POST", self.sesion + "/alert/accept")
                print("  aviso al recargar:", " ".join(aviso.split()))
                break
            except RuntimeError:
                pass  # no hay aviso abierto
        time.sleep(0.5)

    def ruta(self):
        return self.pedir("GET", self.sesion + "/url").removeprefix(SITIO)

    def cerrar(self):
        if self.sesion:
            self.pedir("DELETE", self.sesion)
        self.proceso.terminate()
        self.proceso.wait(20)

    def completar(self, campos):
        """Escribe los campos en la página. Devuelve lo que quedó, o por qué no se pudo."""
        self.abrir("/arreglos/nuevo")
        hay = self.js("return [...document.querySelectorAll('form [name]')].map(e => e.name)")
        if set(campos) != set(hay):
            return f"la página tiene {hay}"
        for nombre in ("titulo", "detalle"):
            if campos[nombre]:
                self.escribir(f"[name={nombre}]", campos[nombre])
        opciones = self.js("return [...document.querySelector('[name=sector]').options].map(o => o.value)")
        if campos["sector"] not in opciones:
            return f"la lista ofrece {opciones}"
        self.tocar(f"option[value='{campos['sector']}']")
        quedo = self.js("return Object.fromEntries([...document.querySelectorAll('form [name]')].map(e => [e.name, e.value]))")
        return None if quedo == campos else "quedó otra cosa: " + ", ".join(f"{k} con {len(v)}" for k, v in quedo.items() if v != campos[k])


def contar(carpeta):
    return int(correr(carpeta, "base.py", "contar").split()[-1])


def navegador():
    """La práctica desde la pantalla, en los navegadores que haya."""
    sys.path.insert(0, str(TRABAJO))
    from envios import ENVIOS
    esperado = {int(f[0][4:]): f[3] for f in ([p.strip() for p in linea.split("|")] for linea in TABLA.splitlines()) if re.fullmatch(r"con \d+", f[0])}
    for nombre in ("chrome", "firefox"):
        try:
            n = Navegador(nombre)
        except FileNotFoundError as falta:
            print(f"Sin {falta}: {nombre} no se probó.")
            continue
        try:
            print(f"== {nombre} {n.version}")
            with tempfile.TemporaryDirectory() as tmp:
                sin, con = copia(tmp, False), copia(tmp, True)
                with Servidor(sin) as servidor:
                    n.completar(ENVIOS[1])
                    n.tocar("button")
                    uno_solo = contar(sin)
                    n.recargar()
                    print("sin reglas, al recargar:", uno_solo, "->", contar(sin), *servidor.lineas(), sep="\n")
                    if (uno_solo, contar(sin)) != (4, 5):
                        falla("recargar después de un 200 no repitió el envío")
                with Servidor(con) as servidor:
                    for numero, campos in ENVIOS.items():
                        antes, problema = len(servidor.lineas()), n.completar(campos)
                        if problema is None:
                            n.tocar("button")
                            salieron = [linea for linea in servidor.lineas()[antes:] if linea.startswith('"POST')]
                            if salieron:
                                problema = salieron[0].split()[-2]
                            else:
                                problema = "no lo mandó: " + str(n.js("const e = document.querySelector(':invalid:not(form)'); return [e.name, e.validationMessage]"))
                        paso = problema if re.fullmatch(r"\d{3}", problema) else "no"
                        print(f"  envío {numero}: {paso} | {problema}")
                        if paso != esperado[numero]:
                            falla(f"en {nombre}, el envío {numero} dio otra cosa")
                        if numero == 3:
                            vuelve = n.js("""const v = s => document.querySelector(s), m = v('#error-titulo'), c = v('#titulo');
                                return [v('#detalle').value, v('#sector').value, m.innerText, c.getAttribute('aria-describedby') === m.id,
                                        m.getBoundingClientRect().top - c.getBoundingClientRect().bottom]""")
                            print("  vuelve:", vuelve)
                            if vuelve[:2] != [ENVIOS[3]["detalle"], ENVIOS[3]["sector"]] or not vuelve[3] or not 0 <= vuelve[4] < 40:
                                falla("el formulario no volvió con lo escrito y el motivo al lado")
                            cuantas = contar(con)
                            n.recargar()
                            if contar(con) != cuantas:
                                falla("recargar un 422 sumó una fila")
                            print("  recargar el 422:", *servidor.lineas()[-2:])
                    if contar(con) != 6:
                        falla(f"desde la pantalla quedaron {contar(con)} arreglos")
                    n.completar(ENVIOS[1])
                    n.tocar("button")
                    desde, cuantas, ruta = len(servidor.lineas()), contar(con), n.ruta()
                    n.recargar()
                    print("  después del 303, en", ruta, "->", *servidor.lineas()[desde - 2:])
                    if contar(con) != cuantas or not servidor.lineas()[-1].startswith('"GET /arreglos/'):
                        falla("recargar después del 303 hizo otra cosa")
                    pegar(n, servidor, ENVIOS[4]["titulo"])
        finally:
            n.cerrar()


def pegar(n, servidor, largo):
    """Qué pasa al pegar un título de 81: algunos navegadores lo cortan y otros avisan al enviar."""
    n.abrir("/arreglos/nuevo")
    n.escribir("#detalle", largo)
    n.escribir("#detalle", CTRL + "a" + "c")
    n.escribir("#titulo", CTRL + "v")
    n.tocar("option[value='Garaje']")
    quedo = n.js("return document.querySelector('#titulo').value")
    print(f"  pegar un título de {len(largo)}: quedan {len(quedo)}, …{quedo[-14:]!r}")
    if len(quedo) == len(largo):
        antes = len(servidor.lineas())
        n.tocar("button")
        print("  al enviar:", servidor.lineas()[antes:] or "no lo mandó",
              n.js("const e = document.querySelector('#titulo'); return e && e.validationMessage"))


if __name__ == "__main__":
    orden_pedida, *resto = sys.argv[1:]
    if orden_pedida == "resolver":
        resolver(TRABAJO, *resto)
    else:
        {"variantes": variantes, "salidas": salidas, "lecturas": lecturas, "caso": caso, "preguntas": preguntas,
         "navegador": navegador}[orden_pedida](*resto)
