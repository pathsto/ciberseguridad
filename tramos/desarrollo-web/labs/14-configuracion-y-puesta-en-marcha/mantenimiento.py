"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Prueba el código que publican los textos de clases/14-configuracion-y-puesta-en-marcha, sin
copiarlo acá, y compara las salidas publicadas con las de esta corrida.
Uso, con el Python del entorno: mantenimiento.py <orden> [argumentos]. Lo llama probar.sh.
"""
import contextlib
import json
import os
import re
import shutil
import signal
import socket
import sqlite3
import subprocess
import sys
import tempfile
import textwrap
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CLASE = AQUI.parents[1] / "clases/14-configuracion-y-puesta-en-marcha"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
SOLUCION = {"es": "solucion-practica.md", "en": "solucion-practica.en.md"}
PRACTICA = {"es": "practica.md", "en": "practica.en.md"}
UNO, DOS = 8141, 8142  # los puertos que publica la práctica


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def exigir(condicion, texto):
    if not condicion:
        falla(texto)


def leido(archivo):
    return (CLASE / archivo).read_text(encoding="utf-8")


def bloque(archivo, comienzo, lenguaje="python"):
    """El bloque de código que empieza así, con sus espacios."""
    todos = re.findall(rf"^```{lenguaje}\n(.*?)^```$", leido(archivo), re.S | re.M)
    suyos = [b for b in todos if b.lstrip().startswith(comienzo)]
    exigir(suyos, f"{archivo} no tiene un bloque que empiece con {comienzo}")
    return suyos[0]


def leeme_de(archivo):
    return re.search(r"^````markdown\n(.*?)^````$", leido(archivo), re.S | re.M)[1]


def cambiar(ruta, antes, despues):
    texto = ruta.read_text(encoding="utf-8")
    exigir(antes in texto, f"no encontré en {ruta.name}: {antes}")
    ruta.write_text(texto.replace(antes, despues, 1), encoding="utf-8")


def git(carpeta, *orden):
    return subprocess.run(["git", "-C", str(carpeta), *orden], check=True, text=True, stdout=subprocess.PIPE).stdout


def correr(carpeta, *orden, entorno=None):
    return subprocess.run([sys.executable, "-B", *orden], cwd=carpeta, text=True, encoding="utf-8",
                          env={**limpio(), **(entorno or {})}, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def limpio():
    return {**{k: v for k, v in os.environ.items() if not k.startswith("ARREGLOS_")}, "PYTHONIOENCODING": "utf-8"}


def variables(ruta, puerto, secure="false"):
    return {"ARREGLOS_DATABASE": str(ruta), "ARREGLOS_PUERTO": str(puerto), "ARREGLOS_COOKIE_SECURE": secure}


def resolver(idioma="es", app=None, con_leeme=True):
    """Hace lo que dice la solución publicada y lo guarda en un commit."""
    app, archivo = app or TRABAJO / "cooperativa", SOLUCION[idioma]
    (app / "configuracion.py").write_text(bloque(archivo, '"""'), encoding="utf-8")
    cambiar(app / "app.py",
            '        respuesta.set_cookie(sesiones.COOKIE, sesiones.abrir(cuentas[0]["id"]),\n'
            '                             secure=False, httponly=True, samesite="Lax")\n', bloque(archivo, "respuesta.set_cookie"))
    cambiar(app / "sesiones.py", "MINUTOS = 480  # Parte 2: está fijo. / Part 2: it's fixed.\n", "")
    cambiar(app / "sesiones.py", "import abort, redirect", "import abort, current_app, redirect")
    cambiar(app / "sesiones.py", "    vence = ahora() + timedelta(minutes=MINUTOS)\n", bloque(archivo, "vence ="))
    prueba = (app / "test_app.py").read_text(encoding="utf-8")
    prueba, veces = re.subn(r"    def test_cookie_secure.*?\n\n", lambda _: bloque(archivo, "def test_cookie_secure") + "\n", prueba, flags=re.S)
    exigir(veces == 1, "no encontré test_cookie_secure")
    (app / "test_app.py").write_text(prueba, encoding="utf-8")
    servir = (app / "servir.py").read_text(encoding="utf-8")
    (app / "servir.py").write_text(servir[:servir.index("if __name__")] + bloque(archivo, "if __name__"), encoding="utf-8")
    cambiar(app / "app.py", "from datetime import datetime\n", "import sqlite3\nfrom datetime import datetime\n")
    texto = (app / "app.py").read_text(encoding="utf-8")
    texto, veces = re.subn(r'    @app\.get\("/estado"\)\n.*?return "en marcha\\n"\n', lambda _: bloque(archivo, '@app.get("/estado")'), texto, flags=re.S)
    exigir(veces == 1, "no encontré /estado")
    (app / "app.py").write_text(texto, encoding="utf-8")
    with (app / ".gitignore").open("a", encoding="utf-8") as reglas:
        reglas.write(bloque(archivo, "*.db", "text"))
    if con_leeme:
        (app / "README.md").write_text(leeme_de(archivo), encoding="utf-8")
    git(app, "add", "--all")
    git(app, "commit", "--quiet", "-m", "Solución")
    valores = dict(re.findall(r"^\| (\d+) \| (\w+) \|", leido(archivo), re.M))
    tabla = app.parent / "comprobaciones.txt"
    renglones = [re.sub(r"\| \|\s*$", f"| {valores[r.split()[0]]} | {valores[r.split()[0]]}", r) if r[:1].isdigit() else r
                 for r in tabla.read_text(encoding="utf-8").splitlines()]
    tabla.write_text("\n".join(renglones) + "\n", encoding="utf-8")


@contextlib.contextmanager
def preparada(idioma="es", con_leeme=True, resuelta=True):
    """Una copia nueva, preparada con laboratorio.py. Devuelve la carpeta cooperativa."""
    with tempfile.TemporaryDirectory() as tmp:
        trabajo = Path(tmp).resolve() / "trabajo"
        hecho = correr(AQUI, "laboratorio.py", "preparar", idioma, entorno={"TRABAJO": str(trabajo)})
        exigir(hecho.returncode == 0, hecho.stdout)
        if resuelta:
            resolver(idioma, trabajo / "cooperativa", con_leeme)
        yield trabajo / "cooperativa"


def abierto(puerto):
    with socket.socket() as prueba:
        prueba.settimeout(1)
        return prueba.connect_ex(("127.0.0.1", puerto)) == 0


class Servidor:
    """Un servidor en su propio grupo de procesos. Espera a que el puerto conteste."""

    def __init__(self, carpeta, orden, entorno, puerto, espera=60):
        exigir(not abierto(puerto), f"el puerto {puerto} ya estaba en uso")
        self.puerto, self.archivo = puerto, tempfile.TemporaryFile("w+", encoding="utf-8")
        self.proceso = subprocess.Popen(orden, cwd=carpeta, env=entorno, stdout=self.archivo,
                                        stderr=subprocess.STDOUT, start_new_session=True)
        limite = time.monotonic() + espera
        while not abierto(puerto):
            if self.proceso.poll() is not None or time.monotonic() > limite:
                self.__exit__()
                falla("el servidor no arrancó\n" + self.registro())
            time.sleep(0.1)

    def registro(self):
        # Con os.pread, y no con seek: el servidor escribe desde esa misma posición, y si se mueve pisa lo anterior.
        return os.pread(self.archivo.fileno(), os.fstat(self.archivo.fileno()).st_size, 0).decode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *_):
        with contextlib.suppress(ProcessLookupError):
            os.killpg(self.proceso.pid, signal.SIGINT)
        try:
            self.proceso.wait(10)
        except subprocess.TimeoutExpired:
            os.killpg(self.proceso.pid, signal.SIGKILL)
            self.proceso.wait()


def servidor(app, ruta, puerto, secure="false"):
    return Servidor(app, [sys.executable, "-B", "servir.py"], {**limpio(), **variables(ruta, puerto, secure)}, puerto)


def pedir(app, puerto, *resto):
    return correr(app, str(AQUI / "herramientas/pedir.py"), str(puerto), *resto).stdout.strip()


def contrastar(archivo, salidas):
    """Cada salida tiene que estar, igual, en el archivo. Si no, la muestra."""
    mal, texto = False, leido(archivo)
    for nombre, salida in salidas:
        salida = "\n".join(renglon.rstrip() for renglon in salida.strip().splitlines())
        print(f"--- {nombre}\n{salida}")
        if salida not in texto:
            mal = True
            print(f"^^^ NO COINCIDE con {archivo}")
    return mal


def primeras(salida, patron):
    """El renglón del código y el que muestra el patrón: la página entera no hace falta."""
    renglones = salida.splitlines()
    return "\n".join([renglones[0]] + [r.strip() for r in renglones[1:] if re.search(patron, r)])


def salidas(idioma):
    """Las partes 2, 3 y 5, en la carpeta cooperativa resuelta."""
    ver = []
    with preparada(idioma) as app:
        base, renombrada = app / "arreglos.db", app / "guardada.db"

        def corto(texto):
            return texto.replace(str(app), "/…/cooperativa")

        dicho = "import sys; from configuracion import leer; print(leer({}))"
        ver.append(("parte 2, leer sin dos variables", correr(app, "-c", dicho.format("{'ARREGLOS_PUERTO': '8141'}")).stdout))
        todas = variables("/tmp/arreglos.db", 8141, "False")
        ver.append(("parte 2, False con mayúscula", correr(app, "-c", dicho.format(repr(todas))).stdout))
        for secure in ("true", "false"):
            guion = ("import os\nfrom app import create_app\nfrom configuracion import leer\nfrom crear_base import crear\n"
                     "config = leer(os.environ)\ncrear(config['DATABASE'])\n"
                     "r = create_app(config).test_client().post('/entrar', data={'usuario': 'taller', 'clave': 'solo-para-practicar'})\n"
                     "print(r.headers['Set-Cookie'])")
            galleta = correr(app, "-c", guion, entorno=variables(app.parent / f"{secure}.db", 8141, secure)).stdout
            ver.append((f"parte 2, Set-Cookie con {secure}", re.sub(r"sesion=[\w-]+", "sesion=…", galleta)))
        bien = correr(app, "-m", "unittest").stdout
        exigir(bien.strip().endswith("OK"), bien)
        ver.append(("parte 2, las pruebas", re.sub(r"in [\d.]+s", "in …s", "\n".join(bien.strip().splitlines()[-3:]))))
        original = (app / "app.py").read_text(encoding="utf-8")
        for fijo, caso in (("False", "True"), ("True", "False")):
            cambiar(app / "app.py", 'secure=app.config["COOKIE_SECURE"]', f"secure={fijo}")
            mal = correr(app, "-m", "unittest").stdout
            (app / "app.py").write_text(original, encoding="utf-8")
            print(f"con secure={fijo} fijo:", re.findall(r"^FAIL.*", mal, re.M))
            exigir(re.findall(r"^FAIL: .*\(secure=(\w+)\)", mal, re.M) == [caso] and "FAILED (failures=1)" in mal, mal)

        ver.append(("parte 3, sin variables", correr(app, "servir.py").stdout))
        ver.append(("parte 3, crear la base", correr(app, "crear_base.py", entorno=variables(base, UNO)).stdout))
        with servidor(app, base, UNO) as uno:
            ver.append(("parte 3, el aviso del servidor", corto(uno.registro())))
            escucha = correr(app, str(AQUI / "herramientas/escucha.py"), str(UNO)).stdout
            ver.append(("parte 3, escucha.py", escucha))
            ver.append(("parte 3, /estado", pedir(app, UNO, "GET", "/estado")))
            base.rename(renombrada)
            ver.append(("parte 3, /estado con la base renombrada", pedir(app, UNO, "GET", "/estado")))
            entrada = pedir(app, UNO, "POST", "/entrar", "usuario=taller", "clave=solo-para-practicar")
            ver.append(("parte 3, POST /entrar con la base renombrada", entrada))
            exigir(not re.search(r"sqlite|Traceback|arreglos\.db", entrada), "la página del 500 muestra de más")
            renombrada.rename(base)
            exigir("200 OK" in pedir(app, UNO, "GET", "/estado"), "no se recuperó")
            registro = uno.registro()
            ver.append(("parte 3, el final del error en la terminal", registro.strip().splitlines()[-1]))
            exigir("Exception on /entrar [POST]" in registro and "conexion" in registro, registro)
            otro = correr(app, "servir.py", entorno=variables(base, UNO)).stdout.strip().splitlines()[-1]
            print("el mismo puerto dos veces:", otro)
            exigir("Address already in use" in otro, otro)
            exigir("Errno" in pedir(app, DOS, "GET", "/estado"), "8142 contestó sin servidor")
        estado = git(app, "status", "--porcelain")
        exigir(estado == "", f"git status: {estado}")
        # Sin host, contesta también por la otra dirección.
        cambiar(app / "servir.py", 'host="127.0.0.1", ', "")
        with servidor(app, base, UNO):
            abierta = correr(app, str(AQUI / "herramientas/escucha.py"), str(UNO)).stdout
        print("sin host:", abierta)
        exigir(re.findall(r": (\w+)$", abierta, re.M) == ["si", "si"], "sin host no contestó por las dos")
        git(app, "checkout", "--quiet", "servir.py")

        # La parte 5.
        for nombre, puerto in (("uno.db", UNO), ("dos.db", DOS)):
            correr(app, "crear_base.py", entorno=variables(app / nombre, puerto))
        with servidor(app, app / "uno.db", UNO), servidor(app, app / "dos.db", DOS):
            carga = pedir(app, UNO, "POST", "/arreglos", "--como", "taller", "titulo=Puerta que no cierra", "detalle=Roza abajo.", "sector=Entrada")
            ver.append(("parte 5, cargar en uno", "\n".join(carga.splitlines()[:2])))
            for puerto, total in ((UNO, 4), (DOS, 3)):
                lista = primeras(pedir(app, puerto, "GET", "/arreglos", "--como", "taller"), "Total")
                exigir(f"Total: {total}." in lista, lista)
                ver.append((f"parte 5, la lista en {puerto}", lista))
            (app / "uno.db").rename(app / "otro.db")
            for puerto, codigo in ((UNO, "503"), (DOS, "200")):
                exigir(f"-> {codigo}" in pedir(app, puerto, "GET", "/estado"), f"/estado en {puerto}")
    if contrastar(PRACTICA[idioma], ver):
        falla("hay salidas publicadas que no son las de esta corrida")


def bash_limpio(clon, orden):
    """Una terminal nueva: sin entorno activado ni variables. Solo lo que hace falta para que exista."""
    return ["bash", "-c", "set -e\n" + orden], {"HOME": str(clon.parent), "PATH": "/usr/local/bin:/usr/bin:/bin", "LANG": "C.UTF-8"}


def ordenes(leeme):
    return "".join(re.findall(r"^```sh\n(.*?)^```$", leeme, re.S | re.M))


def readme(idioma):
    """La parte 4: el README de partida se frena donde dice la solución, y el corregido alcanza."""
    with preparada(idioma, con_leeme=False) as app:
        clon = app.parent / "limpia"
        git(app.parent, "clone", "--quiet", "cooperativa", "limpia")
        exigir(sorted(set(p.name for p in clon.iterdir()) & {".venv", "arreglos.db", "__pycache__"}) == [], "el clon trajo de más")

        def probar(orden):
            comando, entorno = bash_limpio(clon, orden)
            return subprocess.run(comando, cwd=clon, env=entorno, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

        paso = probar(ordenes((clon / "README.md").read_text(encoding="utf-8")))
        ultimo = paso.stdout.strip().splitlines()[-1]
        print("el README de partida:", ultimo)
        exigir(paso.returncode and "No module named 'waitress'" in ultimo, paso.stdout)
        mal = contrastar(PRACTICA[idioma], [("parte 4, el README de partida", ultimo)])
        activar = "source .venv/bin/activate\n"
        probar(activar + "python -m pip install -r requirements.txt")
        paso = probar(activar + "python servir.py")
        print("después de instalar:", paso.stdout.strip())
        exigir(paso.returncode and "ARREGLOS_DATABASE" in paso.stdout and "Traceback" not in paso.stdout, paso.stdout)
        poner = activar + f'export ARREGLOS_DATABASE="$PWD/arreglos.db" ARREGLOS_PUERTO={UNO} ARREGLOS_COOKIE_SECURE=false\n'
        comando, entorno = bash_limpio(clon, poner + "exec python servir.py")
        with Servidor(clon, comando, entorno, UNO):
            for usuario, codigo in (("taller", "500"), (None, None), ("persona", "422"), ("taller", "303")):
                if usuario is None:
                    print(probar(poner + "python crear_base.py").stdout.strip())
                    continue
                llego = pedir(clon, UNO, "POST", "/entrar", f"usuario={usuario}", "clave=solo-para-practicar")
                print("entrar con", usuario, llego.splitlines()[0])
                exigir(f"-> {codigo}" in llego and ("no coinciden" in llego) == (codigo == "422"), llego)

        (app / "README.md").write_text(leeme_de(SOLUCION[idioma]), encoding="utf-8")
        git(app, "commit", "--quiet", "--all", "-m", "README")
        git(app.parent, "clone", "--quiet", "cooperativa", "limpia-2")
        clon = app.parent / "limpia-2"
        comando, entorno = bash_limpio(clon, ordenes((clon / "README.md").read_text(encoding="utf-8")))
        with Servidor(clon, comando, entorno, UNO, espera=240) as uno:
            print(uno.registro())
            exigir("-> 303" in pedir(clon, UNO, "POST", "/entrar", "usuario=taller", "clave=solo-para-practicar"), "no se pudo entrar")
            exigir("Total: 3." in pedir(clon, UNO, "GET", "/arreglos", "--como", "taller"), "no se ve la lista")
            exigir("\nOK" in uno.registro(), "las pruebas no pasaron")
        estado = git(clon, "status", "--porcelain")
        print(f"git status --porcelain en el clon: {estado!r}")
        exigir(estado == "" and (clon / "arreglos.db").exists(), "el clon no quedó limpio")
        if mal:
            falla("hay salidas publicadas que no son las de esta corrida")


def intentar(funcion, *argumentos):
    try:
        return funcion(*argumentos)
    except (SystemExit, KeyError) as error:
        return f"{type(error).__name__}: {error}"


def lecturas():
    """El club, la sala de ensayo, el centro cultural y lo que dicen de Flask y de SQLite."""
    from flask import Flask
    for final in (".md", ".en.md"):
        espacio = {}
        exec(bloque("lectura-1" + final, "import sys"), espacio)
        club = espacio["leer"]
        for entorno, espera in (({}, "CLUB_DATABASE"), ({"CLUB_DATABASE": ""}, "CLUB_DATABASE"),
                                ({"CLUB_DATABASE": "/x", "CLUB_DIAS_DE_PRESTAMO": "ocho"}, "CLUB_DIAS_DE_PRESTAMO"),
                                ({"CLUB_DATABASE": "/x", "CLUB_DIAS_DE_PRESTAMO": "0"}, "CLUB_DIAS_DE_PRESTAMO")):
            llego = intentar(club, entorno)
            exigir(isinstance(llego, str) and espera in llego, f"club {entorno}: {llego}")
        exigir(club({"CLUB_DATABASE": "/x"}) == {"DATABASE": "/x", "DIAS_DE_PRESTAMO": 15}, "club, por defecto")
        codigo = bloque("lectura-2" + final, "def si_o_no")
        exigir(codigo.count("…") == 2, "la sala no tiene dos huecos")
        exec("import sys\n" + codigo.replace("…", '"true", "false"', 1).replace("…", '"true"'), espacio)
        sala = [intentar(espacio["si_o_no"], {"A": v} if v is not None else {}, "A") for v in ("true", "false", "False", None)]
        exigir(sala[:2] == [True, False] and all("tiene que ser" in s for s in sala[2:]), f"sala: {sala}")
        datos = json.loads(leido("autoevaluacion" + final[:-2] + "json"))["preguntas"]
        enunciado = (datos["final-5"] if isinstance(datos, dict) else datos[-1])["enunciado"]
        exec(re.search(r"```python\n(.*?)```", enunciado, re.S)[1], espacio)
        sur = espacio["leer"]({"SALA_DATABSE": "/datos/sur.db", "SALA_PUERTO": "8072"})
        exigir(sur == {"DATABASE": "sala.db", "PUERTO": 8072}, f"centro cultural: {sur}")
        print("bien, lecturas", final)
    os.environ.update(CLUB_AVISOS="False", CLUB_OTRO="false", CLUB_DIAS="15")
    app = Flask("club")
    app.config.from_prefixed_env("CLUB")
    print("from_prefixed_env:", [app.config[c] for c in ("AVISOS", "OTRO", "DIAS")])
    exigir([app.config[c] for c in ("AVISOS", "OTRO", "DIAS")] == ["False", False, 15] and bool("false"), "from_prefixed_env")
    with tempfile.TemporaryDirectory() as tmp:
        vacia = Path(tmp) / "socios.db"
        sqlite3.connect(vacia).close()
        exigir(vacia.stat().st_size == 0, "connect no dejó un archivo vacío")
        con = sqlite3.connect(vacia)
        exigir(con.execute("SELECT 1").fetchone() == (1,), "SELECT 1")
        try:
            con.execute("SELECT id FROM arreglos LIMIT 1")
            falla("la tabla no tendría que estar")
        except sqlite3.OperationalError as error:
            print("con un archivo vacío, SELECT 1 anda y la tabla:", error)
        con.close()


def huerta():
    """La parte 6: el código dado cumple el dictamen y el corregido lo arregla, en los dos idiomas."""
    for idioma in ("es", "en"):
        for corregido in (False, True):
            archivo = (SOLUCION if corregido else PRACTICA)[idioma]
            with preparada("es") as app:
                texto = "import sys\nfrom pathlib import Path\n\n\n" + bloque(archivo, "def leer(entorno)")
                (app / "configuracion.py").write_text(texto, encoding="utf-8")
                servir = (app / "servir.py").read_text(encoding="utf-8")
                finales = re.findall(r"^```python\n(if __name__.*?)^```$", leido(archivo), re.S | re.M)
                (app / "servir.py").write_text(servir[:servir.index("if __name__")] + finales[-1], encoding="utf-8")
                rutas = re.findall(r'^```python\n(    @app\.get\("/estado"\)\n.*?)^```$', leido(archivo), re.S | re.M)
                entero = (app / "app.py").read_text(encoding="utf-8")
                entero = re.sub(r'    @app\.get\("/estado"\)\n.*?return "en marcha\\n"\n', lambda _: rutas[-1].replace("turnos", "arreglos"), entero, flags=re.S)
                (app / "app.py").write_text(entero, encoding="utf-8")
                cambiar(app / "base.py", 'sqlite3.connect(Path(current_app.config["DATABASE"]).as_uri() + "?mode=rw", uri=True)',
                        'sqlite3.connect(current_app.config["DATABASE"])')
                cambiar(app / "sesiones.py", 'current_app.config["MINUTOS_DE_SESION"]', "480")
                guion = ("import os, sys, runpy, waitress\nfrom pathlib import Path\n"
                         "def serve(app, **opciones):\n"
                         "    c = app.test_client()\n"
                         "    print('host', opciones.get('host'))\n"
                         "    print('estado', c.get('/estado').status_code)\n"
                         "    c.post('/entrar', data={'usuario': 'taller', 'clave': 'x'})\n"
                         "    print('turnos.db', Path('turnos.db').exists())\n"
                         "    from crear_base import crear\n    crear(app.config['DATABASE'])\n"
                         "    r = c.post('/entrar', data={'usuario': 'taller', 'clave': 'solo-para-practicar'})\n"
                         "    print('secure', 'Secure' in r.headers['Set-Cookie'])\n"
                         "waitress.serve = serve\nrunpy.run_path('servir.py', run_name='__main__')\n")
                todas = {"HUERTA_DATABASE": str(app.parent / "h.db"), "HUERTA_PUERTO": "8150", "HUERTA_COOKIE_SECURE": "false"}
                llego = {}
                for falta in (None, "HUERTA_DATABASE", "HUERTA_PUERTO", "HUERTA_COOKIE_SECURE"):
                    entorno = {k: v for k, v in todas.items() if k != falta}
                    llego[falta] = correr(app, "-c", guion, entorno=entorno).stdout
                    for resto in (app / "turnos.db", app.parent / "h.db"):
                        resto.unlink(missing_ok=True)
                resumen = {f: " / ".join(s for s in t.splitlines() if re.match("host|estado|turnos|secure|Falta|KeyError", s)) for f, t in llego.items()}
                print(idioma, "corregido" if corregido else "dado", resumen)
                if corregido:
                    espera = {None: "host 127.0.0.1 / estado 503 / turnos.db False / secure False",
                              **{f: f"Falta {f}." for f in todas}}
                else:
                    espera = {None: "host None / estado 200 / turnos.db False / secure True",
                              "HUERTA_DATABASE": "host None / estado 200 / turnos.db True / secure True",
                              "HUERTA_PUERTO": "KeyError: 'HUERTA_PUERTO'",
                              "HUERTA_COOKIE_SECURE": "host None / estado 200 / turnos.db False / secure True"}
                exigir(resumen == espera, f"se esperaba {espera}\n{llego}")


def error():
    """Lo que afirma el error plantado y no sale de otra parte: /estado lee y no prueba que se pueda guardar."""
    with preparada() as app:
        base = app / "arreglos.db"
        correr(app, "crear_base.py", entorno=variables(base, UNO))
        base.chmod(0o444)
        guion = ("import os\nfrom app import create_app\nfrom configuracion import leer\nc = create_app(leer(os.environ)).test_client()\n"
                 "print(c.get('/estado').status_code, c.post('/entrar', data={'usuario': 'taller', 'clave': 'solo-para-practicar'}).status_code)")
        llego = correr(app, "-c", guion, entorno=variables(base, UNO)).stdout.strip().splitlines()[-1]
        print("con la base de solo lectura, /estado y POST /entrar:", llego)
        exigir(llego == "200 500", "el error plantado, 7")
        # 6: sin los export en el README, en la terminal de siempre igual anda.
        for idioma in ("es", "en"):
            sin = re.sub(r"```sh\nexport.*?```\n", "", leeme_de(SOLUCION[idioma]), flags=re.S)
            exigir("export" not in ordenes(sin) and "crear_base" in ordenes(sin), "no pude sacar los export")
        con = correr(app, "crear_base.py", entorno=variables(app / "otra.db", UNO))
        nueva = correr(app, "crear_base.py")
        print("terminal de siempre:", con.stdout.strip(), "| terminal nueva:", nueva.stdout.strip())
        exigir(con.returncode == 0 and nueva.returncode == 1, "el error plantado, 6")


SIN_COMMIT = object()
conf, app_, serv, ses, prueba, leeme, tabla = ("configuracion.py", "app.py", "servir.py", "sesiones.py", "test_app.py",
                                               "README.md", "../comprobaciones.txt")
HOST = 'host="127.0.0.1", '
CONSULTA = 'base.filas("SELECT id FROM arreglos LIMIT 1")'
SECURE = 'secure=app.config["COOKIE_SECURE"]'


def todos(archivo, antes, despues):
    def hacer(app):
        texto = (app / archivo).read_text(encoding="utf-8")
        exigir(antes in texto, f"no encontré en {archivo}: {antes}")
        (app / archivo).write_text(texto.replace(antes, despues), encoding="utf-8")
    return hacer


def en_lista(app):
    """Los bloques del README, adentro de una lista numerada."""
    texto = (app / leeme).read_text(encoding="utf-8")
    texto = re.sub(r"^```sh\n.*?^```$", lambda b: textwrap.indent(b[0], "   "), texto, flags=re.S | re.M)
    (app / leeme).write_text(texto, encoding="utf-8")


def sin_export(app):
    """Las variables, en el mismo renglón que cada comando."""
    texto = (app / leeme).read_text(encoding="utf-8")
    texto = re.sub(r"```sh\nexport.*?```\n", "", texto, flags=re.S)
    junto = 'ARREGLOS_DATABASE="$PWD/arreglos.db" ARREGLOS_PUERTO=8141 ARREGLOS_COOKIE_SECURE=false python '
    for guion in ("crear_base.py", "servir.py"):
        texto = texto.replace(f"\npython {guion}", f"\n{junto}{guion}")
    (app / leeme).write_text(texto, encoding="utf-8")


def en_un_bloque(app):
    """Todos los comandos juntos, con un comentario antes del último."""
    texto = (app / leeme).read_text(encoding="utf-8")
    juntos = ordenes(texto).replace("python servir.py", "# Levantar el servidor con Waitress\npython servir.py")
    texto = re.sub(r"^```sh\n.*?^```\n", "", texto, flags=re.S | re.M)
    (app / leeme).write_text(f"{texto}\n```sh\n{juntos}```\n", encoding="utf-8")


def con_powershell(app):
    texto = (app / leeme).read_text(encoding="utf-8")
    (app / leeme).write_text(re.sub(r"^export (\w+)=(.*)$", r'$env:\1 = \2', texto, flags=re.M), encoding="utf-8")


def base_guardada(app):
    (app / "arreglos.db").write_bytes(b"")
    git(app, "add", "--force", "arreglos.db")


def leeme_de_partida(app):
    shutil.copy(AQUI / "inicial/leeme.es.txt", app / leeme)


VALIDAS = {
    "excepciones en vez de sys.exit": [todos(conf, "sys.exit(", "raise ValueError(")],
    "False se entiende como falso": [(conf, '["ARREGLOS_COOKIE_SECURE"] not in', '["ARREGLOS_COOKIE_SECURE"].lower() not in'),
                                     (conf, '["ARREGLOS_COOKIE_SECURE"] == "true"', '["ARREGLOS_COOKIE_SECURE"].lower() == "true"'),
                                     (tabla, "mayúscula? | no | no", "mayúscula? | no | sí")],
    "listen en vez de host y port": [(serv, 'host="127.0.0.1", port=config["PUERTO"]', "listen=f\"127.0.0.1:{config['PUERTO']}\"")],
    "localhost": [(serv, HOST, 'host="localhost", ')],
    "waitress.serve": [(serv, "from waitress import serve", "import waitress"), (serv, "    serve(", "    waitress.serve(")],
    "/estado cuenta filas": [(app_, CONSULTA, 'base.filas("SELECT count(*) FROM arreglos")')],
    "/estado lee el esquema": [(app_, CONSULTA, 'base.filas("SELECT 1 FROM arreglos LIMIT 1")')],
    "/estado atrapa Exception": [(app_, "except sqlite3.Error:", "except Exception:")],
    "página propia para el 500": [(app_, "\n    return app\n", '\n    @app.errorhandler(500)\n    def fallo(error):\n        return "Algo falló de nuestro lado.", 500\n\n    return app\n')],
    "DATABASE como Path": [(conf, '"DATABASE": entorno["ARREGLOS_DATABASE"]', '"DATABASE": Path(entorno["ARREGLOS_DATABASE"])')],
    "dos pruebas, una por valor": [
        (prueba, "\n\nif __name__", '\n    def test_con(self):\n        self.assertIn("; Secure", self.entrar(self.cliente(secure=True)).headers["Set-Cookie"])\n\n\nif __name__'),
        (prueba, "for secure in (True, False)", "for secure in (False,)")],
    "README en una lista numerada": [en_lista],
    "README con las variables en cada comando": [sin_export],
    "README de PowerShell": [con_powershell],
    "README con un comentario entre los comandos": [(leeme, "python3 -m venv .venv\n", "python3 -m venv .venv\n# activar\n")],
    "README en un solo bloque, que nombra Waitress en un comentario": [en_un_bloque],
    "README que comenta qué trae requirements.txt": [(leeme, "install -r requirements.txt\n", "install -r requirements.txt  # trae Flask y Waitress\n")],
    ".gitignore con más reglas": [(".gitignore", "*.db\n", "*.db\n*.db-journal\n.env\n")],
    "tabla con mayúsculas y sin_dato": [(tabla, "Secure si la configuración dice true? | si | si", "Secure si la configuración dice true? | No | Sí"),
                                        (tabla, "de tu máquina? | no | no", "de tu máquina? | no | sin_dato")],
}
# Cada una, con la parte que la tiene que marcar primero.
INVALIDAS = {
    "bool() del texto": ("la configuración", [(conf, 'entorno["ARREGLOS_COOKIE_SECURE"] == "true"', 'bool(entorno["ARREGLOS_COOKIE_SECURE"])')]),
    "False prende Secure": ("la configuración", [(conf, 'not in ("true", "false")', 'in ("si", "tru")'),
                                                 (conf, 'entorno["ARREGLOS_COOKIE_SECURE"] == "true"', 'entorno["ARREGLOS_COOKIE_SECURE"] != "false"')]),
    "la base, con un valor por defecto": ("la configuración", [(conf, '("ARREGLOS_DATABASE", ', "("), (conf, '    if not Path', '    entorno.setdefault("ARREGLOS_DATABASE", "/tmp/a.db")\n    if not Path')]),
    "acepta una ruta relativa": ("la configuración", [(conf, "if not Path(entorno[\"ARREGLOS_DATABASE\"]).is_absolute()", "if False")]),
    "el puerto queda como texto": ("la configuración", [(conf, 'entero(entorno, "ARREGLOS_PUERTO", 65535)', 'str(entero(entorno, "ARREGLOS_PUERTO", 65535))')]),
    "int sin nombrar la variable": ("la configuración", [(conf, 'entero(entorno, "ARREGLOS_PUERTO", 65535)', 'int(entorno["ARREGLOS_PUERTO"])')]),
    "los minutos, sin el límite de 1440": ("la configuración", [(conf, '"ARREGLOS_MINUTOS_DE_SESION", 1440', '"ARREGLOS_MINUTOS_DE_SESION", 999999')]),
    "lee os.environ y no el parámetro": ("la configuración", [(conf, "import sys\n", "import os\nimport sys\n"), (conf, "    obligatorias", "    entorno = os.environ\n    obligatorias")]),
    "se frena sin nombrar qué falta": ("la configuración", [(conf, '", ".join(faltan)', '"algo"')]),
    "Secure fijo en no": ("lo que hace cada valor", [(app_, SECURE, "secure=False")]),
    "Secure fijo en sí": ("lo que hace cada valor", [(app_, SECURE, "secure=True")]),
    "los minutos siguen fijos": ("lo que hace cada valor", [(ses, 'current_app.config["MINUTOS_DE_SESION"]', "480")]),
    "la cookie perdió HttpOnly": ("lo que hace cada valor", [(app_, "httponly=True", "httponly=False")]),
    "sin host": ("el servidor", [(serv, HOST, "")]),
    "host 0.0.0.0": ("el servidor", [(serv, HOST, 'host="0.0.0.0", ')]),
    "listen con todas": ("el servidor", [(serv, 'host="127.0.0.1", port=config["PUERTO"]', "listen=f\"127.0.0.1:{config['PUERTO']} *:{config['PUERTO']}\"")]),
    "puerto fijo": ("el servidor", [(serv, 'port=config["PUERTO"]', "port=8141")]),
    "muestra los errores": ("el servidor", [(serv, HOST, HOST + "expose_tracebacks=True, ")]),
    "servir.py sin terminar": ("el servidor", [(serv, "    serve(", "    print(")]),
    "/estado siempre 200": ("cuando la base falla", [(app_, CONSULTA, "pass")]),
    "/estado con SELECT 1": ("cuando la base falla", [(app_, CONSULTA, 'base.filas("SELECT 1")')]),
    "/estado muestra el error": ("cuando la base falla", [(app_, "except sqlite3.Error:", "except sqlite3.Error as error:"),
                                                          (app_, 'return "la base no contesta\\n", 503', 'return f"sqlite3: {error}", 503')]),
    "/estado contesta 500": ("cuando la base falla", [(app_, "no contesta\\n\", 503", "no contesta\\n\", 500")]),
    "la prueba mira un solo valor": ("tu prueba", [(prueba, "for secure in (True, False)", "for secure in (True,)")]),
    "la prueba mira solo el no": ("tu prueba", [(prueba, "for secure in (True, False)", "for secure in (False,)")]),
    "la prueba compara consigo misma": ("tu prueba", [(prueba, 'self.assertEqual("Secure" in partes, secure)', 'self.assertEqual(secure, secure)')]),
    "la prueba quedó sin escribir": ("tu prueba", [(prueba, "        for secure in (True, False):", '        self.fail("falta")\n        for secure in (True, False):')]),
    "un cambio sin commit": ("el repositorio y el README", [(leeme, "Flask", "Flask 3"), SIN_COMMIT]),
    "la base, en un commit": ("el repositorio y el README", [base_guardada]),
    ".gitignore cubre una sola base": ("el repositorio y el README", [(".gitignore", "*.db", "arreglos.db")]),
    "el README de partida": ("el repositorio y el README", [leeme_de_partida]),
    "README sin las pruebas": ("el repositorio y el README", [(leeme, "python -m unittest", "")]),
    "README sin crear la base": ("el repositorio y el README", [todos(leeme, "crear_base.py", "")]),
    "README sin valor para el puerto": ("el repositorio y el README", [(leeme, "export ARREGLOS_PUERTO=8141\n", ""), (leeme, '`$env:ARREGLOS_PUERTO = "8141"`', "con `$env:`")]),
    "README sin la optativa": ("el repositorio y el README", [todos(leeme, "ARREGLOS_MINUTOS_DE_SESION", "otra")]),
    "README que instala Flask por su nombre": ("el repositorio y el README", [(leeme, "python -m pip install -r requirements.txt\n", "python -m pip install -r requirements.txt\npython -m pip install Flask\n")]),
    "README que suma Flask después de &&": ("el repositorio y el README", [(leeme, "install -r requirements.txt\n", "install -r requirements.txt && pip install --upgrade 'flask'\n")]),
    "README que instala Waitress en el mismo comando": ("el repositorio y el README", [(leeme, "install -r requirements.txt\n", "install -r requirements.txt waitress==3.0.2\n")]),
    "README sin la cuenta": ("el repositorio y el README", [(leeme, "la cuenta `taller`", "tu cuenta"), (leeme, ", de `datos.py`", "")]),
    "tabla sin completar": ("tu tabla", [(tabla, "en su lugar | 200 | 200", "en su lugar | 200 |")]),
    "tabla sin prever": ("tu tabla", [(tabla, "en su lugar | 200 | 200", "en su lugar | | 200")]),
    "tabla: escucha en la red": ("tu tabla", [(tabla, "de tu máquina? | no | no", "de tu máquina? | no | si")]),
    "tabla: las bases se mezclan": ("tu tabla", [(tabla, "cargar nada ahí | 3 | 3", "cargar nada ahí | 3 | 4")]),
    "error de sintaxis": ("la configuración", [(conf, "def leer(entorno):", "def leer(entorno)")]),
}


def revisar_variante(cambios):
    with tempfile.TemporaryDirectory() as tmp:
        trabajo = Path(tmp).resolve() / "trabajo"
        shutil.copytree(TRABAJO, trabajo, ignore=shutil.ignore_patterns(".venv", "__pycache__"))
        app = trabajo / "cooperativa"
        for cambio in cambios:
            if callable(cambio):
                cambio(app)
            elif cambio is not SIN_COMMIT:
                cambiar(app / cambio[0], *cambio[1:])
        if SIN_COMMIT not in cambios:
            git(app, "add", "--all")
            git(app, "commit", "--quiet", "--allow-empty", "-m", "Variante")
        return correr(app, str(AQUI / "laboratorio.py"), "revisar", entorno={"TRABAJO": str(trabajo)})


def variantes():
    casos = [(n, None, c) for n, c in VALIDAS.items()] + [(n, parte, c) for n, (parte, c) in INVALIDAS.items()]
    with ThreadPoolExecutor(min(4, os.cpu_count() or 1)) as grupo:
        resultados = list(grupo.map(revisar_variante, [cambios for *_, cambios in casos]))
    mal = []
    for (nombre, parte, _), salida in zip(casos, resultados):
        motivo = [renglon for renglon in salida.stdout.splitlines() if renglon.startswith("falta  ")]
        print("rechaza" if parte else "acepta ", nombre, *motivo[:1], sep=" | ")
        bien = not motivo and salida.returncode == 0 if parte is None else (
            salida.returncode == 1 and motivo and motivo[0].startswith(f"falta  {parte}:"))
        if not bien or "Traceback" in salida.stdout:
            mal.append(nombre)
            print(f"^^^ MAL: salió con {salida.returncode}\n{salida.stdout}")
    if mal:
        falla(f"variantes: {mal}")


def navegador():
    """La cookie de dos puertos y qué hace Chrome con Secure sin HTTPS. Con WebDriver, sin ventana."""
    driver = shutil.which("chromedriver", path=os.environ.get("CHROMEWEBDRIVER")) or shutil.which("chromedriver")
    if not driver:
        print("Sin chromedriver: esta parte no se probó.")
        return

    def orden(metodo, ruta, datos=None):
        cuerpo = None if datos is None else json.dumps(datos).encode()
        pedido = urllib.request.Request(f"http://127.0.0.1:8149{ruta}", cuerpo, {"Content-Type": "application/json"}, method=metodo)
        with urllib.request.urlopen(pedido, timeout=30) as respuesta:
            return json.load(respuesta)["value"]

    @contextlib.contextmanager
    def chrome():
        opciones = {"args": ["--headless=new", "--no-sandbox"]}
        sesion = orden("POST", "/session", {"capabilities": {"alwaysMatch": {"goog:chromeOptions": opciones}}})
        raiz = f"/session/{sesion['sessionId']}"

        def ejecutar(guion, *args):
            return orden("POST", raiz + "/execute/sync", {"script": guion, "args": list(args)})

        def abrir(direccion):
            orden("POST", raiz + "/url", {"url": direccion})
            return ejecutar("return location.pathname")

        def entrar(origen):
            abrir(origen + "/entrar")
            ejecutar("document.querySelector('[name=usuario]').value = 'taller'; document.querySelector('[name=clave]').value = 'solo-para-practicar'")
            boton = orden("POST", raiz + "/element", {"using": "css selector", "value": "main button"})
            orden("POST", f"{raiz}/element/{next(iter(boton.values()))}/click", {})
            time.sleep(1)
            return abrir(origen + "/arreglos")

        yield sesion["capabilities"]["browserVersion"], abrir, entrar, lambda: orden("GET", raiz + "/cookie")
        orden("DELETE", raiz)

    proceso = subprocess.Popen([driver, "--port=8149"], stdout=subprocess.DEVNULL)
    try:
        for _ in range(100):
            with contextlib.suppress(OSError):
                if orden("GET", "/status")["ready"]:
                    break
            time.sleep(0.1)
        uno, dos = f"http://127.0.0.1:{UNO}", f"http://127.0.0.1:{DOS}"
        with preparada() as app:
            for nombre in ("uno.db", "dos.db"):
                correr(app, "crear_base.py", entorno=variables(app / nombre, UNO))
            with servidor(app, app / "uno.db", UNO), servidor(app, app / "dos.db", DOS), chrome() as (version, abrir, entrar, cookies):
                visto = (entrar(uno), entrar(dos), abrir(uno + "/arreglos"), abrir(dos + "/arreglos"), len(cookies()))
                print("Chrome", version, "uno, dos, uno otra vez, dos otra vez, cookies:", visto)
                exigir(visto == ("/arreglos", "/arreglos", "/entrar", "/arreglos", 1), "el navegador muestra otra cosa")
            with servidor(app, app / "uno.db", UNO, "true"):
                for origen in (uno, f"http://localhost:{UNO}"):
                    with chrome() as (_, _, entrar, cookies):
                        print("con Secure, sin HTTPS,", origen, "-> queda en", entrar(origen), [c["secure"] for c in cookies()])
    finally:
        proceso.terminate()
        proceso.wait()


if __name__ == "__main__":
    pedida, *resto = sys.argv[1:]
    {"resolver": resolver, "variantes": variantes, "salidas": salidas, "readme": readme, "lecturas": lecturas,
     "huerta": huerta, "error": error, "navegador": navegador}[pedida](*resto)
