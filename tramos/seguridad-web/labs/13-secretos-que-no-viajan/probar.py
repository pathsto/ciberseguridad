"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador.

Con el argumento «parcial» corre solo lo que no necesita Flask.
"""
import http.cookiejar
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

lab, tmp = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
PARCIAL = sys.argv[3:] == ["parcial"]
clase = lab.parent.parent / "clases" / "13-secretos-que-no-viajan"
BLOQUE = re.compile(r"^```(?:python|js)\n(.*?)^```$", re.M | re.S)
ORDENES = re.compile(r"^ *```sh\n(.*?)^ *```$", re.M | re.S)
CLAVE = re.compile("tlr_[A-Za-z0-9]{32}")
problemas = []


def leer(nombre, sufijo=""):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def bloque(marca, archivo="solucion-practica"):
    hallados = [b for b in BLOQUE.findall(leer(archivo)) if marca in b]
    assert len(hallados) == 1, f"{archivo}: {len(hallados)} bloques con {marca!r}"
    return hallados[0]


def pedir(condicion, texto):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)


def cortar(texto):
    """Sin lo que cambia en cada copia: claves, textos al azar y números de commit."""
    texto = CLAVE.sub("tlr_…", texto)
    texto = re.sub(r"\b[0-9a-f]{40,64}\b", "…", texto)
    texto = re.sub(r'"[A-Za-z0-9]{32,43}"', '"…"', texto)
    texto = re.sub(r"pg-[A-Za-z0-9]{28}", "pg-…", texto)
    return re.sub(r"^[0-9a-f]{7,12} ", "####### ", texto, flags=re.M)


def mostrar(titulo, salida, sangria=""):
    salida = cortar(salida)
    print(f"\n--- {titulo}\n{salida}--- fin", flush=True)
    escrita = "".join(sangria + r + "\n" for r in salida.splitlines())
    for sufijo in ("", ".en"):
        if f"{sangria}```text\n{escrita}{sangria}```" not in leer("solucion-practica", sufijo):
            problemas.append(f"solucion-practica{sufijo}.md no trae la salida de «{titulo}»")


def cambiar(texto, viejo, nuevo):
    assert texto.count(viejo) == 1, f"{texto.count(viejo)} veces: {viejo!r}"
    return texto.replace(viejo, nuevo)


def correr(carpeta, *args, entrada=None):
    return subprocess.run([sys.executable, "-X", "utf8", *args], cwd=carpeta, text=True, encoding="utf-8", input=entrada,
                          timeout=120, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout


def git(carpeta, *args):
    return subprocess.run(["git", *args], cwd=carpeta, check=True, text=True, encoding="utf-8",
                          stdout=subprocess.PIPE).stdout


def orden(marca, archivo="practica"):
    """Un renglón de git publicado, tal como está, corrido por el shell."""
    renglones = {r.strip() for b in ORDENES.findall(leer(archivo)) for r in b.splitlines()}
    halladas = [r for r in renglones if marca in r]
    assert len(halladas) == 1, f"{archivo}: {halladas} con {marca!r}"
    return lambda carpeta: subprocess.run(["sh", "-c", halladas[0]], cwd=carpeta, check=False, text=True,
                                          encoding="utf-8", stdout=subprocess.PIPE).stdout


print(sys.version, "|", git(tmp, "version").strip(), "" if PARCIAL else "| Flask " + version("flask"), flush=True)
for archivo in ("lectura-1", "lectura-2", "lectura-3", "practica", "solucion-practica"):
    for nombre, forma in (("programas", BLOQUE), ("comandos", ORDENES)):
        pedir(forma.findall(leer(archivo)) == forma.findall(leer(archivo, ".en")), f"{archivo}: mismos {nombre} en ES y EN")

# --- La carpeta de quien estudia, parte por parte ---
base = tmp / "taller13"
shutil.copytree(lab / "inicial", base, ignore=shutil.ignore_patterns("__pycache__"))
repo, copia = base / "repo", base / "copia"
print(correr(base, "preparar.py"), end="")
pedir("Ya hay una carpeta" in correr(base, "preparar.py"), "preparar.py no pisa lo que ya hay")
pedir(git(repo, "status", "--porcelain") == "" and git(copia, "status", "--porcelain") == "", "repo y copia quedan limpios")
pedir(len(git(repo, "log", "--format=%H").split()) == 6, "seis commits")
pedir((repo / "claves.env").stat().st_mode & 0o077 == 0, "claves.env lo lee solo su cuenta")

# Parte 1.
HOY, HISTORIA, TODO = orden('git grep -n "tlr_"'), orden('git log --all --oneline --name-status'), orden("git grep -n --untracked")
mostrar("archivos de hoy", HOY(repo))
mostrar("la historia", HISTORIA(repo))
de_hoy = HOY(repo).splitlines()
mostrar("lo que Git ignora", "".join(r + "\n" for r in TODO(repo).splitlines() if r not in de_hoy))
pedir(orden('git grep -n "tlr_"', "lectura-1")(repo) == HOY(repo), "lectura 1: el primer comando es el de la práctica")
escapadas = {}
for archivo, texto in (("servicios.py", (repo / "taller/servicios.py").read_text("utf-8")),
                       ("turnos.js", (repo / "taller/static/turnos.js").read_text("utf-8")),
                       ("respaldo.env", git(repo, "show", git(repo, "log", "--format=%H", "--diff-filter=D").split()[0])),
                       ("taller.log", (repo / "registro/taller.log").read_text("utf-8"))):
    escapadas[archivo] = CLAVE.search(texto)[0]
pedir(len(set(escapadas.values())) == 4, "son cuatro claves distintas")
pedir(CLAVE.findall((repo / "claves.env").read_text("utf-8")) == [escapadas["taller.log"]], "la del registro es la de claves.env")


def probar(clave):
    return correr(base, "servicio.py", "probar", entrada=clave + "\n")


pedir([probar(c) for c in escapadas.values()] == [f"Aceptada: es «{n}».\n" for n in ("avisos", "turnos", "respaldo", "repuestos")],
      "el servicio acepta las cuatro")
pedir("no emitió" in probar("tlr_CAMBIAR_ESTA_CLAVE"), "la del ejemplo no la emitió")
mostrar("listar", correr(base, "servicio.py", "listar"))

# Parte 3.
DETECTOR = (base / "detector.py").read_text("utf-8")
FUNCION = re.search(r"^def sospechosa\(.*?(?=^\n\ndef )", DETECTOR, re.M | re.S)[0]


def con_regla(texto):
    return cambiar(DETECTOR, FUNCION, texto)


reglas = [b for b in BLOQUE.findall(leer("solucion-practica")) if "def sospechosa" in b]
assert len(reglas) == 2
(base / "detector.py").write_text(con_regla(reglas[0]), "utf-8")
mostrar("una regla, vistas", correr(base, "medir.py").splitlines()[-1] + "\n")
print(correr(base, "medir.py", "nuevas"))
(base / "detector.py").write_text(con_regla(reglas[1]), "utf-8")
mostrar("dos reglas, vistas", correr(base, "medir.py"))
mostrar("dos reglas, nuevas", correr(base, "medir.py", "nuevas"))
mostrar("detector.py repo", correr(base, "detector.py", "repo"))
pedir("tlr_" in correr(base, "medir.py", "lineas") and "se escapa" not in correr(base, "medir.py", "lineas"), "medir.py lineas no dice la respuesta")

# Parte 4.
SIN_REVOCAR = tmp / "sin-revocar.json"
shutil.copy(base / "servicio.json", SIN_REVOCAR)
antes = probar(escapadas["respaldo.env"])
for nombre in ("avisos", "respaldo", "turnos", "repuestos"):
    correr(base, "servicio.py", "revocar", nombre)
mostrar("probar respaldo", antes + probar(escapadas["respaldo.env"]), "   ")
pedir(all("revocada" in probar(c) for c in escapadas.values()), "las cuatro se rechazan")
for nombre in ("avisos", "turnos", "repuestos"):
    dijo = correr(base, "servicio.py", "emitir", nombre)
    pedir("claves.env" in dijo and not CLAVE.search(dijo), f"emitir {nombre} no muestra la clave")
mostrar("listar después", correr(base, "servicio.py", "listar"), "   ")
pedir((repo / "claves.env").stat().st_mode & 0o077 == 0, "claves.env sigue cerrado")

# Parte 5: las piezas de la solución.
PLANTILLA = lab / "inicial" / "plantilla"
PRUEBAS = bloque("def respuestas(self)")
SERVICIOS, COMPROBAR = bloque('@rutas.get("/turnos")'), bloque("def comprobar(claves)")
ARRANQUE, FETCH = bloque("claves.comprobar("), bloque('fetch("/turnos")')
INICIAL = {n: (repo / n).read_text("utf-8") for n in (
    "taller/claves.py", "taller/__init__.py", "taller/servicios.py", "taller/static/turnos.js", "pruebas/test_secretos.py")}
BUENA = dict(INICIAL)
BUENA["taller/claves.py"] = cambiar(INICIAL["taller/claves.py"], "\n\n\ndef leer(", "\n" + COMPROBAR.rstrip() + "\n\n\ndef leer(")
BUENA["taller/__init__.py"] = cambiar(INICIAL["taller/__init__.py"], '    app.extensions["claves"] = claves.leer(app.config["CLAVES"])\n', ARRANQUE)
cabeza = INICIAL["taller/servicios.py"].split("\nAVISOS = ")[0]
BUENA["taller/servicios.py"] = cabeza + "\n\n" + SERVICIOS
BUENA["taller/static/turnos.js"] = re.sub(r"^    const respuesta = .*\n", FETCH, re.sub(
    r"^const CLAVE.*\n", "", INICIAL["taller/static/turnos.js"], flags=re.M), flags=re.M)
vieja = INICIAL["pruebas/test_secretos.py"]
i, j = vieja.index("    def respuestas(self)"), vieja.index("\n\nif __name__")
BUENA["pruebas/test_secretos.py"] = vieja[:i] + PRUEBAS + vieja[j:]
pedir(not CLAVE.search("".join(BUENA.values())), "la solución no tiene claves escritas")


def escribir(carpeta, archivos):
    for nombre, texto in archivos.items():
        (carpeta / nombre).write_text(texto, "utf-8")


def unittest(carpeta):
    return re.sub(r"^(Ran \d+ tests?) in .*$", r"\1", correr(carpeta, "-m", "unittest", "discover", "-s", "pruebas"), flags=re.M)


if not PARCIAL:
    escribir(repo, {"pruebas/test_secretos.py": BUENA["pruebas/test_secretos.py"]})
    salida = unittest(repo)
    print("\n--- antes.txt entero\n" + cortar(salida))
    pedir(not CLAVE.search(salida), "al fallar, las pruebas no muestran la clave")
    mostrar("antes.txt", "".join(re.findall(r"^(?:FAIL|ERROR|AssertionError|Ran|OK).*\n", salida, re.M)))
escribir(repo, BUENA)
if not PARCIAL:
    mostrar("despues.txt", unittest(repo))
    # La nota 8 del informe: con la clave otra vez en el registro, el recorrido pasa y la otra prueba no.
    con_clave = {"taller/servicios.py": cambiar(BUENA["taller/servicios.py"], 'tipo=%s", tipo)', 'tipo=%s clave=%s", tipo, clave("REPUESTOS"))')}
    escribir(repo, con_clave)
    fallaron = re.findall(r"^(?:FAIL|ERROR): (\w+)", unittest(repo), re.M)
    pedir(fallaron == ["test_el_registro_no_trae_la_clave"], f"clave en el registro: falla solo {fallaron}")
    escribir(repo, BUENA)

# Parte 6.
hoja = repo / "registro" / "taller.log"
hoja.write_text(CLAVE.sub("[clave quitada]", hoja.read_text("utf-8")), "utf-8")
pedir("sospechosos" in correr(repo, "../detector.py", "."), "el detector corre desde repo")
git(repo, "add", "taller", "pruebas")
git(repo, "commit", "-q", "-m", "Leer las claves de claves.env y no mostrarlas")
EN_REPO = '-G"tlr_[A-Za-z0-9]{32}"'
mostrar("repo con -G", subprocess.run(["sh", "-c", "git log --all --oneline " + EN_REPO], cwd=repo, text=True,
                                      encoding="utf-8", stdout=subprocess.PIPE).stdout)
mostrar("reescribir.py", correr(base, "reescribir.py"))
pedir(orden("git -C limpio")(base) == "", "en limpio no queda ninguna")
mostrar("copia con -G", orden("git -C copia")(base))
pedir(git(base / "limpio", "ls-files") == git(repo, "ls-files"), "limpio tiene los mismos archivos")
pedir(len(set(CLAVE.findall(git(copia, "log", "--all", "-p")))) == 3, "en copia siguen tres")
pedir(git(repo, "log", "--all", "--", "claves.env") == "", "claves.env nunca entró en un commit")
partida = base / "partida"
shutil.copytree(copia, partida)
cero = 'def sospechosa(renglon):\n    return bool(re.search("tlr_[A-Za-z0-9]{32}", renglon))\n'
(partida / "taller/servicios.py").write_text('clave = "tlr_" + "' + "aB3d" * 8 + '"\n', "utf-8")
(partida / "taller/static/turnos.js").write_text("", "utf-8")
(partida / "detector.py").write_text(con_regla(cero), "utf-8")
pedir("sospechosos: 0." in correr(partida, "detector.py", "."), "una clave partida en dos no se detecta")
shutil.rmtree(partida)


# --- El verificador ---
def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], text=True, encoding="utf-8", timeout=600,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


codigo, texto = verificar(base)
print("\n--- check.sh con la solución\n" + texto)
pedir(not CLAVE.search(texto), "el verificador no muestra claves")
if PARCIAL:
    print("\nParcial: falta lo que usa Flask.", *problemas, sep="\n- ")
    sys.exit(0)
pedir(codigo == 0 and texto.endswith("Todo bien.\n"), "acepta la solución")
virgen = tmp / "virgen"
shutil.copytree(lab / "inicial", virgen, ignore=shutil.ignore_patterns("__pycache__"))
pedir(verificar(virgen)[0] == 2, "sin preparar.py, avisa y no revisa")
correr(virgen, "preparar.py")
codigo, texto = verificar(virgen)
print("\n--- check.sh con la carpeta como viene\n" + texto)
pedir(codigo == 1, "rechaza la carpeta como viene")

S, T, P, I, J = "taller/servicios.py", "pruebas/test_secretos.py", "taller/claves.py", "taller/__init__.py", "taller/static/turnos.js"


def variante(archivo, *cambios):
    texto = BUENA[archivo]
    for viejo, nuevo in cambios:
        texto = cambiar(texto, viejo, nuevo)
    return {archivo: texto}


def quitar(nombre):
    texto = re.sub(rf"    def {nombre}\(self\):\n(?:        .*\n|\n)+?(?=    def |\n*if __name__)", "", BUENA[T])
    assert texto != BUENA[T], nombre
    return {T: texto}


RAISE = 'raise RuntimeError(f"Revisá'
ACEPTA = {
    "corta con SystemExit": {**variante(P, (RAISE, 'raise SystemExit(f"Revisá')), T: BUENA[T].replace("RuntimeError", "SystemExit")},
    "corta con ValueError y otro texto": {**variante(P, (RAISE + " claves.env: falta la clave, o es la del ejemplo, en ", 'raise ValueError(f"mal: ')),
                                          T: BUENA[T].replace("RuntimeError", "ValueError")},
    "turnos para cualquiera que entró": variante(S, ('pedir_rol("cliente")', 'pedir_rol("cliente", "tecnico", "coordinacion")')),
    "turnos devuelve la lista sin jsonify": variante(S, ("return jsonify(current_app.config[\"SERVICIO\"].pedir(clave(\"TURNOS\"), \"turnos\"))",
                                                         "return current_app.config[\"SERVICIO\"].pedir(clave(\"TURNOS\"), \"turnos\")")),
    "comprueba en create_app": {**variante(I, ("claves.comprobar(claves.leer(app.config[\"CLAVES\"]))",
                                "claves.leer(app.config[\"CLAVES\"])\n    for n in claves.NOMBRES:\n"
                                "        if len(app.extensions[\"claves\"].get(n, \"\")) != 36:\n            raise RuntimeError(n)")),
                                P: INICIAL[P]},
    "pruebas con assertNotRegex": variante(T, ("self.assertEqual(len(CLAVE.findall(anotado)), 0)", "self.assertNotRegex(anotado, CLAVE)")),
    "la prueba del registro busca solo la clave del taller": variante(T, (
        "self.assertEqual(len(CLAVE.findall(anotado)), 0)",
        'self.assertNotIn(self.taller.claves["REPUESTOS"], anotado)')),
    "pruebas que buscan las claves del taller y la forma": variante(T, (
        "self.assertEqual(len(CLAVE.findall(anotado)), 0)",
        "self.assertFalse(any(c in anotado for c in self.taller.claves.values()) or CLAVE.search(anotado))")),
    "registro con el nombre de la clave": variante(S, ('tipo=%s", tipo)', 'tipo=%s con=REPUESTOS", tipo)')),
}
SIN_AVISO = ('if malas:', 'if False:')
MAL_APP = {
    "sin comprobar nada": variante(P, SIN_AVISO),
    "no mira la del ejemplo": variante(P, ('in ("", EJEMPLO)', '== ""')),
    "no mira las que faltan": variante(P, ('claves.get(nombre, "") in ("", EJEMPLO)', "claves.get(nombre) == EJEMPLO")),
    "no dice cuál es": variante(P, (", en {', '.join(malas)}.", ".")),
    "un valor por defecto": variante(P, (SIN_AVISO[0], "claves.update({n: 'tlr_defecto' for n in malas})\n    " + SIN_AVISO[1])),
    "la clave en el registro": variante(S, ('tipo=%s", tipo)', 'tipo=%s clave=%s", tipo, clave("REPUESTOS"))')),
    "media clave en el registro": variante(S, ('tipo=%s", tipo)', 'tipo=%s clave=%s", tipo, clave("REPUESTOS")[:24])')),
    "sin registro": variante(S, ('    registro.info("pedido al servicio: repuestos tipo=%s", tipo)\n', "")),
    "turnos sin sesión": variante(S, ('    pedir_rol("cliente")\n', "")),
    "turnos.js sigue llamando al servicio": variante(J, ('fetch("/turnos")', 'fetch("https://servicio.invalid/turnos")')),
    "la clave en la página de error": variante(I, ('render_template("error.html"), 502', 'render_template("error.html") + str(app.extensions["claves"]), 502')),
    "la clave en una cabecera": variante(S, ('return jsonify(current_app.config["SERVICIO"].pedir(clave("TURNOS"), "turnos"))',
                                             'return current_app.config["SERVICIO"].pedir(clave("TURNOS"), "turnos"), {"X-Clave": clave("TURNOS")}')),
}
MAL_PRUEBAS = {
    "sin ninguna": ({T: vieja}, 7),
    "sin la del recorrido": (quitar("test_ninguna_respuesta_trae_una_clave"), 4),
    "sin la del registro": (quitar("test_el_registro_no_trae_la_clave"), 1),
    "sin la de la que falta": (quitar("test_sin_una_clave_no_arranca"), 1),
    "sin la del ejemplo": (quitar("test_con_la_clave_del_ejemplo_no_arranca"), 1),
    "recorrido sin turnos.js": (variante(T, ('        yield "turnos.js", self.ana.get("/static/turnos.js", buffered=True)\n', "")), 1),
    "recorrido sin la página de error": (variante(T, ('        yield "una clave rechazada", self.tomas.get("/repuestos/pantalla")\n', "")), 1),
    "recorrido sin cabeceras": (variante(T, ("{respuesta.headers}{respuesta.text}", "{respuesta.text}")), 1),
    "una que falla con el arreglo": (variante(T, ("status_code, 303", "status_code, 200")), 1),
}


def nueva(nombre, archivos=None, antes_de_guardar=None, guardar=True):
    """Una copia de la carpeta terminada, con otros archivos."""
    carpeta = tmp / nombre
    shutil.copytree(base, carpeta, ignore=shutil.ignore_patterns("__pycache__", "limpio", "copia"))
    escribir(carpeta / "repo", archivos or {})
    if antes_de_guardar:
        antes_de_guardar(carpeta)
    if guardar and git(carpeta / "repo", "status", "--porcelain"):
        git(carpeta / "repo", "add", "-A")
        git(carpeta / "repo", "commit", "-q", "-m", "Otra versión")
    return carpeta


def caso_acepta(i, nombre, archivos):
    codigo, texto = verificar(nueva(f"acepta{i}", archivos))
    return codigo == 0, f"acepta: {nombre}", texto


def seccion(texto, titulo):
    return texto.split(f"== {titulo}\n", 1)[1].split("\n== ")[0]


def caso_app(i, nombre, archivos):
    codigo, texto = verificar(nueva(f"app{i}", archivos))
    return codigo == 1 and "FALLA" in seccion(texto, "La aplicación"), f"rechaza la aplicación: {nombre}", texto


def caso_pruebas(i, nombre, archivos, cuantas):
    codigo, texto = verificar(nueva(f"pruebas{i}", archivos))
    bien = codigo == 1 and texto.endswith(f"Para revisar: {cuantas}.\n") and "FALLA" not in seccion(texto, "La aplicación")
    return bien, f"rechaza las pruebas: {nombre}", texto


def caso_estado(i, nombre, cambio, parte, guardar=True):
    codigo, texto = verificar(nueva(f"estado{i}", antes_de_guardar=cambio, guardar=guardar))
    return codigo == 1 and "FALLA" in seccion(texto, parte), f"rechaza: {nombre}", texto


def anexar(ruta, texto):
    def cambio(carpeta):
        with (carpeta / "repo" / ruta).open("a", encoding="utf-8") as hoja:
            hoja.write(texto(carpeta) if callable(texto) else texto)
    return cambio


def nueva_clave(carpeta):
    return "# " + CLAVE.search((carpeta / "repo" / "claves.env").read_text("utf-8"))[0] + "\n"


def nueva_en_historia(carpeta):
    anexar("taller/base.py", nueva_clave)(carpeta)
    git(carpeta / "repo", "commit", "-q", "-am", "Con la clave")
    git(carpeta / "repo", "revert", "--no-edit", "HEAD")


def con_env_en_git(carpeta):
    git(carpeta / "repo", "add", "-f", "claves.env")


def una_sin_revocar(carpeta):
    texto = (carpeta / "servicio.json").read_text("utf-8")
    (carpeta / "servicio.json").write_text(texto.replace('"vale": false', '"vale": true', 1), "utf-8")


def con_las_viejas(carpeta):
    shutil.copy(SIN_REVOCAR, carpeta / "servicio.json")
    (carpeta / "repo" / "claves.env").write_text("".join(
        f"{n}={escapadas[a]}\n" for n, a in (("AVISOS", "servicios.py"), ("TURNOS", "turnos.js"), ("REPUESTOS", "taller.log"))), "utf-8")


def sin_detector(carpeta):
    (carpeta / "detector.py").write_text(DETECTOR, "utf-8")


def marca_todo(carpeta):
    (carpeta / "detector.py").write_text(con_regla("def sospechosa(renglon):\n    return True\n"), "utf-8")


ESTADOS = [
    ("una clave escapada sin revocar", una_sin_revocar, "El servicio"),
    ("las claves viejas en claves.env", con_las_viejas, "El servicio"),
    ("claves.env dentro de Git", con_env_en_git, "El repositorio"),
    ("una clave vieja en el código de hoy", anexar("taller/base.py", f"# {escapadas['servicios.py']}\n"), "El repositorio"),
    ("una clave nueva en la historia", nueva_en_historia, "El repositorio"),
    ("el registro con la clave", anexar("registro/taller.log", f"clave={escapadas['taller.log']}\n"), "El repositorio"),
    ("el registro borrado", lambda c: (c / "repo/registro/taller.log").unlink(), "El repositorio"),
    ("cambios sin guardar", anexar("taller/base.py", "\n"), "El repositorio", False),
    ("el detector vacío", sin_detector, "Tu detector"),
    ("el detector que marca todo", marca_todo, "Tu detector"),
]
with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as grupo:
    tareas = [grupo.submit(caso_acepta, i, n, a) for i, (n, a) in enumerate(ACEPTA.items())]
    tareas += [grupo.submit(caso_app, i, n, a) for i, (n, a) in enumerate(MAL_APP.items())]
    tareas += [grupo.submit(caso_pruebas, i, n, *d) for i, (n, d) in enumerate(MAL_PRUEBAS.items())]
    tareas += [grupo.submit(caso_estado, i, *d) for i, d in enumerate(ESTADOS)]
    for tarea in tareas:
        bien, texto, detalle = tarea.result()
        pedir(bien, texto if bien else texto + "\n" + detalle)

# --- El servidor optativo, por HTTP y solo en 127.0.0.1 ---
RAIZ = "http://127.0.0.1:8018"


def entrar(nombre, contra):
    abrir = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())).open

    def ir(ruta, datos=None):
        cuerpo = None if datos is None else urllib.parse.urlencode(datos).encode()
        return abrir(urllib.request.Request(RAIZ + ruta, cuerpo, {"Origin": RAIZ}), timeout=10).read().decode()
    ir("/ingresar", {"nombre": nombre, "clave": contra})
    return ir


proceso = subprocess.Popen([sys.executable, "-u", "servir.py"], cwd=repo, text=True, encoding="utf-8",
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
try:
    contras = {}
    for renglon in proceso.stdout:
        partes = renglon.split()
        if len(partes) == 2 and partes[0] in ("ana", "bruno", "tomas", "carla"):
            contras[partes[0]] = partes[1]
        if "Running on" in renglon:
            pedir(RAIZ in renglon, "servir.py escucha solo en 127.0.0.1")
            break
    ana, tomas = entrar("ana", contras["ana"]), entrar("tomas", contras["tomas"])
    pedir("/static/turnos.js" in ana("/reparaciones/nueva") and "11:30" in ana("/turnos"), "servir.py: los horarios")
    pedir("Precio: 21000" in tomas("/repuestos/pantalla"), "servir.py: un repuesto")
    guion = urllib.request.urlopen(RAIZ + "/static/turnos.js", timeout=10).read().decode()
    pedir("fetch(" in guion, "turnos.js se puede pedir sin haber entrado")
finally:
    proceso.kill()
    proceso.wait()
pedir("tipo=pantalla" in hoja.read_text("utf-8").splitlines()[-1] and not CLAVE.search(hoja.read_text("utf-8")),
      "servir.py anota el pedido sin la clave")

if problemas:
    print("\nPara corregir:")
    for problema in problemas:
        print("-", problema.splitlines()[0])
    sys.exit(1)
print("\nTodo bien.")
