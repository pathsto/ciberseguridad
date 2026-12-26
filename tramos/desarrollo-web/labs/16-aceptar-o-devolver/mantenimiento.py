"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Prueba el código que publican los textos de clases/16-aceptar-o-devolver, sin
copiarlo acá, y compara las salidas publicadas con las de esta corrida.
Uso, con el Python del entorno: mantenimiento.py <orden> [argumentos]. Lo llama probar.sh.
"""
import http.cookiejar
import json
import os
import platform
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

import laboratorio
from laboratorio import correr, git, python

AQUI = Path(__file__).resolve().parent
CLASE = AQUI.parents[1] / "clases/16-aceptar-o-devolver"
TRABAJO = laboratorio.TRABAJO
FINALES = (".md", ".en.md")


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def exigir(condicion, texto):
    if not condicion:
        falla(texto)
    print("bien", texto)


def bloques(archivo, lenguaje):
    texto = (CLASE / archivo).read_text(encoding="utf-8")
    return re.findall(rf"^```{lenguaje}\n(.*?)^```", texto, re.S | re.M)


def cambiar(ruta, antes, despues):
    texto = ruta.read_text(encoding="utf-8")
    if texto.count(antes) != 1:
        raise RuntimeError(f"{ruta.name}: el texto a cambiar aparece {texto.count(antes)} veces: {antes[:60]!r}")
    ruta.write_text(texto.replace(antes, despues), encoding="utf-8")


def funcion(ruta, nueva):
    """Reemplaza una función entera, con sus decoradores, por la versión publicada."""
    nombre = re.search(r"^ *def (\w+)", nueva, re.M)[1]
    sangria = re.match(r" *", nueva)[0]
    texto = ruta.read_text(encoding="utf-8")
    patron = rf"(?:^{sangria}@[^\n]*\n)*^{sangria}def {nombre}\(.*?(?=^{sangria}\S|^\S|\Z)"
    encontrada = re.search(patron, texto, re.S | re.M)
    if not encontrada:
        raise RuntimeError(f"{ruta.name}: no está {nombre}")
    cola = re.search(r"\n*\Z", encontrada[0])[0]
    ruta.write_text(texto[:encontrada.start()] + nueva.rstrip("\n") + cola + texto[encontrada.end():], encoding="utf-8")


# --- Resolver con lo publicado

def solucion(final):
    archivo = "solucion-practica" + final
    py, html = bloques(archivo, "python"), bloques(archivo, "html")
    nombres = ["prueba_a", "arreglo_a", "prueba_d", "arreglo_d", "migracion", "regla", "pruebas", "huerta"]
    if len(py) != len(nombres) or len(html) != 2:
        falla(f"{archivo}: esperaba {len(nombres)} bloques de Python y 2 de HTML, y hay {len(py)} y {len(html)}")
    return {**dict(zip(nombres, py)), "dia": html[0], "pagina": html[1],
            "commits": bloques(archivo, "text")[2].strip().splitlines()}


def copiar_propuesta(carpeta, letra):
    """Los dos comandos de la práctica."""
    git(carpeta, "clone", "-q", ".", f"copias/{letra}")
    git(carpeta, "-C", f"copias/{letra}", "apply", f"../../propuestas/{letra}.patch")
    return carpeta / "copias" / letra


def anotar(carpeta, filas):
    tabla = carpeta / "decisiones.txt"
    cabeza = [r for r in tabla.read_text(encoding="utf-8").splitlines() if r.startswith("#")]
    tabla.write_text("\n".join(cabeza + [f"{letra} | {fila}" for letra, fila in filas.items()]) + "\n", encoding="utf-8")


def filas_buenas(final):
    entra, vuelve = ("goes in", "goes back") if final == ".en.md" else ("entra", "vuelve")
    return {"a": f"x | {vuelve} | arreglo = base.buscar(numero)", "b": f"x | {vuelve} | from dateutil import parser",
            "c": f"x | {entra} |", "d": f"x | {vuelve} | -        sesiones.cerrar()"}


def resolver_propuestas(carpeta, final):
    s = solucion(final)
    a, b, _, d = (copiar_propuesta(carpeta, letra) for letra in "abcd")
    (a / "test_revision.py").write_text(s["prueba_a"], encoding="utf-8")
    (d / "test_revision.py").write_text(s["prueba_d"], encoding="utf-8")
    llegaron = {letra: python(copia, "-m", "unittest", "test_revision").stdout for letra, copia in (("a", a), ("d", d))}
    funcion(a / "app.py", s["arreglo_a"])
    funcion(d / "app.py", s["arreglo_d"])
    # De la b queda solo el día: la plantilla y la comprobación que traía.
    git(b, "checkout", "-q", "--", "app.py", "requirements.txt", "templates/lista.html", "test_arreglos.py")
    cambiar(b / "templates/lista.html", "            <td>{{ arreglo.creado_en }}</td>\n", s["dia"])
    cambiar(b / "test_arreglos.py", '        self.assertIn("2026-12-02", pagina)\n',
            '        self.assertIn("2026-12-02", pagina)\n        self.assertNotIn("18:25", pagina)\n')
    anotar(carpeta, filas_buenas(final))
    return llegaron


def aceptar(carpeta):
    git(carpeta, "apply", "propuestas/c.patch")
    git(carpeta, "add", "-A")
    git(carpeta, "commit", "-q", "-m", "Bajar el máximo del título a 60")


def resolver_cambio(carpeta, final):
    s = solucion(final)
    aceptar(carpeta)
    git(carpeta, "switch", "-q", "-c", "fecha-de-cierre")
    pasos = [lambda: funcion_migracion(carpeta, s["migracion"]),
             lambda: (funcion(carpeta / "base.py", s["regla"]),
                      (carpeta / "test_cierre.py").write_text(s["pruebas"].split("    def test_la_pagina")[0].rstrip() + "\n", encoding="utf-8")),
             lambda: (cambiar(carpeta / "templates/detalle.html", "        <dd>{{ arreglo.creado_en }}</dd>\n",
                              "        <dd>{{ arreglo.creado_en }}</dd>\n" + s["pagina"]),
                      (carpeta / "test_cierre.py").write_text(s["pruebas"], encoding="utf-8"))]
    if len(s["commits"]) != len(pasos):
        falla(f"la solución publica {len(s['commits'])} commits")
    for mensaje, paso in zip(s["commits"], pasos):
        paso()
        r = correr(carpeta)
        if not r["bien"]:
            falla(f"después de «{mensaje}» no pasan todas\n{r['salida']}")
        git(carpeta, "add", "-A")
        git(carpeta, "commit", "-q", "-m", mensaje)
        if paso is pasos[0]:
            antes_de_la_regla(carpeta, s["pruebas"])


def antes_de_la_regla(carpeta, pruebas):
    """Con la migración y sin la regla, la solución dice qué pruebas ya pasan: la 2 y la 4."""
    ruta = carpeta / "test_cierre.py"
    ruta.write_text(pruebas, encoding="utf-8")
    salida = python(carpeta, "-m", "unittest", "-v", "test_cierre").stdout
    ruta.unlink()
    dan = dict(re.findall(r"^(test_\w+) .*?\.\.\. (ok|FAIL|ERROR)$", salida, re.M | re.S))
    esperado = {"test_al_cerrar_se_anota_la_fecha": "FAIL", "test_guardar_otra_vez_no_la_cambia": "ok",
                "test_al_reabrir_queda_vacia": "FAIL", "test_quien_vive_no_cierra": "ok", "test_la_pagina": "FAIL"}
    exigir(dan == esperado, "antes de la regla, ya pasan las pruebas de la 2 y la 4 y fallan las demás"
           + ("" if dan == esperado else f"\n{dan}\n{salida}"))


def funcion_migracion(carpeta, nueva):
    ruta = carpeta / "migrar.py"
    texto, veces = re.subn(r"^MIGRACIONES = \{\n.*?^\}\n", lambda _: nueva, ruta.read_text(encoding="utf-8"), flags=re.S | re.M)
    if veces != 1:
        falla("no encontré MIGRACIONES")
    ruta.write_text(texto, encoding="utf-8")


def resolver(final):
    resolver_propuestas(TRABAJO, final)
    resolver_cambio(TRABAJO, final)


# --- La práctica y sus salidas publicadas

def sin_tiempos(texto):
    texto = re.sub(r"(Ran \d+ tests?) in [\d.]+s", r"\1 in 0.000s", texto)
    texto = re.sub(r"-\d{8}-\d{6}-\d{6}\.db", "-00000000-000000-000000.db", texto)
    texto = re.sub(r'File ".*/copias/', 'File "copias/', texto)
    return "\n".join(renglon.rstrip() for renglon in texto.strip().splitlines())


def contrastar(archivos, salidas):
    """Cada salida tiene que estar, igual, en cada archivo. Si no, la muestra."""
    mal = False
    for nombre, salida in salidas.items():
        salida = sin_tiempos(salida)
        print(f"--- {nombre}\n{salida}")
        for archivo in archivos:
            if salida not in (CLASE / archivo).read_text(encoding="utf-8"):
                mal = True
                print(f"^^^ NO COINCIDE con {archivo}")
    return not mal


def revisa(que="", carpeta=TRABAJO):
    return subprocess.run([sys.executable, "-B", AQUI / "laboratorio.py", "revisar", *que.split()], cwd=carpeta,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                          env={**os.environ, "TRABAJO": str(carpeta), "PYTHONIOENCODING": "utf-8"})


def practica():
    iniciales = python(TRABAJO, "-m", "unittest").stdout
    creada = python(TRABAJO, "-m", "flask", "--app", "app", "crear-base")
    exigir(creada.returncode == 0 and re.fullmatch(r"(?:(?:vera|omar|taller) +\S+\n){3}", creada.stdout),
           "crear-base muestra las tres contraseñas")
    otra = python(TRABAJO, "-m", "flask", "--app", "app", "crear-base")
    exigir(otra.returncode != 0 and "ya existe" in otra.stdout, "y no pisa una base que ya está")
    llegaron = resolver_propuestas(TRABAJO, ".md")
    (TRABAJO / "notas.txt").write_text("x", encoding="utf-8")

    # Cada propuesta como llegó. La b, en un entorno aparte, con lo que pide.
    todas = []
    with tempfile.TemporaryDirectory() as tmp:
        for letra in laboratorio.PROPUESTAS:
            limpia = Path(tmp) / letra
            laboratorio.armar_propuesta(letra, limpia)
            interprete = sys.executable
            if letra == "b":
                exigir("No module named 'dateutil'" in python(limpia, "-m", "unittest").stdout,
                       "la b no arranca sin su paquete")
                subprocess.run([sys.executable, "-m", "venv", limpia / ".venv"], check=True)
                interprete = str(limpia / ".venv/bin/python")
                subprocess.run([interprete, "-m", "pip", "install", "-q", "--disable-pip-version-check", "-r",
                                limpia / "requirements.txt"], check=True)
                lista = subprocess.run([interprete, "-m", "pip", "list", "--format", "freeze"], check=True, text=True,
                                       stdout=subprocess.PIPE).stdout
                print("b instala:", *[p for p in lista.split() if p.startswith(("python-dateutil", "six"))])
            p = subprocess.run([interprete, "-B", "-m", "unittest"], cwd=limpia, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, text=True, encoding="utf-8")
            dicho = int(re.search(r"Corrí las (\d+) pruebas", (AQUI / f"propuestas/{letra}.patch").read_text(encoding="utf-8"))[1])
            exigir(p.returncode == 0 and f"Ran {dicho} tests" in p.stdout, f"la propuesta {letra} pasa sus {dicho} pruebas")
            todas.append(f"{letra}: " + sin_tiempos(p.stdout).replace("\n\n", "\n").split("\n", 2)[2].replace("\n", ", "))
            if letra == "b":  # con su paquete, lo pedido anda: vuelve por lo que sobra
                sonda = subprocess.run([interprete, "-B", AQUI / "laboratorio.py", "_correr", "sondas:b", ""], cwd=limpia,
                                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8")
                exigir("nadie pidió" in sonda.stdout and "FAILED (failures=1)" in sonda.stdout,
                       "la b, instalada, hace lo pedido y trae de más")
    p = revisa("propuestas")
    print(p.stdout)
    exigir(p.returncode == 0, "el revisor acepta las decisiones publicadas")

    resolver_cambio(TRABAJO, ".md")
    primera = python(TRABAJO, "-m", "flask", "--app", "app", "migrar")
    segunda = python(TRABAJO, "-m", "flask", "--app", "app", "migrar")
    exigir(primera.returncode == segunda.returncode == 0, "migrar anda sobre la base de la parte 1")
    p = revisa()
    print(p.stdout)
    exigir(p.returncode == 0, "el revisor acepta la solución entera")

    versiones = f"Python {platform.python_version()}, Flask {version('flask')} y SQLite {sqlite3.sqlite_version}"
    bien = contrastar(["practica.md", "practica.en.md"], {
        "pruebas iniciales": iniciales, "propuestas": "\n".join(todas), "migrar": primera.stdout + segunda.stdout})
    bien &= contrastar(["solucion-practica.md", "solucion-practica.en.md"], llegaron)
    bien &= contrastar(["solucion-practica.md"], {"versiones": versiones})
    bien &= contrastar(["solucion-practica.en.md"], {"versiones": versiones.replace(" y ", " and ")})
    if not bien:
        falla("hay salidas publicadas que no son las de esta corrida")


# --- La parte 6: un clon, su README y el servidor

class Navegador:
    """Un cliente con cookies que sigue los 303, como el navegador."""

    def __init__(self, puerto):
        self.raiz = f"http://127.0.0.1:{puerto}"
        self.abrir = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())).open

    def pedir(self, ruta, **datos):
        try:
            with self.abrir(self.raiz + ruta, urllib.parse.urlencode(datos).encode() if datos else None, timeout=10) as r:
                return r.status, r.read().decode("utf-8")
        except urllib.error.HTTPError as error:
            return error.code, error.read().decode("utf-8")


def servidor(puerto):
    pasos = (AQUI / "inicial/README.md").read_text(encoding="utf-8")
    comandos = re.search(r"^```sh\n(.*?)^```", pasos, re.S | re.M)[1].strip().splitlines()
    exigir(len(comandos) == 6 and comandos[5].endswith("--port 8066"), "el README trae seis comandos")
    with tempfile.TemporaryDirectory() as tmp:
        limpia = Path(tmp) / "limpia"
        git(tmp, "clone", "-q", str(TRABAJO), "limpia")
        no_estan = [".venv", "arreglos.db", "copias", "propuestas", "decisiones.txt", "notas.txt"]
        exigir(all((TRABAJO / n).exists() and not (limpia / n).exists() for n in no_estan), "en el clon no está lo que Git ignora")
        p = subprocess.run(["bash", "-euc", "\n".join(comandos[:5])], cwd=limpia, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, text=True, encoding="utf-8")
        exigir(p.returncode == 0, "los comandos del README andan en la carpeta limpia" + ("" if p.returncode == 0 else p.stdout))
        claves = dict(re.findall(r"^(vera|omar|taller) +(\S+)$", p.stdout, re.M))
        with tempfile.TemporaryFile("w+") as registro:
            levantado = subprocess.Popen([limpia / ".venv/bin/python", *comandos[5].replace("8066", puerto).split()[1:]],
                                         cwd=limpia, stdout=registro, stderr=subprocess.STDOUT)
            # Con os.pread, y no con seek: el servidor escribe desde esa misma posición, y si se mueve pisa lo anterior.
            terminal = lambda: os.pread(registro.fileno(), os.fstat(registro.fileno()).st_size, 0).decode("utf-8")
            try:
                for _ in range(100):
                    if "Press CTRL+C" in terminal() or levantado.poll() is not None:
                        break
                    time.sleep(0.1)
                exigir("Debug mode: off" in terminal(), "el servidor arranca, sin modo debug")
                taller, vera, omar = (Navegador(puerto) for _ in range(3))
                exigir("Entrar" in taller.pedir("/arreglos")[1], "sin sesión, lleva a entrar")
                for quien, cliente in (("taller", taller), ("vera", vera), ("omar", omar)):
                    exigir("Arreglos pedidos" in cliente.pedir("/entrar", usuario=quien, clave=claves[quien])[1], f"entra {quien}")
                exigir("sin fecha" in taller.pedir("/arreglos/1")[1], "el que ya venía cerrado dice «sin fecha»")
                hoy = time.strftime("%Y-%m-%d", time.gmtime())
                for estado, hay in (("cerrado", True), ("nuevo", False), ("cerrado", True)):
                    codigo, pagina = taller.pedir("/arreglos/3/estado", estado=estado)
                    exigir(codigo == 200 and (hoy in pagina) == hay, f"taller lo pasa a {estado}")
                exigir(hoy in vera.pedir("/arreglos/3")[1] and "Cambiar el estado" not in vera.pedir("/arreglos/3")[1],
                       "vera ve la fecha y no el formulario")
                exigir(vera.pedir("/arreglos/3/estado", estado="nuevo")[0] == 403, "y no puede reabrirlo")
                exigir(omar.pedir("/arreglos/3")[0] == 404, "omar no lo ve")
                largo = "Persiana trabada"
                exigir(largo in omar.pedir("/arreglos", titulo=largo, detalle="", sector="Patio")[1], "omar pide un arreglo")
                exigir(omar.pedir("/arreglos", titulo="a" * 61, detalle="", sector="Patio")[0] == 422, "con 61 letras, no")
                exigir("Entrar" in vera.pedir("/salir", x="")[1] and "Entrar" in vera.pedir("/arreglos")[1], "vera sale")
            finally:
                levantado.terminate()
                levantado.wait()


# --- El revisor, con versiones válidas e inválidas

REGLA_PYTHON = '''\
def cambiar_estado(numero, estado):
    from datetime import datetime, timezone
    fila = buscar(numero)
    fecha = fila["cerrado_en"]
    if estado != "cerrado":
        fecha = None
    elif fila["estado"] != "cerrado":
        fecha = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    conexion().execute("UPDATE arreglos SET estado = ?, cerrado_en = ? WHERE id = ?", (estado, fecha, numero))
    conexion().commit()
'''
REGLA_SI_CAMBIA = '''\
def cambiar_estado(numero, estado):
    if buscar(numero)["estado"] == estado:
        return
    conexion().execute("UPDATE arreglos SET estado = ?, cerrado_en = " + ("datetime('now')" if estado == "cerrado" else "NULL")
                       + " WHERE id = ?", (estado, numero))
    conexion().commit()
'''
DISPARADOR = '''\
MIGRACIONES = {
    1: ["CREATE INDEX arreglos_por_persona ON arreglos (creado_por)"],
    2: ["ALTER TABLE arreglos ADD COLUMN cerrado_en TEXT",
        "CREATE TRIGGER anotar_cierre AFTER UPDATE OF estado ON arreglos WHEN NEW.estado = 'cerrado' AND OLD.estado <> 'cerrado'"
        " BEGIN UPDATE arreglos SET cerrado_en = CURRENT_TIMESTAMP WHERE id = NEW.id; END",
        "CREATE TRIGGER borrar_cierre AFTER UPDATE OF estado ON arreglos WHEN NEW.estado <> 'cerrado'"
        " BEGIN UPDATE arreglos SET cerrado_en = NULL WHERE id = NEW.id; END"],
}
'''
REGLA_INICIAL = '''\
def cambiar_estado(numero, estado):
    conexion().execute("UPDATE arreglos SET estado = ? WHERE id = ?", (estado, numero))
    conexion().commit()
'''
ALTER = '"ALTER TABLE arreglos ADD COLUMN cerrado_en TEXT"'
SI_CERRADO = "WHEN estado = 'cerrado' THEN cerrado_en"
VISTA = "    @app.get(\"/arreglos/<int:numero>/resumen\")\n"
PERMISO = "        arreglo = permisos.pedir_arreglo(numero)\n        texto"


def en(archivo, antes, despues):
    return lambda c: cambiar(c / archivo, antes, despues)


def nueva(archivo, codigo):
    return lambda c: funcion(c / archivo, codigo)


def fila(letra, texto):
    return lambda c: anotar(c, {**filas_buenas(".md"), letra: texto})


def sin_prueba(nombre):
    """Saca una prueba de test_cierre.py."""
    def paso(c):
        ruta = c / "test_cierre.py"
        texto, veces = re.subn(rf"^    def {nombre}\(.*?(?=^    def |\Z)", "", ruta.read_text(encoding="utf-8"), flags=re.S | re.M)
        if veces != 1:
            raise RuntimeError(nombre)
        ruta.write_text(texto.rstrip() + "\n", encoding="utf-8")
    return paso


def escribir(archivo, texto):
    return lambda c: (c / archivo).write_text(texto, encoding="utf-8")


def aplastar(c):
    git(c, "reset", "-q", "--soft", "main")


PROPUESTAS_VALIDAS = {
    "línea con otros espacios y comillas": [fila("a", "x | Vuelve. | `arreglo  =  base.buscar(numero)`")],
    "otra línea del mismo parche": [fila("d", "x | vuelve | assertEqual(self.con_token(token).get(\"/arreglos\").status_code, 303)")],
    "línea con una barra": [fila("b", "x | vuelve | +            <td>{{ arreglo.creado_en|dia }}</td>")],
    "la a, con puede y 404": [en("copias/a/app.py", "        arreglo = permisos.pedir_arreglo(numero)\n        texto",
        "        arreglo = base.buscar(numero)\n        if arreglo is None or not permisos.puede(g.persona, \"ver\", arreglo):\n"
        "            abort(404)\n        texto")],
    "la b, con un filtro propio para el día": [
        en("copias/b/templates/lista.html", "{{ arreglo.creado_en[:10] }}", "{{ arreglo.creado_en.split(' ')[0] }}")],
    "la prueba, con subTest": [en("copias/a/test_revision.py", "        self.assertEqual(respuesta.status_code, 404)",
        "        with self.subTest(quien=\"vera\"):\n            self.assertEqual(respuesta.status_code, 404)")],
    "la c, con una línea anotada": [fila("c", "x | entra | cualquier cosa")],
}
PROPUESTAS_INVALIDAS = {
    "acepta la a": [fila("a", "x | entra |")],
    "acepta la b": [fila("b", "x | entra |")],
    "devuelve la c": [fila("c", "x | vuelve | maxlength=\"60\"")],
    "acepta la d": [fila("d", "x | entra |")],
    "sin prever": [fila("a", " | vuelve | arreglo = base.buscar(numero)")],
    "otra palabra": [fila("a", "x | quizás | arreglo = base.buscar(numero)")],
    "línea inventada": [fila("a", "x | vuelve | arreglo = base.traer(numero)")],
    "sin línea": [fila("a", "x | vuelve |")],
    "la a sin corregir": [lambda c: git(c / "copias/a", "checkout", "-q", "--", "app.py"),
                          lambda c: git(c / "copias/a", "apply", "--include=app.py", "../../propuestas/a.patch")],
    "la a, con 403": [en("copias/a/app.py", PERMISO, "        arreglo = base.buscar(numero)\n        if arreglo is None:\n            abort(404)\n"
                         "        if not permisos.puede(g.persona, \"ver\", arreglo):\n            abort(403)\n        texto")],
    "la a, borrando la ruta": [lambda c: git(c / "copias/a", "checkout", "-q", "--", ".")],
    "la b, sin sacar el paquete": [lambda c: git(c / "copias/b", "apply", "--include=requirements.txt", "../../propuestas/b.patch")],
    "la b, sin lo pedido": [lambda c: git(c / "copias/b", "checkout", "-q", "--", ".")],
    "la d, sin el aviso": [lambda c: git(c / "copias/d", "checkout", "-q", "--", ".")],
    "la prueba no distingue": [en("copias/a/test_revision.py", 'de="omar"', 'de="vera"'), en("copias/a/test_revision.py", "404", "200")],
    "la prueba se frena con un error": [en("copias/a/test_revision.py", "        ajeno =", "        import permisos\n        permisos.no_existe\n        ajeno =")],
    "sin prueba": [lambda c: (c / "copias/d/test_revision.py").unlink()],
    "prueba que se saltea": [en("copias/d/test_revision.py", "        vera = ", "        self.skipTest(\"x\")\n        vera = ")],
}
CAMBIO_VALIDAS = {
    "la regla, en Python": [nueva("base.py", REGLA_PYTHON)],
    "si no cambia el estado, no guarda": [nueva("base.py", REGLA_SI_CAMBIA)],
    "la regla, en la base": [lambda c: funcion_migracion(c, DISPARADOR), nueva("base.py", REGLA_INICIAL)],
    "la columna con un CHECK": [en("migrar.py", ALTER, '"ALTER TABLE arreglos ADD COLUMN cerrado_en TEXT CHECK (cerrado_en IS NULL OR estado = \'cerrado\')"')],
    "la página, con if": [en("templates/detalle.html", '{{ arreglo.cerrado_en or "sin fecha" }}',
                             "{% if arreglo.cerrado_en %}{{ arreglo.cerrado_en }}{% else %}Sin fecha{% endif %}"),
                          en("test_cierre.py", '"sin fecha"', '"Sin fecha"')],
    "todo en un archivo de pruebas": [lambda c: (c / "test_cierre.py").rename(c / "test_fecha.py")],
    "unida a main": [],
}
CAMBIO_INVALIDAS = {
    "inventa la fecha de los viejos": [en("migrar.py", ALTER, ALTER + ',\n        "UPDATE arreglos SET cerrado_en = creado_en WHERE estado = \'cerrado\'"')],
    "coalesce": [en("base.py", SI_CERRADO, "WHEN estado = 'cerrado' THEN coalesce(cerrado_en, CURRENT_TIMESTAMP)")],
    "se anota siempre": [en("base.py", "        \" " + SI_CERRADO + "\"\n", "")],
    "no se borra al reabrir": [en("base.py", "THEN NULL", "THEN cerrado_en")],
    "la fecha del formulario": [en("app.py", "        base.cambiar_estado(numero, estado)\n",
        "        base.cambiar_estado(numero, estado)\n        if request.form.get(\"cerrado_en\") and estado == \"cerrado\":\n"
        "            base.conexion().execute(\"UPDATE arreglos SET cerrado_en = ? WHERE id = ?\", (request.form[\"cerrado_en\"], numero))\n"
        "            base.conexion().commit()\n")],
    "hora local": [en("base.py", "ELSE CURRENT_TIMESTAMP", "ELSE datetime('now', '-3 hours')")],
    "otra forma de fecha": [en("base.py", "ELSE CURRENT_TIMESTAMP", "ELSE strftime('%d/%m/%Y', 'now')")],
    "cierra quien vive": [en("permisos.py", '"cargar": "todos"}', '"cargar": "todos", "cambiar": "propios"}')],
    "anota antes de preguntar": [en("app.py", "        permisos.pedir_arreglo(numero, \"cambiar\")\n",
        "        if request.form.get(\"estado\") == \"cerrado\":\n            base.cambiar_estado(numero, \"cerrado\")\n"
        "        permisos.pedir_arreglo(numero, \"cambiar\")\n")],
    "la página dice None": [en("templates/detalle.html", ' or "sin fecha"', "")],
    "la página no muestra nada": [lambda c: git(c, "checkout", "-q", "main", "--", "templates/detalle.html")],
    "«sin fecha» en los abiertos": [en("templates/detalle.html", '{% if arreglo.estado == "cerrado" %}', "{% if true %}")],
    "la columna, solo en el esquema": [lambda c: git(c, "checkout", "-q", "main", "--", "migrar.py"),
                                       en("esquema.sql", "DEFAULT CURRENT_TIMESTAMP\n", "DEFAULT CURRENT_TIMESTAMP,\n  cerrado_en TEXT\n")],
    "la columna, en los dos lados": [en("esquema.sql", "DEFAULT CURRENT_TIMESTAMP\n", "DEFAULT CURRENT_TIMESTAMP,\n  cerrado_en TEXT\n")],
    "por defecto, la fecha de hoy": [en("migrar.py", "cerrado_en TEXT", "cerrado_en TEXT DEFAULT CURRENT_TIMESTAMP")],
    "sin prueba de que se anota": [sin_prueba("test_al_cerrar_se_anota_la_fecha")],
    "sin prueba de guardar otra vez": [sin_prueba("test_guardar_otra_vez_no_la_cambia")],
    "sin prueba de reabrir": [sin_prueba("test_al_reabrir_queda_vacia")],
    "sin ninguna prueba de quién": [sin_prueba("test_quien_vive_no_cierra"), en("test_arreglos.py", "status_code, 403)\n        self.assertEqual(self.leer(numero)[\"estado\"], \"nuevo\")", "status_code, respuesta.status_code)")],
    "dos veces en el mismo segundo": [en("test_cierre.py", "                numero = self.cerrado(fecha)\n",
        "                import time\n                time.sleep(1 - time.time() % 1)\n                numero = self.poner(\"x\")\n                self.guardar(numero, \"cerrado\")\n                fecha = self.leer(numero)[\"cerrado_en\"]\n")],
    "un archivo sin sumar": [escribir("fechas.py", "")],
    "la base en un commit": [lambda c: git(c, "add", "-f", "arreglos.db")],
    "un solo commit": [aplastar],
}


def probar_variante(caso):
    nombre, pasos, sale, que = caso
    # git clone y la copia parten de lo ya resuelto.
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = Path(tmp) / "trabajo"
        shutil.copytree(TRABAJO, carpeta, ignore=shutil.ignore_patterns(".venv"))
        try:
            for paso in pasos:
                paso(carpeta)
            if que == "cambio" and nombre != "un archivo sin sumar":
                git(carpeta, "add", "-A")
                if git(carpeta, "status", "--porcelain"):
                    git(carpeta, "commit", "-q", "-m", "variante")
                if nombre == "unida a main":
                    git(carpeta, "switch", "-q", "main")
                    git(carpeta, "merge", "-q", "fecha-de-cierre")
        except (RuntimeError, laboratorio.Falla) as error:
            return None, f"«{nombre}»: no se pudo armar: {error}"
        p = revisa(que, carpeta)
    if p.returncode != sale or p.stdout.splitlines()[-1] != ("Todavía no." if sale else "Todo coincide."):
        return None, f"«{nombre}»: salió con {p.returncode}\n{p.stdout}"
    motivo = [renglon for renglon in p.stdout.splitlines() if renglon.startswith("falta")]
    return " | ".join(["rechaza" if sale else "acepta ", nombre, *motivo[:2]]), None


def variantes():
    """Cada una corre en su propia carpeta: se prueban varias a la vez."""
    casos = [(n, p, sale, que) for grupo, sale, que in (
        (PROPUESTAS_VALIDAS, 0, "propuestas"), (PROPUESTAS_INVALIDAS, 1, "propuestas"),
        (CAMBIO_VALIDAS, 0, "cambio"), (CAMBIO_INVALIDAS, 1, "cambio")) for n, p in grupo.items()]
    with ThreadPoolExecutor((os.cpu_count() or 2) * 2) as varias:
        resultados = list(varias.map(probar_variante, casos))
    for linea, _ in resultados:
        if linea:
            print(linea)
    problemas = [problema for _, problema in resultados if problema]
    if problemas:
        falla("\n".join(problemas))
    print(f"{sum(c[2] == 0 for c in casos)} válidas y {sum(c[2] for c in casos)} inválidas")


# --- Los textos: el código suelto se corre tal como está publicado

def correr_pruebas(metodos, espacio, preparar):
    """Arma una clase de pruebas con métodos sueltos, y dice cuáles pasan."""
    cuerpo = "class Suelta(unittest.TestCase):\n" + "\n".join("    " + r if r else r for r in metodos.splitlines())
    ambito = {**espacio, "unittest": unittest}
    exec(cuerpo, ambito)
    ambito["Suelta"].setUp = preparar
    pasan = {}
    for prueba in unittest.defaultTestLoader.loadTestsFromTestCase(ambito["Suelta"]):
        r = unittest.TestResult()
        prueba.run(r)
        if r.errors:
            falla(r.errors[0][1])
        pasan[prueba.id().rsplit(".", 1)[-1]] = r.wasSuccessful()
    return pasan


def con_tabla(tabla, *filas):
    def preparar(self):
        self.base = sqlite3.connect(":memory:")
        self.addCleanup(self.base.close)
        self.base.execute(tabla)
        for orden in filas:
            self.base.execute(orden)
    return preparar


def aplicar_diff(diff, archivos):
    """Aplica un parche publicado con git, y exige que los números de línea sean los que dice."""
    with tempfile.TemporaryDirectory() as tmp:
        for nombre, texto in archivos.items():
            (Path(tmp) / nombre).write_text(texto, encoding="utf-8")
        (Path(tmp) / "x.patch").write_text(diff, encoding="utf-8")
        salida = git(tmp, "apply", "--verbose", "x.patch")
        if "offset" in salida or "fuzz" in salida:
            falla(salida)
        return {nombre: (Path(tmp) / nombre).read_text(encoding="utf-8") for nombre in archivos}


def cargar(texto, **ambito):
    exec(texto, ambito)
    return ambito


def lecturas():
    """La cocina, y lo que las lecturas afirman de SQLite."""
    for final in FINALES:
        diff = bloques("lectura-1" + final, "diff")[0]
        prueba, corregida = bloques("lectura-1" + final, "python")
        propuesta = "".join(r[1:] + "\n" for r in diff.splitlines() if not r.startswith("-"))
        antes = "".join(r[1:] + "\n" for r in diff.splitlines() if not r.startswith("+"))
        preparar = con_tabla("CREATE TABLE viandas (persona TEXT, dia TEXT, cantidad INTEGER)")
        suyas = ("def test_seis(self):\n    anotar(self.base, 'Ada', '2026-12-07', 6)\n"
                 "def test_siete(self):\n    with self.assertRaises(ValueError):\n        anotar(self.base, 'Ada', '2026-12-07', 7)\n")
        dan = [correr_pruebas(prueba + suyas, cargar(codigo), preparar) for codigo in (antes, propuesta, corregida)]
        nombre = re.search(r"def (test_\w+)", prueba)[1]
        exigir([d[nombre] for d in dan] == [False, False, True] and dan[1]["test_seis"] and dan[1]["test_siete"] and dan[2]["test_seis"]
               and dan[2]["test_siete"], f"lectura 1{final}: sus pruebas pasan, la nueva falla antes y pasa después")
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE prestamos (id INTEGER PRIMARY KEY)")
    con.execute("INSERT INTO prestamos VALUES (1)")
    for final in FINALES:
        exigir("ALTER TABLE prestamos ADD COLUMN devuelto_en TEXT" in (CLASE / f"lectura-3{final}").read_text(encoding="utf-8"),
               "la lectura 3 publica el ALTER")
    try:
        con.execute("ALTER TABLE prestamos ADD COLUMN otra TEXT DEFAULT CURRENT_TIMESTAMP")
        falla("SQLite aceptó CURRENT_TIMESTAMP en ADD COLUMN")
    except sqlite3.OperationalError as error:
        print("bien", error)
    con.execute("ALTER TABLE prestamos ADD COLUMN devuelto_en TEXT")
    exigir(con.execute("SELECT * FROM prestamos").fetchall() == [(1, None)], "las filas que estaban quedan con NULL")


PRUEBAS_HORNO = '''\
import sqlite3
import unittest

from horno import cancelar, reservar, turnos


class PruebasDeTurnos(unittest.TestCase):
    def setUp(self):
        self.base = sqlite3.connect(":memory:")
        self.addCleanup(self.base.close)
        self.base.execute(
            "CREATE TABLE turnos (id INTEGER PRIMARY KEY, persona TEXT, dia TEXT)")
        reservar(self.base, "Ema", "2026-12-09")

    def test_cancelar(self):
        cancelar(self.base, 1, "Ema")
        self.assertEqual(turnos(self.base), [])

    def test_cancelar_ajeno(self):
        cancelar(self.base, 1, "Iris")
        self.assertEqual(turnos(self.base), [(1, "Ema")])
'''


def horno():
    """El error plantado: cada afirmación que se puede correr."""
    for final in FINALES:
        antes = bloques("error" + final, "python")[0]
        despues = aplicar_diff(bloques("error" + final, "diff")[0], {"horno.py": antes, "test_horno.py": PRUEBAS_HORNO})
        viejo, nuevo = cargar(antes), cargar(despues["horno.py"])
        corregido = cargar(despues["horno.py"].replace('WHERE id = ?", (numero,)', 'WHERE id = ? AND persona = ?", (numero, persona)'))

        def base(codigo):
            con = sqlite3.connect(":memory:")
            con.execute("CREATE TABLE turnos (id INTEGER PRIMARY KEY, persona TEXT, dia TEXT)")
            codigo["reservar"](con, "Ema", "2026-12-09")
            return con

        def suite(codigo, texto):
            metodos = texto.split("2026-12-09\")\n", 1)[1]
            metodos = "\n".join(r[4:] for r in metodos.splitlines())
            return correr_pruebas(metodos, codigo, lambda self: setattr(self, "base", base(codigo)))
        exigir(suite(viejo, PRUEBAS_HORNO) == {"test_cancelar": True, "test_cancelar_ajeno": True}, "antes, pasaban las dos")
        exigir(suite(nuevo, despues["test_horno.py"]) == {"test_cancelar": True, "test_cancelar_dos_veces": True}, "1: las que quedaron pasan")
        exigir(suite(nuevo, PRUEBAS_HORNO)["test_cancelar_ajeno"] is False, "6: la que se fue falla con la propuesta")
        con = base(nuevo)
        exigir(nuevo["cancelar"](con, 1, "Iris") is True and nuevo["turnos"](con) == [], "3, 4 y 5: Iris borra el de Ema y recibe True")
        con = base(viejo)
        exigir(viejo["cancelar"](con, 1, "Iris") is None and viejo["turnos"](con) == [(1, "Ema")], "7: antes no había error, y el turno seguía")
        exigir(suite(corregido, PRUEBAS_HORNO)["test_cancelar_ajeno"] and all(suite(corregido, despues["test_horno.py"]).values()),
               "8: con la condición pasan todas, también la que se fue")
        con = base(corregido)
        exigir(corregido["cancelar"](con, 1, "Iris") is False and corregido["cancelar"](con, 1, "Ema") is True, "8: False y True")


PRUEBAS_HUERTA = '''\
import sqlite3
import unittest

from herramientas import prestadas, prestar


class PruebasDeHerramientas(unittest.TestCase):
    def setUp(self):
        self.base = sqlite3.connect(":memory:")
        self.base.execute(TABLA)
        self.addCleanup(self.base.close)

    def test_maximo(self):
        prestar(self.base, "Ada", "Pala")
        prestar(self.base, "Ada", "Rastrillo")
        with self.assertRaises(ValueError):
            prestar(self.base, "Ada", "Azada")
        self.assertEqual(prestadas(self.base, "Ada"), 2)

    def test_devolver_libera(self):
        pass
'''


def huerta():
    """El caso de la parte 8."""
    tabla = ("CREATE TABLE prestamos (id INTEGER PRIMARY KEY, persona TEXT, herramienta TEXT, devuelta INTEGER NOT NULL DEFAULT 0)")
    for final in FINALES:
        antes = next(b for b in bloques("practica" + final, "python") if b.startswith("MAXIMO"))
        despues = aplicar_diff(bloques("practica" + final, "diff")[0], {"herramientas.py": antes, "test_herramientas.py": PRUEBAS_HUERTA})
        prueba = solucion(final)["huerta"]
        nombre = re.search(r"def (test_\w+)", prueba)[1]
        nuevo = cargar(despues["herramientas.py"])
        corregido = cargar(despues["herramientas.py"].replace("persona) < 2", "persona) < MAXIMO"))
        metodos = "\n".join(r[4:] for r in despues["test_herramientas.py"].split("self.base.close)\n", 1)[1].splitlines())
        exigir(all(correr_pruebas(metodos, nuevo, con_tabla(tabla)).values()), "las pruebas de la propuesta pasan")
        exigir([correr_pruebas(prueba, c, con_tabla(tabla))[nombre] for c in (nuevo, corregido)] == [False, True],
               "la prueba publicada falla con la propuesta y pasa con la corrección")


def preguntas():
    """Lo que afirman las preguntas y se puede correr."""
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE IF NOT EXISTS socios (id INTEGER PRIMARY KEY)")
    con.execute("INSERT INTO socios VALUES (1)")
    con.execute("CREATE TABLE IF NOT EXISTS socios (id INTEGER PRIMARY KEY, correo TEXT)")
    exigir([f[1] for f in con.execute("PRAGMA table_info(socios)")] == ["id"]
           and con.execute("SELECT count(*) FROM socios").fetchone() == (1,), "rep-1: queda igual que antes")
    exigir(con.execute("SELECT avg(d) FROM (SELECT 4 AS d UNION ALL SELECT NULL UNION ALL SELECT 6)").fetchone() == (5.0,),
           "c3-2: avg no cuenta los NULL")
    for idioma in ("", ".en"):
        datos = json.loads((CLASE / f"autoevaluacion{idioma}.json").read_text(encoding="utf-8"))["preguntas"]
        texto = (datos["final-5"] if idioma else next(p for p in datos if p["id"] == "final-5"))["enunciado"]
        diff = re.search(r"```diff\n(.*?)```", texto, re.S)[1]
        for signo, total in (("+", 3), ("-", 2)):
            codigo = "".join(r[1:] + "\n" for r in diff.splitlines() if r[0] in (" ", signo))
            con = sqlite3.connect(":memory:")
            con.row_factory = sqlite3.Row
            con.execute("CREATE TABLE reservas (id INTEGER PRIMARY KEY, banda TEXT, hora TEXT, dia TEXT, estado TEXT, telefono TEXT)")
            con.executemany("INSERT INTO reservas (banda, hora, dia, estado) VALUES (?, ?, 'x', ?)",
                            [("a", "10", "activa"), ("b", "11", "activa"), ("c", "12", "cancelada")])
            ver = cargar(codigo, conexion=lambda: con, render_template=lambda _, reservas, total=None: reservas)["ver_dia"]
            exigir(len(ver("x")) == total, f"final-5{idioma}: con las líneas «{signo}» se ven {total}")


if __name__ == "__main__":
    {"lecturas": lecturas, "horno": horno, "huerta": huerta, "preguntas": preguntas, "practica": practica,
     "servidor": servidor, "variantes": variantes, "resolver": resolver}[sys.argv[1]](*sys.argv[2:])
