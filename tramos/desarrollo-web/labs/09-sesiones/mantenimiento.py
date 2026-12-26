"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Prueba el código que publican los textos de clases/09-sesiones, sin copiarlo acá, y
compara las salidas publicadas con las de esta corrida.
Uso, con el Python del entorno: mantenimiento.py <orden> [argumentos]. Lo llama probar.sh.
"""
import json
import os
import platform
import pty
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
CLASE = AQUI.parents[1] / "clases/09-sesiones"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
CASOS = {"1": 303, "2": 422, "3": 422, "4": 0, "5": 200, "6": 303, "7": 303, "8": 303, "9": 405}
CLAVE, OTRA = "tres mates y una pinza", "esta no es la frase"


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def exigir(condicion, texto):
    if not condicion:
        falla(texto)
    print("bien", texto)


def bloques(archivo, lenguaje="python"):
    texto = (CLASE / archivo).read_text(encoding="utf-8")
    return re.findall(rf"^```{lenguaje}\n(.*?)^```", texto, re.S | re.M)


def cambiar(ruta, desde, hasta, nuevo):
    """Reemplaza lo que hay entre dos marcas. La segunda queda."""
    texto = ruta.read_text(encoding="utf-8")
    comienzo = texto.index(desde)
    final = texto.index(hasta, comienzo) if hasta else len(texto)
    ruta.write_text(texto[:comienzo] + nuevo + texto[final:], encoding="utf-8")


def resolver(carpeta, archivo="solucion-practica.md"):
    """Pone en `carpeta` la solución publicada."""
    cuenta, tres, app, pruebas = bloques(archivo)[:4]
    cambiar(carpeta / "cuentas.py", '@click.command("crear-cuenta")', "\n\ndef comprobar", cuenta)
    cambiar(carpeta / "sesiones.py", "def abrir", None, tres)
    (carpeta / "app.py").write_text(app, encoding="utf-8")
    cambiar(carpeta / "test_sesiones.py", "    def test_salir", "\n\nif __name__", pruebas)
    casos = carpeta / "casos.txt"
    renglones = [f"{linea.split('|')[0]}| {CASOS[linea[0]]} | {CASOS[linea[0]]}" if linea[0] in CASOS else linea
                 for linea in casos.read_text(encoding="utf-8").splitlines()]
    casos.write_text("\n".join(renglones) + "\n", encoding="utf-8")


def correr(carpeta, *argumentos):
    return subprocess.run([sys.executable, "-B", *map(str, argumentos)], cwd=carpeta, text=True, encoding="utf-8",
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          env={**os.environ, "TRABAJO": str(carpeta), "PYTHONIOENCODING": "utf-8", "NO_COLOR": "1"})


def en_terminal(carpeta, *argumentos, claves=()):
    """Corre un comando en una terminal de verdad y escribe una contraseña cada vez que la pide."""
    claves, salida = list(claves), b""
    hijo, terminal = pty.fork()
    if hijo == 0:
        os.chdir(carpeta)
        os.environ.update(PYTHONIOENCODING="utf-8", NO_COLOR="1", TERM="dumb")
        os.execv(sys.executable, [sys.executable, "-B", *map(str, argumentos)])
    while True:
        try:
            llego = os.read(terminal, 4096)
        except OSError:  # en Linux, así avisa que el programa terminó
            break
        if not llego:
            break
        salida += llego
        if claves and salida.endswith(b": "):
            os.write(terminal, claves.pop(0).encode() + b"\n")
    os.close(terminal)
    estado = os.waitstatus_to_exitcode(os.waitpid(hijo, 0)[1])
    return salida.decode("utf-8").replace("\r\n", "\n"), estado


def flask(carpeta, *argumentos, claves=()):
    return en_terminal(carpeta, "-m", "flask", "--app", "app", *argumentos, claves=claves)


def sql(ruta, consulta, valores=()):
    con = sqlite3.connect(ruta)
    try:
        with con:
            return con.execute(consulta, valores).fetchall()
    finally:
        con.close()


def copia(tmp, nombre):
    carpeta = Path(tmp) / nombre
    shutil.copytree(TRABAJO, carpeta, ignore=shutil.ignore_patterns(".venv", "*.db"))
    return carpeta


# --- Versiones válidas e inválidas para el revisor

app, cuentas, sesiones, pruebas, casos = "app.py", "cuentas.py", "sesiones.py", "test_sesiones.py", "casos.txt"
GALLETA = 'respuesta.set_cookie("sesion", token, httponly=True, samesite="Lax")'
BORRA = 'con.execute("DELETE FROM sesiones WHERE hash_token = ?", (hash_de(token),))'
CONFIRMA = '    with conexion() as con:\n        ' + BORRA
VENCE = ' WHERE s.hash_token = ? AND s.vence_en > ?",\n        (hash_de(token), momento()),'
PREGUNTA = '        persona = sesiones.quien(request.cookies.get("sesion"))\n        if persona is None:\n            return redirect("/entrar", 303)\n'
OTRA_VEZ = '        self.pedir("POST", "/salir", token)\n        self.assertEqual(self.pedir("GET", "/arreglos", token).status_code, 303)\n'
AVISA = "        self.assertEqual(otra_clave.text, otra_cuenta.text)\n"

VALIDAS = {
    "con max_age en la cookie": [(app, GALLETA, GALLETA[:-1] + ', max_age=app.config["MINUTOS_DE_SESION"] * 60)')],
    "con Secure, y avisa": [(app, GALLETA, GALLETA[:-1] + ", secure=True)")],
    "token en hexadecimal": [(sesiones, "secrets.token_urlsafe()", "secrets.token_hex(16)")],
    "vencimiento contado en Python": [
        (sesiones, "    return conexion().execute(\n        \"SELECT p.id,", "    fila = conexion().execute(\n        \"SELECT s.vence_en, p.id,"),
        (sesiones, VENCE, ' WHERE s.hash_token = ?",\n        (hash_de(token),),'),
        (sesiones, "    ).fetchone()\n", '    ).fetchone()\n    return fila if fila and fila["vence_en"] > momento() else None\n')],
    "commit a mano": [(sesiones, CONFIRMA, "    conexion()." + BORRA[4:] + "\n    conexion().commit()")],
    "borra vencidas al entrar": [
        (sesiones, "    with conexion() as con:\n        con.execute(\n",
         '    with conexion() as con:\n        con.execute("DELETE FROM sesiones WHERE vence_en <= ?", (momento(),))\n        con.execute(\n')],
    "el segundo crear-cuenta falla con su error": [
        (cuentas, "    except sqlite3.IntegrityError:\n        raise click.ClickException(", "    except ZeroDivisionError:\n        raise click.ClickException(")],
    "pbkdf2, para un Python sin scrypt": [(cuentas, "generate_password_hash(clave)", 'generate_password_hash(clave, method="pbkdf2")')],
    "deja escrita la cuenta": [
        (app, "error=AVISO)", 'error=AVISO, usuario=request.form.get("usuario", ""))'),
        ("templates/entrar.html", 'name="usuario"', 'name="usuario" value="{{ usuario }}"'),
        (pruebas, AVISA, '        self.assertIn("no coinciden", otra_clave.text)\n        self.assertIn("no coinciden", otra_cuenta.text)\n')],
    "request.form con corchetes": [(app, 'request.form.get("clave", "")', 'request.form["clave"]')],
    "url_for": [(app, "from flask import ", "from flask import url_for, "),
                (app, 'respuesta = redirect("/entrar", 303)', 'respuesta = redirect(url_for("ver_entrada"), 303)')],
    "vence con MINUTOS_DE_SESION negativos": [
        (pruebas, "        self.cambiar_base(\"UPDATE sesiones SET vence_en = '2001-01-01 00:00:00'\")\n",
         '        self.cambiar_base("UPDATE sesiones SET vence_en = datetime(\'now\', \'-1 minute\')")\n')],
    "prueba que mira la fila": [
        (pruebas, OTRA_VEZ, '        self.pedir("POST", "/salir", token)\n        con = sqlite3.connect(self.ruta)\n'
                            '        self.addCleanup(con.close)\n        self.assertEqual(con.execute("SELECT count(*) FROM sesiones").fetchone()[0], 0)\n')],
    "previsión equivocada": [(casos, "| 405 | 405", "| 200 | 405")],
}
INVALIDAS = {
    "guarda la contraseña": [(cuentas, "generate_password_hash(clave)),", "clave),")],
    "SHA-256 para la contraseña": [(cuentas, "generate_password_hash(clave)),", '__import__("hashlib").sha256(clave.encode()).hexdigest()),')],
    "muestra la contraseña": [(cuentas, 'click.echo(f"Lista la cuenta {usuario}.")', "click.echo(clave)")],
    "pisa la cuenta": [(cuentas, "INSERT INTO personas (usuario, nombre, rol, hash_clave) VALUES (?, ?, ?, ?)",
                        "INSERT INTO personas (usuario, nombre, rol, hash_clave) VALUES (?, ?, ?, ?)"
                        " ON CONFLICT (usuario) DO UPDATE SET nombre = excluded.nombre, hash_clave = excluded.hash_clave")],
    "olvida el rol": [(cuentas, "(usuario, nombre, rol, generate", '(usuario, nombre, "vive", generate')],
    "cuenta sin confirmar": [(cuentas, "        with conexion() as con:\n            con.execute(", "        if True:\n            conexion().execute(")],
    "guarda el token": [(sesiones, "(hash_de(token), persona_id", "(token, persona_id"), (sesiones, "(hash_de(token), momento())", "(token, momento())"),
                        (sesiones, "?\", (hash_de(token),))", "?\", (token,))")],
    "token corto": [(sesiones, "secrets.token_urlsafe()", "secrets.token_urlsafe(6)")],
    "token con random": [(sesiones, "import secrets\n", "import random\nimport secrets\n"),
                         (sesiones, "secrets.token_urlsafe()", '"%064x" % random.getrandbits(256)')],
    "siempre el mismo token": [(sesiones, "secrets.token_urlsafe()", '"token-de-siempre-que-no-cambia" + str(persona_id)'),
                               (sesiones, "INSERT INTO", "INSERT OR REPLACE INTO")],
    "sesión sin confirmar": [(sesiones, "    with conexion() as con:\n        con.execute(\n", "    if True:\n        conexion().execute(\n")],
    "ocho horas fijas": [(sesiones, "momento(minutos)),", "momento(480)),")],
    "sin HttpOnly": [(app, "httponly=True, ", "")],
    "sin SameSite": [(app, ', samesite="Lax"', "")],
    "otro nombre de cookie": [(app, 'set_cookie("sesion"', 'set_cookie("s"')],
    "302 al entrar": [(app, 'redirect("/arreglos", 303)', 'redirect("/arreglos")')],
    "200 si no coincide": [(app, "error=AVISO), 422", "error=AVISO)")],
    "sin aviso": [(app, "error=AVISO), 422", "), 422")],
    "avisa que la cuenta no existe": [
        (app, "            return render_template(\"entrar.html\", error=AVISO), 422",
         '            esta = base.conexion().execute("SELECT 1 FROM personas WHERE usuario = ?", (request.form.get("usuario", ""),)).fetchone()\n'
         '            return render_template("entrar.html", error=AVISO if esta else "Esa cuenta no existe."), 422')],
    "abre la sesión antes de comprobar": [
        (app, '        persona = cuentas.comprobar(', '        sesiones.abrir(90, 5)\n        persona = cuentas.comprobar(')],
    "no mira el vencimiento": [(sesiones, " AND s.vence_en > ?", ""), (sesiones, "(hash_de(token), momento())", "(hash_de(token),)")],
    "vencimiento al revés": [(sesiones, "s.vence_en > ?", "s.vence_en < ?")],
    "sirve el hash guardado": [(sesiones, " WHERE s.hash_token = ? AND", " WHERE ? IN (s.hash_token, 'x') AND"),
                               (sesiones, "(hash_de(token), momento())", "(token if len(token) == 64 else hash_de(token), momento())")],
    "una ruta sin preguntar": [(app, '    def ver_arreglo(numero):\n' + PREGUNTA, '    def ver_arreglo(numero):\n        persona = sesiones.quien(request.cookies.get("sesion"))\n')],
    "404 antes de preguntar": [
        (app, '    def ver_arreglo(numero):\n', '    def ver_arreglo(numero):\n        if numero > 100:\n            abort(404)\n')],
    "no dice quién entró": [(app, "arreglos=filas, persona=persona", "arreglos=filas")],
    "salir solo borra la cookie": [(app, '        sesiones.cerrar(request.cookies.get("sesion"))\n', "")],
    "salir sin confirmar": [(sesiones, CONFIRMA, "    conexion()." + BORRA[4:])],
    "salir cierra todas": [(sesiones, BORRA, 'con.execute("DELETE FROM sesiones")')],
    "salir cierra las de la persona": [
        (sesiones, BORRA, 'con.execute("DELETE FROM sesiones WHERE persona_id = (SELECT persona_id FROM sesiones WHERE hash_token = ?)", (hash_de(token),))')],
    "salir solo vence la fila": [(sesiones, BORRA, "con.execute(\"UPDATE sesiones SET vence_en = '2001-01-01 00:00:00' WHERE hash_token = ?\", (hash_de(token),))")],
    "salir con GET": [(app, '@app.post("/salir")', '@app.route("/salir", methods=["GET", "POST"])')],
    "salir no borra la cookie": [(app, '        respuesta.delete_cookie("sesion")\n', "")],
    "salir sin sesión se frena": [(sesiones, "    if token is None:\n        return\n", "")],
    "recuerda en memoria": [
        (sesiones, "def quien(token):\n    if token is None:\n        return None\n    return conexion()",
         "recordadas = {}\n\n\ndef quien(token):\n    if token is None:\n        return None\n    if token not in recordadas:\n"
         "        fila = buscar(token)\n        if fila is None:\n            return None\n        recordadas[token] = fila\n    return recordadas[token]\n\n\n"
         "def buscar(token):\n    return conexion()")],
    "prueba con las cookies del cliente": [
        (pruebas, "use_cookies=False", "use_cookies=True"), (pruebas, 'headers={"Cookie": f"sesion={token}"}', "headers={}")],
    "test_salir sin el último pedido": [(pruebas, OTRA_VEZ, '        self.assertEqual(self.pedir("POST", "/salir", token).status_code, 303)\n')],
    "test_vencida que no mira": [
        (pruebas, "        self.cambiar_base(\"UPDATE sesiones SET vence_en = '2001-01-01 00:00:00'\")\n", '        self.pedir("POST", "/salir", token)\n')],
    "test_mismo_mensaje mira solo el código": [(pruebas, AVISA, "")],
    "una prueba sin escribir": [(pruebas, "    def test_salir(self):\n", '    def test_salir(self):\n        self.fail("falta")\n')],
    "una prueba salteada": [(pruebas, "    def test_salir(self):\n", '    @unittest.skip("después")\n    def test_salir(self):\n')],
    "las pruebas usan tu base": [(pruebas, 'create_app({"DATABASE": str(self.ruta), "TESTING": True})', 'create_app({"TESTING": True})')],
    "modo debug": [(app, "    return app\n", "    app.debug = True\n    return app\n")],
    "no devuelve app": [(app, "\n    return app\n", "\n")],
    "error de sintaxis": [(sesiones, "def quien(token):", "def quien(token)")],
    "observado que no llegó": [(casos, "| 405 | 405", "| 405 | 200")],
    "previsto vacío": [(casos, "| 405 | 405", "| | 405")],
}


def probar_variante(nombre, cambios, sale):
    """Devuelve la línea del informe, o el motivo por el que la variante no salió como debía."""
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = copia(tmp, "trabajo")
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
    motivo = [renglon for renglon in salida.stdout.splitlines() if renglon.startswith(("falta", "       "))]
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


def preparar_base(carpeta):
    """La parte 2, como la hace quien estudia."""
    crear = flask(carpeta, "crear-base")
    una = flask(carpeta, "crear-cuenta", "rsolis", "Renata Solís", claves=[CLAVE, CLAVE])
    otra = flask(carpeta, "crear-cuenta", "taller", "Mantenimiento", "--rol", "mantenimiento", claves=[OTRA, OTRA])
    carga = correr(carpeta, "cargar.py")
    if crear[1] or una[1] or otra[1] or carga.returncode:
        falla(f"la parte 2 no anduvo\n{crear}\n{una}\n{otra}\n{carga.stdout}")
    return crear[0], una[0], carga.stdout


def tapar(texto):
    """Lo que cambia en cada corrida se publica entre corchetes."""
    texto = re.sub(r"scrypt:32768:8:1\$[^ |…]*", "scrypt:32768:8:1$[salt]", texto)
    texto = re.sub(r"\b[0-9a-f]{64}\b", "[SHA-256 del token]", texto)
    texto = re.sub(r"sesion=[\w-]{20,}", "sesion=[token]", texto)
    texto = re.sub(r"20[2-9]\d-\d\d-\d\d \d\d:\d\d:\d\d", "[vencimiento]", texto)
    return re.sub(r"in \d+\.\d+s", "in [segundos]s", texto)


def contrastar(archivos, salidas):
    """Cada salida tiene que estar, igual, en cada archivo. Si no, la muestra."""
    mal = False
    for nombre, salida in salidas.items():
        salida = "\n".join(renglon.rstrip() for renglon in tapar(salida).strip().splitlines())
        print(f"--- {nombre}\n{salida}")
        for archivo in archivos:
            if salida not in (CLASE / archivo).read_text(encoding="utf-8"):
                mal = True
                print(f"^^^ NO COINCIDE con {archivo}")
    if mal:
        falla("hay salidas publicadas que no son las de esta corrida")


def salidas(puerto):
    versiones = f"Python {platform.python_version()}, Flask {version('flask')} y SQLite {sqlite3.sqlite_version}"
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = copia(tmp, "practica")
        crear, cuenta, carga = preparar_base(carpeta)
        repetida = flask(carpeta, "crear-cuenta", "rsolis", "Otra", claves=[OTRA, OTRA])
        exigir(repetida[1] == 1, "la cuenta repetida se rechaza")
        exigir(CLAVE not in cuenta, "la contraseña no se ve en la terminal")
        vacia = correr(carpeta, "mirar.py").stdout
        pedir = lambda *a: correr(carpeta, "pedir.py", *a, "--puerto", puerto).stdout
        intentar = lambda usuario, clave: en_terminal(
            carpeta, "pedir.py", "POST", "/entrar", usuario, "--puerto", puerto, claves=[clave])[0].split("\n", 1)[1]
        with Servidor(carpeta, puerto) as servidor:
            sin_cookie = pedir("GET", "/arreglos")
            otra_clave, no_existe = intentar("rsolis", OTRA), intentar("nadie", OTRA)
            exigir(otra_clave == no_existe, "las dos respuestas que no coinciden son iguales")
            exigir(intentar("cuaderno", OTRA) == no_existe, "la cuenta sin contraseña contesta lo mismo")
            exigir("total: 0" in correr(carpeta, "mirar.py").stdout, "los intentos no dejan filas")
            entrada = intentar("rsolis", CLAVE)
            token = re.search(r"sesion=([^;]+)", entrada)[1]
            exigir(token not in correr(carpeta, "mirar.py").stdout, "el token no está en la base")
            exigir(token not in servidor.registro(), "el token no está en la terminal del servidor")
            segundo = re.search(r"sesion=([^;]+)", intentar("rsolis", CLAVE))[1]
            dos = correr(carpeta, "mirar.py").stdout
            exigir(segundo != token and "total: 2" in dos, "entrar dos veces: dos tokens y dos filas")
            con_token = pedir("GET", "/arreglos", "--token", token)
            cambiada = pedir("GET", "/arreglos", "--token", ("a" if token[0] != "a" else "b") + token[1:])
            exigir(pedir("GET", "/arreglos", "--token", "-" + token).startswith("GET /arreglos -> 303"), "un token que empieza con «-»")
            por_get = pedir("GET", "/salir", "--token", token)
            # Werkzeug arma Allow con un conjunto: el orden cambia de una corrida a otra.
            por_get = por_get.replace("Allow: OPTIONS, POST", "Allow: POST, OPTIONS")
            exigir(pedir("GET", "/arreglos", "--token", token) == con_token, "GET /salir no cierra nada")
            salida = pedir("POST", "/salir", "--token", token)
            despues = pedir("GET", "/arreglos", "--token", token)
            exigir(despues == sin_cookie == cambiada, "después de salir, sin cookie y con una letra cambiada: la misma respuesta")
            exigir(pedir("GET", "/arreglos", "--token", segundo) == con_token, "la otra sesión sigue")
            vencer = correr(carpeta, "mirar.py", "vencer").stdout
            exigir("2001-01-01" in vencer and pedir("GET", "/arreglos", "--token", segundo) == sin_cookie, "vencida, no entra")
        # El error plantado: cambiar los minutos no cambia las sesiones abiertas.
        antes = dos.split("sesiones (")[1]
        app_py = (carpeta / "app.py").read_text(encoding="utf-8")
        with Servidor(carpeta, puerto):
            intentar("rsolis", CLAVE)
        abierta = sql(carpeta / "arreglos.db", "SELECT max(vence_en) FROM sesiones")
        (carpeta / "app.py").write_text(app_py.replace('"MINUTOS_DE_SESION"] = 480', '"MINUTOS_DE_SESION"] = 60'), encoding="utf-8")
        with Servidor(carpeta, puerto):
            intentar("rsolis", CLAVE)
        horas = sorted(f[0] for f in sql(carpeta / "arreglos.db", "SELECT vence_en FROM sesiones WHERE vence_en > '2002'"))
        exigir(len(horas) == 2 and horas[1] == abierta[0][0] and horas[0] < horas[1], "bajar los minutos no toca la sesión abierta")
        (carpeta / "app.py").write_text(app_py, encoding="utf-8")
        exigir(antes.count("rsolis") == 2, "las dos filas son de rsolis")
        # Las pruebas, con la línea que borra y sin ella.
        bien = correr(carpeta, "-m", "unittest", "-v", "test_sesiones")
        sesiones_py = (carpeta / "sesiones.py").read_text(encoding="utf-8")
        (carpeta / "sesiones.py").write_text(sesiones_py.replace(BORRA, "pass"), encoding="utf-8")
        exigir(BORRA in sesiones_py, "la línea que borra está")
        mal = correr(carpeta, "-m", "unittest", "-v", "test_sesiones")
        exigir(bien.returncode == 0 and mal.returncode == 1, "las pruebas pasan, y sin el DELETE fallan")
        exigir(mal.stdout.count("FAIL:") == 1 and "FAIL: test_salir" in mal.stdout, "falla solo test_salir")
    contrastar(["practica.md", "practica.en.md"], {
        "crear-base": crear, "crear-cuenta": cuenta, "repetida": repetida[0].strip().splitlines()[-1], "cargar": carga, "mirar": vacia,
        "no coincide": otra_clave, "entrar": entrada, "dos sesiones": dos.split("sesiones (")[1].split("\n", 1)[1],
        "sin cookie": sin_cookie, "con el token": con_token, "GET /salir": por_get, "salir": salida,
        "pruebas": bien.stdout,
        "sin el DELETE": mal.stdout[mal.stdout.index("AssertionError"):]})
    contrastar(["solucion-practica.md", "solucion-practica.en.md"], {"sin el DELETE": "AssertionError: 200 != 303"})
    contrastar(["solucion-practica.md"], {"versiones": versiones})
    contrastar(["solucion-practica.en.md"], {"versiones": versiones.replace(" y ", " and ")})


# --- Lo que afirman los textos

def lecturas():
    """El programa del club, la función del taller, los hashes y la prueba que no avisa."""
    import secrets
    sys.path.insert(0, str(TRABAJO))
    import flask
    import sesiones as modulo
    from werkzeug.security import check_password_hash, generate_password_hash
    for final in (".md", ".en.md"):
        exec(bloques("lectura-2" + final)[0], {"generate_password_hash": generate_password_hash, "check_password_hash": check_password_hash})
        una, otra = generate_password_hash("remo"), generate_password_hash("remo")
        exigir(una != otra and check_password_hash(una, "remo") and not check_password_hash(una, "otra") and una.count("$") == 2,
               "el salt cambia, se comprueba con la función y hay dos $")
        exigir(len(secrets.token_urlsafe()) == 43 and secrets.DEFAULT_ENTROPY == 32, "32 bytes al azar")
        # El club: la ruta de la lectura 1 y la prueba de la lectura 3, con la fila borrada y sin borrar.
        for borra in (True, False):
            club = flask.Flask("club")
            club.config["TESTING"] = True
            abiertas = {}

            @club.post("/salir")
            def salir():
                if borra:
                    abiertas.pop(flask.request.cookies.get("turno"), None)
                respuesta = flask.redirect("/entrar", 303)
                respuesta.delete_cookie("turno")
                return respuesta

            @club.get("/turnos")
            def turnos():
                return "Hola" if flask.request.cookies.get("turno") in abiertas else flask.redirect("/entrar", 303)

            exec(bloques("lectura-1" + final)[0], {
                "app": club, "request": flask.request, "redirect": flask.redirect, "secrets": secrets,
                "render_template": lambda nombre, error: error, "guardar_sesion": abiertas.__setitem__,
                "comprobar": lambda cuenta, clave: {"id": 1} if (cuenta, clave) == ("julia", "c") else None})
            galleta = club.test_client().post("/entrar", data={"cuenta": "julia", "clave": "c"}).headers["Set-Cookie"]
            exigir(re.fullmatch(r"turno=[\w-]{43}; HttpOnly; Path=/; SameSite=Lax", galleta), "la cookie del club")
            exigir(club.test_client().post("/entrar", data={"cuenta": "x"}).status_code == 422, "422 si no coincide")
            exec(bloques("lectura-3" + final)[0], {"app": club, "CLAVE": "c"})
            exigir(len(abiertas) == (1 if borra else 2), f"la prueba del club pasa, con la fila borrada = {borra}")
        # El taller: los huecos.
        taller = bloques("lectura-2" + final)[1]
        for hueco in ("?", ">", "hash_de(token)"):
            taller = taller.replace("…", hueco, 1)
        con = sqlite3.connect(":memory:")
        con.executescript("CREATE TABLE socias (id INTEGER, nombre TEXT); INSERT INTO socias VALUES (1, 'Ada');"
                          "CREATE TABLE sesiones (hash_token TEXT, socia_id INTEGER, vence_en TEXT)")
        con.execute("INSERT INTO sesiones VALUES (?, 1, ?), (?, 1, ?)",
                    (modulo.hash_de("vale"), modulo.momento(5), modulo.hash_de("vieja"), modulo.momento(-5)))
        espacio = {"conexion": lambda: con, "hash_de": modulo.hash_de, "ahora": modulo.momento}
        exec(taller, espacio)
        exigir([espacio["quien"](t) for t in ("vale", "vieja", "no", None)] == [("Ada",), None, None, None], "la función completa")
    # Los chequeos y las preguntas finales que se pueden comprobar.
    exigir(con.execute("SELECT '2027-04-05 9:30:00' > '2027-04-05 13:00:00', '2027-04-05 09:30:00' > '2027-04-05 13:00:00'").fetchone() == (1, 0),
           "sin el cero, las 9:30 quedan después de las 13")
    exigir(con.execute("SELECT '2001-01-01 9:30:00' > '2027-04-05 13:00:00'").fetchone() == (0,), "con 2001 no se nota")
    exigir(re.fullmatch("[0-9a-f]{64}", modulo.hash_de("' OR 1=1")), "hash_de devuelve solo letras y números")
    with tempfile.TemporaryDirectory() as tmp:
        ruta = Path(tmp) / "r.db"
        sql(ruta, "CREATE TABLE reservas (id INTEGER)"), sql(ruta, "INSERT INTO reservas VALUES (8)")
        suelta = sqlite3.connect(ruta)
        suelta.execute("DELETE FROM reservas WHERE id = ?", (8,))
        suelta.close()
        exigir(sql(ruta, "SELECT * FROM reservas") == [(8,)], "sin confirmar, la reserva 8 sigue")


def caso():
    """La huerta, como está y corregida, en los dos idiomas."""
    import secrets
    sys.path.insert(0, str(TRABAJO))
    import flask
    from sesiones import hash_de, momento
    for final in (".md", ".en.md"):
        dado = [b for b in bloques("practica" + final) if "huerta" in b][0]
        arreglos = bloques("solucion-practica" + final)
        guarda, nueva = arreglos[4], arreglos[5]
        bien = re.sub(r"    with conexion\(\) as con:\n        con\.execute\(\n.*?\n        \)\n", lambda _: guarda, dado, count=1, flags=re.S)
        bien = re.sub(r"def quien\(token\):.*?\.fetchone\(\)\n", lambda _: nueva, bien, count=1, flags=re.S)
        exigir(bien.count("hash_de(token)") == 2, "la corrección entra en los dos lugares")
        for codigo, columna, corregido in ((dado, "token", False), (bien, "hash_token", True)):
            con = sqlite3.connect(":memory:")
            con.row_factory = sqlite3.Row
            con.executescript(f"CREATE TABLE socias (id INTEGER, nombre TEXT); INSERT INTO socias VALUES (1, 'Olga'), (2, 'Pía');"
                              f"CREATE TABLE sesiones ({columna} TEXT, socia_id INTEGER, vence_en TEXT)")
            huerta = flask.Flask("huerta")
            huerta.config["TESTING"] = True
            exec(codigo, {"app": huerta, "request": flask.request, "redirect": flask.redirect, "secrets": secrets,
                          "conexion": lambda: con, "momento": momento, "hash_de": hash_de,
                          "render_template": lambda nombre, **k: k.get("error") or k["socia"]["nombre"],
                          "comprobar": lambda cuenta, clave: {"olga": {"id": 1}, "pia": {"id": 2}}.get(cuenta)})
            cliente = huerta.test_client(use_cookies=False)

            def entrar(cuenta):
                galleta = cliente.post("/entrar", data={"cuenta": cuenta, "clave": "c"}).headers["Set-Cookie"]
                exigir("HttpOnly" in galleta and "Max-Age=28800" in galleta, "frase 5: HttpOnly")
                return re.search("huerta=([^;]+)", galleta)[1]

            def ver(token):
                return cliente.get("/herramientas", headers={"Cookie": f"huerta={token}"}).status_code

            telefono, compu, pia = entrar("olga"), entrar("olga"), entrar("pia")
            guardado = [f[0] for f in con.execute(f"SELECT {columna} FROM sesiones")]
            exigir((telefono in guardado) is not corregido and (ver(guardado[0]) == 200) is not corregido, "frase 3: lo que hay en la base")
            exigir(cliente.get("/herramientas").status_code == 303, "sin cookie, 303")
            cliente.post("/salir", headers={"Cookie": f"huerta={telefono}"})
            exigir((ver(telefono), ver(compu), ver(pia)) == (303, 303, 200), "frases 2 y 4: salir cierra las dos de Olga")
            con.execute("UPDATE sesiones SET vence_en = '2001-01-01 00:00:00'")
            exigir(ver(pia) == (303 if corregido else 200), "frase 1: el vencimiento")
            # La prueba de la frase 6, sin la línea del DELETE.
            otra = flask.Flask("otra")
            otra.config["TESTING"] = True
            sin_borrar = re.sub(r"con\.execute\(\"DELETE.*\n", "pass\n", codigo)
            exigir(sin_borrar != codigo, "se quitó el DELETE")
            exec(sin_borrar, {"app": otra, "request": flask.request, "redirect": flask.redirect, "secrets": secrets,
                              "conexion": lambda: con, "momento": momento, "hash_de": hash_de,
                              "render_template": lambda nombre, **k: "x", "comprobar": lambda cuenta, clave: {"id": 1}})
            navegador_ = otra.test_client()
            navegador_.post("/entrar", data={"cuenta": "olga", "clave": "c"})
            exigir(navegador_.get("/herramientas").status_code == 200, "adentro")
            navegador_.post("/salir")
            exigir(navegador_.get("/herramientas").status_code == 303, "frase 6: sin el DELETE, esa prueba pasa igual")


def preguntas():
    """El archivo barrial, de la última pregunta."""
    sys.path.insert(0, str(TRABAJO))
    from sesiones import hash_de, momento
    for final in ("json", "en.json"):
        datos = json.loads((CLASE / f"autoevaluacion.{final}").read_text(encoding="utf-8"))["preguntas"]
        abierta = datos["final-5"] if final == "en.json" else datos[-1]
        codigo = re.search(r"```python\n(.*?)```", abierta["enunciado"], re.S)[1]
        con = sqlite3.connect(":memory:")
        con.executescript("CREATE TABLE personas (id INTEGER, nombre TEXT); INSERT INTO personas VALUES (1, 'Lía');"
                          "CREATE TABLE sesiones (hash_token TEXT, persona_id INTEGER, vence_en TEXT)")
        for token in ("usado", "nuevo", "vence"):
            con.execute("INSERT INTO sesiones VALUES (?, 1, ?)", (hash_de(token), momento(5)))
        espacio = {"conexion": lambda: con, "hash_de": hash_de, "momento": momento}
        exec(codigo, espacio)
        quien, cerrar = espacio["quien"], espacio["cerrar"]
        exigir(quien("usado") and quien("vence"), "entran los dos")
        cerrar("usado"), cerrar("nuevo")
        con.execute("UPDATE sesiones SET vence_en = '2001-01-01 00:00:00'")
        exigir(quien("usado") is not None and quien("nuevo") is None and quien("vence") is not None,
               "el usado sigue, el nuevo no, el vencido sigue")
        espacio["recordadas"].clear()
        exigir(quien("usado") is None and quien("vence") is None, "después de reiniciar, no")


def navegador(puerto):
    """Entra y sale en Chrome, sin ventana, con WebDriver."""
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
        s = f"/session/{sesion['sessionId']}"
        script = lambda texto, *a: orden("POST", s + "/execute/sync", {"script": texto, "args": list(a)})

        def esperar(ruta, que):
            for _ in range(100):
                if orden("GET", s + "/url").endswith(ruta) and script("return document.readyState") == "complete":
                    print("bien", que)
                    return
                time.sleep(0.1)
            falla(f"{que}: quedó en {orden('GET', s + '/url')}")

        with tempfile.TemporaryDirectory() as tmp:
            lugar = copia(tmp, "navegador")
            preparar_base(lugar)
            with Servidor(lugar, puerto) as servidor:
                orden("POST", s + "/url", {"url": f"http://127.0.0.1:{puerto}/arreglos"})
                esperar("/entrar", "en Chrome, sin sesión lleva a /entrar")
                entrar = ("document.querySelector('#usuario').value = arguments[0]; document.querySelector('#clave').value = arguments[1];"
                          "document.querySelector('form').requestSubmit()")
                script(entrar, "rsolis", OTRA)
                for _ in range(100):
                    if script("return !!document.querySelector('[role=alert]')"):
                        break
                    time.sleep(0.1)
                exigir("no coinciden" in script("return document.querySelector('[role=alert]').innerText"), "en Chrome, el aviso")
                script(entrar, "rsolis", CLAVE)
                esperar("/arreglos", "en Chrome, entra")
                exigir("Renata Solís" in script("return document.body.innerText"), "en Chrome, dice quién entró")
                galleta = orden("GET", s + "/cookie/sesion")
                print({k: v for k, v in galleta.items() if k != "value"})
                exigir(galleta["httpOnly"] and galleta["sameSite"] == "Lax" and not galleta["secure"], "en Chrome, los atributos")
                exigir(script("return document.cookie") == "", "en Chrome, document.cookie da un texto vacío")
                exigir(script("return fetch('/arreglos').then(r => r.redirected)") is False, "en Chrome, fetch manda la cookie HttpOnly")
                script("document.querySelector('header form').requestSubmit()")
                esperar("/entrar", "en Chrome, el botón Salir")
                exigir(orden("GET", s + "/cookie") == [], "en Chrome, la cookie se borró")
                pedidos = servidor.registro().count("GET /arreglos")
                orden("POST", s + "/back", {})
                time.sleep(1)
                print("Atrás:", orden("GET", s + "/url").rsplit("/", 1)[1], "| dice quién:", "Renata" in script("return document.body.innerText"),
                      "| pedidos nuevos:", servidor.registro().count("GET /arreglos") - pedidos)
                orden("POST", s + "/refresh", {})
                esperar("/entrar", "en Chrome, al recargar lleva a /entrar")
                # El error plantado, afirmación 8: el formulario de otra página, tal como lo publica la clase.
                abiertas = lambda: sql(lugar / "arreglos.db", "SELECT count(*) FROM sesiones")[0][0]
                otra = Path(tmp) / "otra"
                otra.mkdir()
                puerto_otra = str(int(puerto) + 2)
                ajeno = subprocess.Popen([sys.executable, "-m", "http.server", puerto_otra, "--bind", "127.0.0.1"],
                                         cwd=otra, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                try:
                    for final in (".md", ".en.md"):
                        formulario = re.search(r"`(<form .*?</form>)`", (CLASE / f"error-solucion{final}").read_text(encoding="utf-8"))[1]
                        exigir("127.0.0.1:8091/salir" in formulario, "la página ajena apunta a la aplicación")
                        (otra / "otra.html").write_text(formulario.replace(":8091/", f":{puerto}/"), encoding="utf-8")
                        for anfitrion, quedan in (("localhost", 1), ("127.0.0.1", 0)):
                            orden("POST", s + "/url", {"url": f"http://127.0.0.1:{puerto}/entrar"})
                            script(entrar, "rsolis", CLAVE)
                            esperar("/arreglos", "en Chrome, entra otra vez")
                            exigir(abiertas() == 1, "hay una sola sesión abierta")
                            for intento in range(50):
                                try:
                                    urllib.request.urlopen(f"http://127.0.0.1:{puerto_otra}/otra.html", timeout=5).close()
                                    break
                                except OSError:
                                    time.sleep(0.1)
                            orden("POST", s + "/url", {"url": f"http://{anfitrion}:{puerto_otra}/otra.html"})
                            boton = orden("POST", s + "/element", {"using": "css selector", "value": "button"})
                            orden("POST", f"{s}/element/{next(iter(boton.values()))}/click", {})
                            esperar("/entrar", f"en Chrome, el botón de la página de {anfitrion}")
                            exigir(abiertas() == quedan, f"desde {anfitrion}, sesiones que quedan: {quedan}")
                            sql(lugar / "arreglos.db", "DELETE FROM sesiones")
                finally:
                    ajeno.terminate()
                    ajeno.wait()
        orden("DELETE", s)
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
