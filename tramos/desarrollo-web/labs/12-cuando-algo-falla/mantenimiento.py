"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Corre el código que publican los textos de clases/12-cuando-algo-falla, sin copiarlo acá, y
compara las salidas publicadas con las de esta corrida. Lo llama probar.sh, con el Python del entorno.
"""
import ast
import http.client
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CLASE = AQUI.parents[1] / "clases/12-cuando-algo-falla"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
PUERTO = os.environ.get("PUERTO", "8121")
ENTORNO = {**os.environ, "PYTHONIOENCODING": "utf-8", "PUERTO": PUERTO, "no_proxy": "127.0.0.1", "PYTHONUNBUFFERED": "1",
           "ARREGLOS_SERVIDOR": f"http://127.0.0.1:{PUERTO}"}


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def bloques(archivo, lenguaje):
    """Los bloques de código de ese lenguaje, sin la sangría que les da una lista."""
    texto = (CLASE / archivo).read_text(encoding="utf-8")
    return [re.sub(rf"^{sangria}", "", codigo, flags=re.M)
            for sangria, codigo in re.findall(rf"^( *)```{lenguaje}\n(.*?)^\1```", texto, re.S | re.M)]


def cambiar(ruta, antes, despues):
    texto = ruta.read_text(encoding="utf-8")
    if antes not in texto:
        falla(f"{ruta.name} no tiene: {antes}")
    ruta.write_text(texto.replace(antes, despues, 1), encoding="utf-8")


def poner_funciones(ruta, bloque):
    """Reemplaza en el archivo cada función que define el bloque; la que no está va antes de main."""
    for funcion in ast.parse(bloque).body:
        nuevo = ast.get_source_segment(bloque, funcion)
        texto = ruta.read_text(encoding="utf-8")
        viejo = [n for n in ast.parse(texto).body if getattr(n, "name", None) == funcion.name]
        if viejo:
            cambiar(ruta, ast.get_source_segment(texto, viejo[0]), nuevo)
        else:
            cambiar(ruta, "def main():", nuevo + "\n\n\ndef main():")


def resolver(carpeta, archivo="solucion-practica.md", partes="245"):
    """Pone en `carpeta` la solución publicada, entera o hasta donde se pida."""
    anotar, fallas, fecha, guardar, ruta, agente, pruebas = bloques(archivo, "python")
    if "2" in partes:
        poner_funciones(carpeta / "registro.py", anotar)
        poner_funciones(carpeta / "fallas.py", fallas)
        poner_funciones(carpeta / "app.py", fecha)
        cambiar(carpeta / "templates/falla.html", "    </main>", bloques(archivo, "html")[0] + "    </main>")
    if "4" in partes:
        cambiar(carpeta / "esquema.sql", "DEFAULT CURRENT_TIMESTAMP\n", "DEFAULT CURRENT_TIMESTAMP,\n" + bloques(archivo, "sql")[0])
        poner_funciones(carpeta / "base.py", guardar)
        texto = (carpeta / "api.py").read_text(encoding="utf-8")
        (carpeta / "api.py").write_text(texto[:texto.index('    @app.post("/api/arreglos")')] + ruta, encoding="utf-8")
        poner_funciones(carpeta / "agente.py", agente)
    if "5" in partes:
        cambiar(carpeta / "test_reintento.py", "\n\nif __name__", "\n" + pruebas + "\n\nif __name__")
        for numero, cuantos in enumerate("1211", 1):
            texto = (carpeta / "casos.txt").read_text(encoding="utf-8")
            texto = re.sub(rf"^({numero} \|.*?) \| \|$", rf"\1 | 0 | {cuantos}", texto, flags=re.M)
            (carpeta / "casos.txt").write_text(texto, encoding="utf-8")


DE_CORRIDA = (".venv", "__pycache__", "arreglos.db", "token-agente.txt", "registro.jsonl", "pendiente.json")


def copiar(destino):
    shutil.copytree(TRABAJO, destino, ignore=shutil.ignore_patterns(*DE_CORRIDA))
    return destino


def correr(carpeta, *orden, **mas):
    return subprocess.run([sys.executable, "-B", *map(str, orden)], cwd=carpeta, text=True, encoding="utf-8",
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env={**ENTORNO, "TRABAJO": str(carpeta), **mas})


# --- versiones válidas e inválidas

api, app, base, esquema, registro, fallas = "api.py", "app.py", "base.py", "esquema.sql", "registro.py", "fallas.py"
agente, pruebas, casos, pagina = "agente.py", "test_reintento.py", "casos.txt", "templates/falla.html"
CAMPOS = '''    campos = {"metodo": request.method, "ruta": request.path,
              "cuenta": persona["usuario"] if persona else None, **datos}
'''
BUSCAR = '''    anterior = base.execute("SELECT * FROM arreglos WHERE creado_por = ? AND clave_operacion = ?",
                            (persona["id"], clave)).fetchone()
    if clave and anterior:
        return (anterior["id"] if all(anterior[c] == datos[c] for c in datos) else None), False
'''
UNICA = "    UNIQUE (creado_por, clave_operacion)\n"
RECHAZO = "    except sqlite3.IntegrityError:\n"
JSON_500 = '''            return jsonify(error="No pudimos terminar el pedido. No sabemos si una parte se hizo.", caso=caso), 500
'''
CONTAR = "        self.assertEqual(self.cuantos(), 1)\n"
LARGO = '<p>No pudimos terminar lo que pediste. Antes de repetirlo, mirá en <a href="/arreglos">la lista</a> si ya está hecho.</p>'
AVISO = "<p>Si vuelve a pasar, avisale a mantenimiento y pasale el número de caso.</p>"

VALIDAS = {
    "buscar antes, y atender el rechazo": [(base, "    base = abrir()\n    try:", "    base = abrir()\n" + BUSCAR + "    try:")],
    "tomar el turno de escribir y buscar": [
        (base, "    base = abrir()\n    try:", '    base = abrir()\n    base.execute("BEGIN IMMEDIATE")\n' + BUSCAR.replace(
            "        return", "        base.rollback()\n        return") + "    try:")],
    "ON CONFLICT DO NOTHING": [
        (base, "VALUES (?, ?, ?, ?, ?)\"", "VALUES (?, ?, ?, ?, ?) ON CONFLICT DO NOTHING\""),
        (base, "        numero = base.execute(", "        hecho = base.execute("),
        (base, "        ).lastrowid\n        base.commit()\n",
         "        )\n        if not hecho.rowcount:\n            raise sqlite3.IntegrityError\n"
         "        numero = hecho.lastrowid\n        base.commit()\n")],
    "un índice único": [(esquema, "TEXT,\n" + UNICA + ");", "TEXT\n);\nCREATE UNIQUE INDEX una_vez ON arreglos (creado_por, clave_operacion);")],
    "200 en el reintento": [(api, "jsonify(publicar(buscar_arreglo(numero))), 201", "jsonify(publicar(buscar_arreglo(numero))), 201 if nuevo else 200"),
                            (pruebas, "(201, 201))", "(201, 200))")],
    "anotar con más campos": [(registro, '"ruta": request.path,', '"ruta": request.path, "agente_http": request.user_agent.string,')],
    "la cuenta con otro nombre": [(registro, '"cuenta": persona', '"usuario": persona')],
    "caso con uuid": [(fallas, "import secrets", "import uuid"), (fallas, "secrets.token_hex(4)", "str(uuid.uuid4())")],
    "errorhandler(500)": [(fallas, "errorhandler(InternalServerError)", "errorhandler(500)")],
    "errorhandler(Exception), que deja pasar los HTTP": [
        (fallas, "errorhandler(InternalServerError)", "errorhandler(Exception)"),
        (fallas, "import InternalServerError", "import HTTPException"),
        (fallas, "        caso =", "        if isinstance(error, HTTPException):\n            return error\n        caso ="),
        (fallas, "error.original_exception or error", "error")],
    "un mensaje corto": [(pagina, LARGO, "<p>Fijate en la lista si ya está hecho.</p>"), (pagina, AVISO, "")],
    "un mensaje corto, en inglés": [(pagina, LARGO, "<p>Check the list before you try again.</p>"), (pagina, AVISO, "")],
    "la fecha, cortada": [(app, "datetime.fromisoformat(creado_en)", 'datetime.strptime(creado_en[:10], "%Y-%m-%d")')],
    "el agente insiste en la misma corrida": [
        (agente, "    codigo, datos = pedir(\"POST\"", "    for _ in range(2):\n        codigo, datos = pedir(\"POST\""),
        (agente, "    if codigo is None or codigo >= 500:", "        if codigo is not None:\n            break\n    if codigo is None or codigo >= 500:")],
    "pruebas que miran distinto": [(pruebas, "self.assertEqual(primera.get_json()[\"id\"], segunda.get_json()[\"id\"])", "pass")],
}
INVALIDAS = {
    "anota todas las cabeceras": [(registro, CAMPOS, CAMPOS + '    campos["cabeceras"] = dict(request.headers)\n')],
    "tacha solo Authorization": [(registro, CAMPOS, CAMPOS + '    campos["c"] = {k: v for k, v in request.headers.items() if k != "Authorization"}\n')],
    "anota el formulario": [(registro, CAMPOS, CAMPOS + '    campos["formulario"] = request.form.to_dict()\n')],
    "la ruta con lo que sigue al ?": [(registro, "request.path", "request.full_path")],
    "sin cuenta": [(registro, '              "cuenta": persona["usuario"] if persona else None, **datos}', "              **datos}")],
    "no prevé que falte la persona": [(registro, 'g.get("persona")', "g.persona")],
    "sin el error completo": [(registro, "exc_info=error, ", "")],
    "siempre INFO": [(registro, "logging.ERROR if error else logging.INFO", "logging.INFO")],
    "sin número de caso": [(fallas, ", caso=caso)\n        if", ")\n        if")],
    "el caso de la página es otro": [(fallas, 'render_template("falla.html", caso=caso)', 'render_template("falla.html", caso=secrets.token_hex(4))')],
    "siempre el mismo caso": [(fallas, "secrets.token_hex(4)", '"caso-0001"')],
    "contesta 200": [(fallas, 'caso=caso), 500\n        return render_template("falla.html", caso=caso), 500',
                      'caso=caso), 500\n        return render_template("falla.html", caso=caso)')],
    "la API contesta HTML": [(fallas, '        if request.path.startswith("/api/"):\n' + JSON_500.replace("    " * 3, "    " * 3, 1), "")],
    "muestra el error": [(fallas, 'error="No pudimos', 'motivo=str(error.original_exception), error="No pudimos')],
    "anota el 500 y no el original": [(fallas, "error.original_exception or error", "error")],
    "anota dos veces": [(fallas, "        if request.path", '        anotar("otra", error=error, caso=caso)\n        if request.path')],
    "errorhandler(Exception) que se lleva los 404": [
        (fallas, "errorhandler(InternalServerError)", "errorhandler(Exception)"), (fallas, "error.original_exception or error", "error"),
        (api, "    @app.errorhandler(HTTPException)\n", "")],
    "página sin mensaje": [(pagina, LARGO, ""), (pagina, AVISO, "")],
    "la fecha, como venía": [(app, "datetime.fromisoformat(creado_en)", 'datetime.strptime(creado_en, "%Y-%m-%d %H:%M:%S")')],
    "sin UNIQUE": [(esquema, "TEXT,\n" + UNICA, "TEXT\n")],
    "UNIQUE solo sobre la clave": [(esquema, UNICA, "    UNIQUE (clave_operacion)\n")],
    "clave obligatoria en la tabla": [(esquema, "clave_operacion TEXT,", "clave_operacion TEXT NOT NULL,")],
    "buscar antes, sin atender el rechazo": [(base, "    base = abrir()\n    try:", "    base = abrir()\n" + BUSCAR + "    try:"),
                                            (base, RECHAZO, "    except ZeroDivisionError:\n")],
    "sin la clave en el INSERT": [(base, 'persona["id"], clave),\n        ).lastrowid', 'persona["id"], None),\n        ).lastrowid')],
    "busca sin mirar la cuenta": [(base, "WHERE creado_por = ? AND clave_operacion = ?\", (persona[\"id\"], clave)", "WHERE clave_operacion = ? ORDER BY creado_por\", (clave,)"),
                                  (esquema, UNICA, "    UNIQUE (clave_operacion)\n")],
    "no compara el contenido": [(base, "if any(anterior[campo] != valor for campo, valor in datos.items()):", "if False:")],
    "compara solo el título": [(base, "if any(anterior[campo] != valor for campo, valor in datos.items()):", 'if anterior["titulo"] != datos["titulo"]:')],
    "409 con otro contenido": [(api, 'abort(422, description="Esa clave', 'abort(409, description="Esa clave')],
    "exige la clave": [(api, 'request.headers.get("Idempotency-Key") or None', 'request.headers["Idempotency-Key"]')],
    "no anota el arreglo guardado": [(api, '        anotar("arreglo guardado" if nuevo else "reintento reconocido", arreglo=numero, clave=clave)\n', "")],
    "agente con una clave por corrida": [(agente, "    if PENDIENTE.exists():", "    if False:")],
    "agente que nunca borra la pendiente": [(agente, "    PENDIENTE.unlink()\n", "")],
    "agente que no manda la clave": [(agente, '{"Idempotency-Key": operacion["clave"]}', "{}")],
    "agente que dice que salió bien": [(agente, 'datos["error"])\n        return 1', 'datos["error"])\n        return 0')],
    "sin la prueba del mismo pedido": [(pruebas, "def test_mismo_pedido", "def mismo_pedido")],
    "sin la prueba del otro contenido": [(pruebas, "def test_otro_contenido", "def otro_contenido")],
    "sin la prueba de la otra cuenta": [(pruebas, "def test_otra_cuenta", "def otra_cuenta")],
    "la prueba del 422 no mira la base": [(pruebas, 'status_code, 422)\n' + CONTAR, "status_code, 422)\n")],
    "una prueba que falla": [(pruebas, CONTAR, CONTAR.replace("1", "2"))],
    "un caso sin completar": [(casos, "| 0 | 2", "| | 2")],
    "un caso mal observado": [(casos, "| 0 | 2", "| 0 | 1")],
}


def variantes():
    for grupo, sale in ((VALIDAS, 0), (INVALIDAS, 1)):
        for nombre, cambios in grupo.items():
            with tempfile.TemporaryDirectory() as tmp:
                carpeta = copiar(Path(tmp) / "trabajo")
                for archivo, antes, despues in cambios:
                    cambiar(carpeta / archivo, antes, despues)
                salida = correr(carpeta, AQUI / "laboratorio.py", "revisar")
            motivo = [renglon for renglon in salida.stdout.splitlines() if renglon.startswith("falta")]
            if salida.returncode != sale or "Traceback" in salida.stdout or bool(motivo) != bool(sale):
                MAL.append(nombre)
                print(f"^^^ NO ES LO ESPERADO en «{nombre}»: salió con {salida.returncode}\n{salida.stdout}")
            print("rechaza" if sale else "acepta ", nombre, *motivo, sep=" | ", flush=True)
    # Un registro con renglones de antes del arreglo.
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = copiar(Path(tmp) / "trabajo")
        (carpeta / "registro.jsonl").write_text('{"suceso": "x", "cabeceras": {}}\n', encoding="utf-8")
        if "Borrá el archivo" not in correr(carpeta, AQUI / "laboratorio.py", "revisar").stdout:
            falla("no vio el registro viejo")


# --- las salidas publicadas

class Servidor:
    """El servidor de la práctica, con el comando que publica la clase."""

    def __init__(self, carpeta, *opciones):
        self.archivo = tempfile.TemporaryFile("w+", encoding="utf-8")
        self.proceso = subprocess.Popen([sys.executable, "-B", "servir.py", *opciones], cwd=carpeta, env=ENTORNO,
                                        stdout=self.archivo, stderr=subprocess.STDOUT)
        for _ in range(100):
            if "Press CTRL+C" in self.terminal() or self.proceso.poll() is not None:
                break
            time.sleep(0.1)
        if self.proceso.poll() is not None or "Debug mode: off" not in self.terminal():
            falla("el servidor no arrancó\n" + self.terminal())

    def terminal(self):
        # Con os.pread, y no con seek: el servidor escribe desde esa misma posición, y si se mueve pisa lo anterior.
        texto = os.pread(self.archivo.fileno(), os.fstat(self.archivo.fileno()).st_size, 0).decode("utf-8")
        return re.sub(r"\x1b\[[0-9;]*m", "", texto)  # sin los colores

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.proceso.terminate()
        self.proceso.wait()


def navegar(metodo, ruta, cookie="", **formulario):
    """Un pedido como el que hace la página. Devuelve código, texto y cookie."""
    conexion = http.client.HTTPConnection("127.0.0.1", int(PUERTO), timeout=10)
    cabeceras = {"Cookie": cookie, "Content-Type": "application/x-www-form-urlencoded"}
    conexion.request(metodo, ruta, urllib.parse.urlencode(formulario), cabeceras)
    respuesta = conexion.getresponse()
    texto = respuesta.read().decode("utf-8")
    puesta = (respuesta.getheader("Set-Cookie") or "").partition(";")[0]
    conexion.close()
    return respuesta.status, texto, puesta


MAL = []


def tapar(texto, carpeta):
    """Lo que cambia en cada corrida va como […]."""
    texto = texto.replace(str(carpeta) + os.sep, "[…]")
    texto = re.sub(r"[0-9a-f]{8}-[0-9a-f-]{27}", "[…]", texto)  # uuid
    texto = re.sub(r"\b\d\d:\d\d:\d\d \|", "[…] |", texto)
    texto = re.sub(r"^hora: .*$", "hora: […]", texto, flags=re.M)
    texto = re.sub(r"(caso[:=] ?|<strong>)[0-9a-f]{8}\b", r"\1[…]", texto)
    texto = re.sub(r"\[\d\d/\w+/\d{4} \d\d:\d\d:\d\d\]", "[…]", texto)
    return "\n".join(renglon.rstrip() for renglon in texto.strip().splitlines())


def contrastar(nombre, salida):
    """Cada salida tiene que estar, igual, en la práctica, en los dos idiomas. Si no, la anota."""
    print(f"--- {nombre}\n{salida}", flush=True)
    for archivo in ("practica.md", "practica.en.md"):
        if not (CLASE / archivo).exists() or salida not in (CLASE / archivo).read_text(encoding="utf-8"):
            MAL.append(nombre)
            print(f"^^^ NO COINCIDE con {archivo}")


def crear_base(carpeta):
    for sobra in DE_CORRIDA[2:]:
        (carpeta / sobra).unlink(missing_ok=True)
    salida = correr(carpeta, "-m", "flask", "--app", "app", "crear-base")
    if salida.returncode:
        falla(salida.stdout)
    return salida.stdout, dict(renglon.split() for renglon in salida.stdout.splitlines())


def pagina_de_vera(claves):
    navegar("POST", "/entrar", usuario="vera", clave="prueba-123")
    codigo, _, cookie = navegar("POST", "/entrar", usuario="vera", clave=claves["vera"])
    if codigo != 303:
        falla(f"vera no entró: {codigo}")
    return [navegar("GET", f"/arreglos/{numero}", cookie)[:2] for numero in (1, 2, 3)]


def fallan(salida):
    return sorted(re.findall(r"^(?:FAIL|ERROR): (test_\w+)", salida.stdout, re.M))


def salidas():
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = Path(tmp).resolve() / "trabajo"
        subprocess.run([sys.executable, "-B", AQUI / "laboratorio.py", "preparar"], check=True,
                       env={**ENTORNO, "TRABAJO": str(carpeta)}, stdout=subprocess.DEVNULL)

        # Parte 2, como viene.
        salida, claves = crear_base(carpeta)
        contrastar("crear-base", re.sub(r"^(vera|taller) +\S+$", lambda m: f"{m[1]:<7} […]", salida.strip(), flags=re.M))
        if "Ya existe" not in correr(carpeta, "-m", "flask", "--app", "app", "crear-base").stdout:
            falla("crear-base pisó una base")
        with Servidor(carpeta) as servidor:
            vistas = pagina_de_vera(claves)
            if [codigo for codigo, _ in vistas] != [200, 200, 500]:
                falla(vistas)
            contrastar("la página, antes", vistas[2][1].strip())
            contrastar("el agente, antes", correr(carpeta, "agente.py").stdout.strip())
            terminal = tapar(servidor.terminal(), carpeta).splitlines()
            print("La terminal, entera:", *terminal, sep="\n  ")
            contrastar("la terminal, antes", "\n".join(r for r in terminal if r.startswith(("ValueError", '127.0.0.1 - - […] "GET /arreglos/3'))))
        crudo = correr(carpeta, "buscar.py").stdout
        print("El registro como viene:", crudo, sep="\n")
        token = (carpeta / "token-agente.txt").read_text(encoding="utf-8").strip()
        if "'clave': 'prueba-123'" not in crudo or "Bearer " + token not in crudo:
            falla("el registro como viene no muestra los secretos")

        # Parte 2, resuelta. La fecha se corrige al final.
        como_venia = (carpeta / app).read_text(encoding="utf-8")
        resolver(carpeta, partes="2")
        resuelta = (carpeta / app).read_text(encoding="utf-8")
        (carpeta / app).write_text(como_venia, encoding="utf-8")
        _, claves = crear_base(carpeta)
        with Servidor(carpeta):
            codigo, texto = pagina_de_vera(claves)[2]
            caso = re.search(r"<strong>(\w+)", texto)[1]
            print(codigo, texto)
            correr(carpeta, "agente.py")
        contrastar("el registro, después", tapar(correr(carpeta, "buscar.py").stdout, carpeta))
        hallado = tapar(correr(carpeta, "buscar.py", caso).stdout, carpeta)
        print("El caso, entero:", hallado, sep="\n")
        renglones = hallado.splitlines()
        aca = max(i for i, renglon in enumerate(renglones) if 'File "[…]app.py"' in renglon)
        contrastar("el caso", "\n".join([*renglones[:renglones.index("error: Traceback (most recent call last):") + 1], "[…]",
                                         *renglones[aca:aca + 2], "[…]", renglones[-1]]))
        (carpeta / app).write_text(resuelta, encoding="utf-8")
        with Servidor(carpeta):
            codigo, texto = pagina_de_vera(claves)[2]
            if codigo != 200 or "05/12/2026" not in texto:
                falla(texto)

        # Parte 3: guarda y tarda.
        crear_base(carpeta)
        with Servidor(carpeta, "--demora", "4") as servidor:
            contrastar("sin clave, el agente", correr(carpeta, "agente.py").stdout.strip())
            contrastar("sin clave, una vez", tapar(correr(carpeta, "filas.py").stdout, carpeta))
            contrastar("sin clave, el registro", tapar(correr(carpeta, "buscar.py").stdout, carpeta))
            correr(carpeta, "agente.py")
            contrastar("sin clave, dos veces", tapar(correr(carpeta, "filas.py").stdout, carpeta))
            time.sleep(5)
            terminal = tapar(servidor.terminal(), carpeta).splitlines()
            print("La terminal, entera:", *terminal, sep="\n  ")
            contrastar("sin clave, la terminal", "\n".join(r for r in terminal if "POST /api/arreglos" in r))

        # Parte 4: con clave.
        antes = correr(carpeta, "filas.py").stdout
        resolver(carpeta, partes="45")
        if correr(carpeta, "filas.py").stdout != antes:
            falla("cambiar esquema.sql cambió la base")
        crear_base(carpeta)
        with Servidor(carpeta, "--demora", "4") as servidor:
            contrastar("con clave, el agente", correr(carpeta, "agente.py").stdout.strip())
            contrastar("con clave, otra vez", correr(carpeta, "agente.py").stdout.strip())
            contrastar("con clave, las filas", tapar(correr(carpeta, "filas.py").stdout, carpeta))
            contrastar("con clave, el registro", tapar(correr(carpeta, "buscar.py").stdout, carpeta))
            claves_vistas = set(re.findall(r"clave=(\S+)", correr(carpeta, "buscar.py").stdout))
            if len(claves_vistas) != 1:
                falla(claves_vistas)
        contrastar("sin servidor", correr(carpeta, "agente.py").stdout.strip())

        # El error plantado, 8: frenarse después de guardar.
        otra = Path(tmp).resolve() / "otra"
        shutil.copytree(carpeta, otra, ignore=shutil.ignore_patterns(*DE_CORRIDA))
        cambiar(otra / api, "        if numero is None:", '        raise RuntimeError("prueba")\n        if numero is None:')
        crear_base(otra)
        with Servidor(otra):
            print("Un 500 después de guardar:", correr(otra, "agente.py").stdout.strip())
        filas = correr(otra, "filas.py").stdout
        if filas.count("matafuegos") != 1 or not (otra / "pendiente.json").exists():
            falla(filas)

        # Parte 5: qué pruebas avisan.
        if fallan(correr(carpeta, "-m", "unittest", "test_reintento")):
            falla("las pruebas de la solución no pasan")
        cambiar(carpeta / esquema, "TEXT,\n" + UNICA, "TEXT,\n")
        if len(fallan(correr(carpeta, "-m", "unittest", "test_reintento"))) != 4:
            falla("con la coma de más tenían que fallar las cuatro")
        cambiar(carpeta / esquema, "clave_operacion TEXT,\n", "clave_operacion TEXT\n")
        sin = fallan(correr(carpeta, "-m", "unittest", "test_reintento"))
        cambiar(carpeta / base, "    base = abrir()\n    try:", "    base = abrir()\n" + BUSCAR + "    try:")
        busca = fallan(correr(carpeta, "-m", "unittest", "test_reintento"))
        print("Sin UNIQUE fallan:", sin, "| si además busca antes:", busca)
        if sin != ["test_mismo_pedido", "test_otro_contenido"] or busca:
            falla("la solución dice otra cosa de la parte 5")


def huerta():
    """La parte 6: el código que publica la práctica, sin corregir."""
    for archivo in ("practica.md", "practica.en.md"):
        ambito = {}
        exec(bloques(archivo, "python")[1], ambito)
        c = sqlite3.connect(":memory:")
        c.row_factory = sqlite3.Row
        c.executescript(bloques(archivo, "sql")[0])
        turno = {"cantero": "Tomates", "dia": "lunes"}
        ana, luis = {"id": 1}, {"id": 2}
        guardar = ambito["guardar_turno"]
        uno = guardar(c, turno, ana, "k1")
        if guardar(c, turno, luis, "k1") != uno or guardar(c, {**turno, "dia": "martes"}, ana, "k1") != uno:
            falla("la huerta: la misma clave")
        if guardar(c, turno, ana, "k2") == uno:
            falla("la huerta: otra clave")
        try:
            c.execute("INSERT INTO turnos (cantero, dia, creado_por, clave_operacion) VALUES ('a', 'b', 2, 'k1')")
            falla("la huerta: UNIQUE")
        except sqlite3.IntegrityError as error:
            print("La huerta:", error)
        c.close()


if __name__ == "__main__":
    orden_pedida, *resto = sys.argv[1:]
    if orden_pedida == "resolver":
        resolver(TRABAJO, *resto)
    else:
        for parte in {"variantes": [variantes], "salidas": [huerta, salidas]}[orden_pedida]:
            parte()
        if MAL:
            falla("no es lo esperado: " + ", ".join(dict.fromkeys(MAL)))
