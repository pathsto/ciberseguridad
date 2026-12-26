"""Mantenimiento: corre lo que publica la clase, compara sus salidas, manda los pedidos desde
Chrome y desde Firefox si están, y prueba el verificador."""
import queue
import re
import shutil
import sqlite3
import subprocess
import sys
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

lab, tmp = Path(sys.argv[1]), Path(sys.argv[2])
sys.dont_write_bytecode = True
sys.path.insert(0, str(lab))
import navegador  # noqa: E402

clase = lab.parent.parent / "clases" / "10-un-pedido-que-no-quiso"
inicial = lab / "inicial"
BLOQUE = re.compile(r"^( *)```(python|html|js)\n(.*?)^ *```$", re.M | re.S)
problemas = []


def leer(nombre, sufijo=""):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def bloques(archivo, sufijo=""):
    return [re.sub(rf"^{margen}", "", texto, flags=re.M)
            for margen, _, texto in BLOQUE.findall(leer(archivo, sufijo))]


def bloque(marca, archivo="solucion-practica"):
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
PROTECCION = (inicial / "taller/proteccion.py").read_text("utf-8")
CUENTA = (inicial / "taller/cuenta.py").read_text("utf-8")
PAGINA = (inicial / "taller/templates/cuenta.html").read_text("utf-8")
MARCO = (inicial / "taller/templates/marco.html").read_text("utf-8")


def funcion(texto, nombre):
    """Una función entera, desde su def hasta la siguiente o hasta el final."""
    return re.search(rf"^def {nombre}\(.*?(?=\n\ndef |\Z)", texto, re.M | re.S)[0].rstrip("\n") + "\n"


def con_funciones(texto, *nuevas):
    for nueva in nuevas:
        nombre = re.match(r"def (\w+)", nueva)[1]
        texto = cambiar(texto, funcion(texto, nombre), nueva)
    return texto


ORIGEN = funcion(bloque("def origen_propio"), "origen_propio")
ORIGEN_MDN = cambiar(ORIGEN, 'sitio == "same-origin"', 'sitio in ("same-origin", "same-site")')
TOKENS = [funcion(bloque("def token_nuevo"), n) for n in ("token_nuevo", "token_correcto")]

RUTA = bloque('@rutas.post("/avisos")')
cuenta_post = cambiar(cambiar(CUENTA, '@rutas.get("/avisos")', '@rutas.post("/avisos")'),
                      'request.args.get("recibir")', 'request.form.get("recibir")')
pedir(RUTA in cuenta_post, "la ruta arreglada es la publicada")
enlace = next(r for r in PAGINA.splitlines(True) if "url_for('cuenta.avisos'" in r)
sin_token = cambiar(PAGINA, enlace, bloque("url_for('cuenta.avisos')"))
CAMPO = "  " + bloque('name="token"', "practica").strip() + "\n"


def con_campo(html):
    return re.sub(r'( *<form method="post"[^\n]*>\n)', r"\1" + CAMPO.replace("\\", r"\\"), html)


pagina, marco = con_campo(sin_token), con_campo(MARCO)
assert pagina.count('name="token"') == 2 and marco.count('name="token"') == 1

T_GET, T_ORIGEN, T_TOKEN = (bloque(m) for m in (
    "def test_un_get_no_cambia", "def test_otra_pagina_no_cambia", "def test_el_token_es_el"))
TRES = (T_GET, T_ORIGEN, T_TOKEN)


def armar(nombre, proteccion=(), pruebas=(), arreglos=None):
    """arreglos: rutas y su texto. proteccion: las funciones que reemplazan a las vacías."""
    carpeta = tmp / nombre
    shutil.copytree(inicial, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    (carpeta / "taller/proteccion.py").write_text(con_funciones(PROTECCION, *proteccion), "utf-8")
    for ruta, texto in (arreglos or {}).items():
        (carpeta / ruta).write_text(texto, "utf-8")
    if pruebas:
        archivo = carpeta / "pruebas/test_origen.py"
        archivo.write_text(cambiar(archivo.read_text("utf-8"), "    # Escribí acá tus pruebas.\n",
                                   "\n".join(pruebas)), "utf-8")
    return carpeta


POST = {"taller/cuenta.py": cuenta_post, "taller/templates/cuenta.html": sin_token}
TODO = {"taller/cuenta.py": cuenta_post, "taller/templates/cuenta.html": pagina,
        "taller/templates/marco.html": marco}


def unittest(carpeta):
    """Lo que escriben las pruebas. Si fallan, trae la carpeta temporal, que se llama al azar."""
    return re.sub(r"^(Ran \d+ tests?) in .*$", r"\1",
                  correr(carpeta, "-m", "unittest", "discover", "-s", "pruebas"), flags=re.M)


def renglones(salida):
    return "".join(re.findall(r"^(?:FAIL|ERROR|AssertionError|TypeError|Ran|OK).*\n", salida, re.M))


# --- Las salidas publicadas ---
como_viene = armar("como-viene")
pedir("OK" in unittest(como_viene).splitlines(), "como viene, el control pasa")
rojo = renglones(unittest(armar("rojo-get", pruebas=[T_GET])))
print("\n--- parte 3, antes del arreglo\n" + rojo)
pedir(rojo.count("FAIL: ") == 2, "parte 3: fallan las dos")
con_post = armar("con-post", arreglos=POST, pruebas=[T_GET])
pedir("OK" in unittest(con_post).splitlines(), "parte 3: con el arreglo pasan")
mostrar("sin-defensas", correr(con_post, "quien_pasa.py"))
rojo = renglones(unittest(armar("rojo-origen", arreglos=POST, pruebas=[T_GET, T_ORIGEN])))
print("\n--- parte 4, antes del arreglo\n" + rojo)
pedir(rojo.count("desde='") == 8, "parte 4: fallan los ocho casos")
regla_mdn = armar("regla-mdn", [ORIGEN_MDN], [T_GET, T_ORIGEN], POST)
mostrar("rojo-mdn", renglones(unittest(regla_mdn)))
mostrar("regla-mdn", correr(regla_mdn, "quien_pasa.py"))
solo_origen = armar("solo-origen", [ORIGEN], [T_GET, T_ORIGEN], POST)
pedir("OK" in unittest(solo_origen).splitlines(), "parte 4: con la regla del taller pasan")
mostrar("solo-origen", correr(solo_origen, "quien_pasa.py"))
rojo = renglones(unittest(armar("rojo-token", [ORIGEN], TRES, POST)))
print("\n--- parte 5, antes del arreglo\n" + rojo)
pedir(rojo.count("FAIL: ") == 1 and "no trae ningún token" in rojo, "parte 5: corta donde dice la solución")
buena = armar("buena", [ORIGEN, *TOKENS], TRES, TODO)
mostrar("despues", unittest(buena))
mostrar("las-dos", correr(buena, "quien_pasa.py"))
mostrar("regla-mdn-con-token", correr(armar("mdn-token", [ORIGEN_MDN, *TOKENS], TRES, TODO), "quien_pasa.py"))


# --- En el navegador ---
class Servidor:
    """servir.py con una base nueva. Junta los renglones que escribe."""
    def __init__(self, carpeta, *opciones):
        self.base = carpeta / "taller.db"
        self.base.unlink(missing_ok=True)
        self.proceso = subprocess.Popen([sys.executable, "-u", "servir.py", *opciones], cwd=carpeta, text=True,
                                        encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.cola = queue.Queue()
        threading.Thread(target=lambda: [self.cola.put(r) for r in self.proceso.stdout], daemon=True).start()
        self.clave = ""
        while True:
            renglon = self.cola.get(timeout=30)
            if renglon.split()[:1] == ["ana"]:
                self.clave = renglon.split()[1]
            if renglon.startswith("El taller está"):
                break
        esperar("http://127.0.0.1:8018/ingresar")

    def nuevos(self):
        """Espera un renglón hasta 10 segundos, y un poco más por si viene otro."""
        salida = []
        try:
            salida.append(self.cola.get(timeout=10).rstrip("\n"))
        except queue.Empty:
            return salida
        time.sleep(0.4)
        while not self.cola.empty():
            salida.append(self.cola.get().rstrip("\n"))
        return salida

    def fila(self, reponer=False):
        con = sqlite3.connect(self.base)
        if reponer:
            con.execute("UPDATE cuentas SET correo = 'ana@example.com', avisos = 'si' WHERE nombre = 'ana'")
            con.commit()
        dato = con.execute("SELECT correo, avisos FROM cuentas WHERE nombre = 'ana'").fetchone()
        con.close()
        return dato

    def cerrar(self):
        self.proceso.terminate()
        self.proceso.wait(timeout=10)


def esperar(url):
    for _ in range(100):
        try:
            return urllib.request.urlopen(url, timeout=5).read()
        except OSError:
            time.sleep(0.1)
    raise RuntimeError("no contesta " + url)


def entrar(ventana, servidor):
    ventana.abrir("http://127.0.0.1:8018/ingresar", espera=0)
    ventana.escribir("[name=nombre]", "ana")
    ventana.escribir("[name=clave]", servidor.clave)
    ventana.apretar("form button")
    servidor.nuevos()
    return time.monotonic()


def probar_boton(ventana, servidor, host, boton):
    """Aprieta un botón de la otra página. Devuelve la cookie, el sitio, el código y si cambió algo."""
    antes = servidor.fila(reponer=True)
    ventana.abrir(f"http://{host}:8019/", espera=0.2)
    dice = ""
    if boton == "script":
        ventana.correr("document.getElementById('script').click()")
        for _ in range(50):
            dice = ventana.correr("return document.getElementById('resultado').textContent")
            if dice:
                break
            time.sleep(0.1)
    else:
        ventana.apretar("#" + boton)
        dice = ventana.correr("return location.pathname")
    vistos = servidor.nuevos()
    for renglon in vistos:
        print("     ", renglon)
    partes = dict(p.split(": ", 1) for p in vistos[0].split(" | ")[1:4]) if vistos else {}
    codigo = vistos[0].rsplit(" ", 1)[1] if vistos else "no llegó"
    cambio = "cambió" if servidor.fila() != antes else "no cambió"
    servidor.fila(reponer=True)
    return f"cookie {partes.get('cookie')} | {partes.get('Sec-Fetch-Site')} | {codigo} | {cambio} | {dice}"


LAX = {
    ("localhost", "formulario"): "cookie no | cross-site | 303 | no cambió | ",
    ("localhost", "enlace"): "cookie sí | cross-site | 303 | cambió | ",
    ("localhost", "script"): "cookie no | cross-site | 303 | no cambió | No pude leer la respuesta.",
    ("127.0.0.1", "formulario"): "cookie sí | same-site | 303 | cambió | /cuenta",
    ("127.0.0.1", "enlace"): "cookie sí | same-site | 303 | cambió | /cuenta",
    ("127.0.0.1", "script"): "cookie sí | same-site | 303 | cambió | No pude leer la respuesta.",
}


def mirar(ventana):
    def etapa(titulo, carpeta, *opciones):
        print(f"\n   {titulo}", flush=True)
        return Servidor(carpeta, *opciones)

    s = etapa("como viene, SameSite=Lax", como_viene)
    try:
        entrar(ventana, s)
        for (host, boton), espero in LAX.items():
            visto = probar_boton(ventana, s, host, boton)
            pedir(visto.startswith(espero), f"Lax, {host}, {boton}: {visto}")
    finally:
        s.cerrar()

    s = etapa("como viene, sin SameSite", como_viene, "--sin-samesite")
    try:
        entro = entrar(ventana, s)
        for host, boton in (("localhost", "formulario"), ("localhost", "enlace"), ("localhost", "script"),
                            ("127.0.0.1", "formulario")):
            print(f"ver   sin atributo, {time.monotonic() - entro:.0f} s, {host}, {boton}:",
                  probar_boton(ventana, s, host, boton), flush=True)
        time.sleep(max(0, 125 - (time.monotonic() - entro)))
        for host in ("localhost", "127.0.0.1"):
            print(f"ver   sin atributo, {time.monotonic() - entro:.0f} s, {host}, formulario:",
                  probar_boton(ventana, s, host, "formulario"), flush=True)
    finally:
        s.cerrar()

    for titulo, carpeta, mismo in (("regla de MDN, sin token", regla_mdn, "303 | cambió"),
                                   ("regla del taller, sin token", solo_origen, "403 | no cambió"),
                                   ("las dos defensas", buena, "403 | no cambió")):
        s = etapa(titulo, carpeta, "--sin-samesite")
        try:
            entrar(ventana, s)
            visto = probar_boton(ventana, s, "localhost", "formulario")
            pedir("cookie sí | cross-site | 403 | no cambió" in visto, f"{titulo}, localhost, cookie nueva: {visto}")
            visto = probar_boton(ventana, s, "127.0.0.1", "formulario")
            pedir(f"cookie sí | same-site | {mismo}" in visto, f"{titulo}, 127.0.0.1: {visto}")
            visto = probar_boton(ventana, s, "127.0.0.1", "enlace")
            pedir("405 | no cambió" in visto, f"{titulo}, el enlace: {visto}")
            ventana.abrir("http://127.0.0.1:8018/cuenta", espera=0)
            if carpeta is buena:
                largo = ventana.correr("return " + bloque("[name=token]", "practica").strip().rstrip(";"))
                pedir(largo == 43 and f" {largo}:" in leer("solucion-practica"), f"la consola lee el token: {largo}")
            ventana.escribir("[name=correo]", "propio@example.org")
            ventana.apretar("form[action='/correo'] button")
            ventana.apretar("form[action='/avisos'] button")
            pedir(s.fila() == ("propio@example.org", "no"), f"{titulo}: los formularios del taller andan: {s.fila()}")
            for renglon in s.nuevos():
                print("     ", renglon)
            ventana.apretar("form[action='/salir'] button")
            pedir(ventana.correr("return location.pathname") == "/ingresar", f"{titulo}: «Salir» anda")
        finally:
            s.cerrar()


# --- El verificador ---
def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], text=True, encoding="utf-8",
                       timeout=600, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


# Cada verificación usa su carpeta y no abre puertos: corren mientras los navegadores esperan.
grupo = ThreadPoolExecutor(2)


vista_buena = grupo.submit(verificar, buena)
NUEVO, CORRECTO = TOKENS
HMAC = '''def token_correcto():
    trajo = request.form.get("csrf", "")
    return hmac.compare_digest(trajo.encode(), firma().encode())


def firma():
    from flask import current_app
    clave = current_app.extensions.setdefault("clave_del_token", secrets.token_bytes(32))
    return hmac.new(clave, g.sesion["huella"].encode(), "sha256").hexdigest()
'''
INGRESO = (inicial / "taller/ingreso.py").read_text("utf-8")
con_hmac = cambiar(INGRESO, 'return {"token": sesion["token"] if sesion else ""}',
                   'return {"token": proteccion.firma() if sesion else ""}')
otro_nombre = {ruta: texto.replace('name="token"', 'name="csrf"') for ruta, texto in TODO.items()}
OCULTO = cambiar(pagina, '  <button name="recibir" value="{{ otro }}">',
                 '  <input type="hidden" name="recibir" value="{{ otro }}">\n  <button>')
T_OCULTO = cambiar(T_GET, 'recibir="no", **self.ana.ocultos("/avisos")', '**self.ana.ocultos("/avisos")')
T_MEZCLA = [T_OCULTO, cambiar(T_ORIGEN, "**datos, **ocultos", "**{**ocultos, **datos}"),
            cambiar(T_TOKEN, "**datos, **ocultos", "**{**ocultos, **datos}")]
FIJO = cambiar(ORIGEN, 'request.host_url.rstrip("/")', '"http://127.0.0.1:8018"')
ACEPTA = {
    "HMAC de la sesión, con otro nombre de campo": (
        [ORIGEN, NUEVO, HMAC], TRES, {**otro_nombre, "taller/ingreso.py": con_hmac}),
    "el origen escrito a mano": ([FIJO, *TOKENS], TRES, TODO),
    "token_hex y comparación con ==": (
        [ORIGEN, cambiar(NUEVO, "token_urlsafe(32)", "token_hex(16)"),
         cambiar(CORRECTO, "hmac.compare_digest(trajo.encode(), guardado.encode())", "trajo == guardado")], TRES, TODO),
    "recibir en un campo oculto": ([ORIGEN, *TOKENS], T_MEZCLA, {**TODO, "taller/templates/cuenta.html": OCULTO}),
    "GET /avisos contesta con una página": (
        [ORIGEN, *TOKENS], TRES, {**TODO, "taller/cuenta.py": cuenta_post
                                  + '\n\n@rutas.get("/avisos")\ndef ver_avisos():\n    return ver()\n'}),
}
vistas_acepta = grupo.map(verificar, [armar(f"acepta{i}", *c) for i, c in enumerate(ACEPTA.values())])
BUENA = [ORIGEN, *TOKENS]
get_y_post = cambiar(cambiar(cuenta_post, '@rutas.post("/avisos")', '@rutas.route("/avisos", methods=["GET", "POST"])'),
                     'request.form.get("recibir")', 'request.values.get("recibir")')
CONSTANTE = cambiar(NUEVO, "secrets.token_urlsafe(32)", '"siempre-el-mismo-token"')
EXISTE = '''def token_correcto():
    from .base import abierta
    trajo = request.form.get("token", "")
    return bool(trajo) and abierta().execute("SELECT 1 FROM sesiones WHERE token = ?", (trajo,)).fetchone() is not None
'''
DE_LA_CUENTA = cambiar(EXISTE, 'WHERE token = ?", (trajo,)', 'WHERE token = ? AND cuenta_id = ?", (trajo, g.sesion["cuenta_id"])')
MAL_APP = {
    "como viene": ((), {}),
    "solo sin GET": ((), POST),
    "solo el origen": ([ORIGEN], POST),
    "solo el token": (TOKENS, TODO),
    "regla de MDN": ([ORIGEN_MDN, *TOKENS], TODO),
    "sin mirar Origin": ([cambiar(ORIGEN, 'return request.headers.get("Origin") == request.host_url.rstrip("/")', "return True"), *TOKENS], TODO),
    "Origin con startswith": ([cambiar(ORIGEN, 'request.headers.get("Origin") == request.host_url.rstrip("/")',
                                       'request.headers.get("Origin", "").startswith(request.host_url.rstrip("/"))'), *TOKENS], TODO),
    "sin Origin, pasa": ([cambiar(ORIGEN, 'request.headers.get("Origin") ==', 'request.headers.get("Origin", request.host_url.rstrip("/")) =='), *TOKENS], TODO),
    "exige Sec-Fetch-Site": ([cambiar(ORIGEN, "if sitio is not None:\n        ", "if True:\n        "), *TOKENS], TODO),
    "rechaza solo cross-site": ([cambiar(ORIGEN, 'sitio == "same-origin"', 'sitio != "cross-site"'), *TOKENS], TODO),
    "token constante": ([ORIGEN, CONSTANTE, CORRECTO], TODO),
    "cualquier token de la tabla": ([ORIGEN, NUEVO, EXISTE], TODO),
    "cualquier token de la cuenta": ([ORIGEN, NUEVO, DE_LA_CUENTA], TODO),
    "token vacío contra vacío": ([ORIGEN, NUEVO, cambiar(CORRECTO, "bool(guardado) and ", "")], TODO),
    "falta el campo en «Salir»": (BUENA, {**TODO, "taller/templates/marco.html": MARCO}),
    "falta el campo en el correo y en los avisos": (BUENA, {**TODO, "taller/templates/cuenta.html": sin_token}),
    "el GET sigue cambiando": (BUENA, {**TODO, "taller/cuenta.py": get_y_post}),
    "el identificador como token": ([ORIGEN, NUEVO, cambiar(
        CORRECTO, 'guardado = g.sesion["token"]', 'guardado = request.cookies.get("__Host-sesion", "")')],
        {**TODO, "taller/ingreso.py": cambiar(INGRESO, 'return {"token": sesion["token"] if sesion else ""}',
                                              'return {"token": request.cookies.get("__Host-sesion", "")}')}),
    "rechaza todo": ([ORIGEN.replace('sitio == "same-origin"', "False"), *TOKENS], TODO),
}
vistas_app = grupo.map(verificar, [armar(f"app{i}", p, TRES, a) for i, (p, a) in enumerate(MAL_APP.values())])
def sin(texto, nombre):
    return re.sub(rf"    def {nombre}\(self\):\n(?:        .*\n|\n)+?(?=    def |\Z)", "", texto)


MAL_PRUEBAS = {
    "solo el control": ((), 11),
    "sin el token correcto en los pedidos ajenos": (
        (T_GET, cambiar(T_ORIGEN, "self.ana.pedir(\"POST\", accion, desde, **datos, **ocultos)",
                        "self.ana.pedir(\"POST\", accion, desde, **datos)"), T_TOKEN), 4),
    "sin los casos sin Sec-Fetch-Site": (
        (T_GET, cambiar(cambiar(T_ORIGEN, '            "solo Origin, ajeno": {"Origin": MISMO_SITIO["Origin"]},\n', ""),
                        '            "ninguna cabecera": {},\n', ""), T_TOKEN), 2),
    "sin la del GET": ((sin(T_GET, "test_un_get_no_cambia_los_avisos"), T_ORIGEN, T_TOKEN), 1),
    "sin los avisos propios": ((sin(T_GET, "test_control_ana_cambia_sus_avisos"), T_ORIGEN, T_TOKEN), 1),
    "sin la del token": ((T_GET, T_ORIGEN), 3),
    "sin el token viejo": ((T_GET, T_ORIGEN, cambiar(T_TOKEN, '"viejo": viejos[accion], ', "")), 1),
    "que falla con el arreglo": ((cambiar(T_GET, '"avisos"), "si")', '"avisos"), "no")'), T_ORIGEN, T_TOKEN), 1),
}
vistas_pruebas = grupo.map(verificar, [armar(f"pruebas{i}", BUENA, p, TODO) for i, (p, _) in enumerate(MAL_PRUEBAS.values())])


# --- En cada navegador ---
otra = subprocess.Popen([sys.executable, "otra_pagina.py"], cwd=como_viene, stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL)
try:
    esperar("http://127.0.0.1:8019/")
    for cual in navegador.CUALES:
        if not navegador.programa(cual):
            print(f"\naviso no encuentro el programa que maneja {cual}: no lo miro")
            continue
        ventana = navegador.Navegador(cual)
        print(f"\n--- En {ventana.version}")
        try:
            mirar(ventana)
        finally:
            ventana.cerrar()
finally:
    otra.terminate()
    otra.wait(timeout=10)


# --- Qué dijo el verificador ---
codigo, texto = vista_buena.result()
print("\n--- check.sh con la solución\n" + texto)
mostrar("verificador", texto[texto.index("== Tus pruebas"):])
pedir(codigo == 0 and texto.endswith("Todo bien.\n"), "acepta la solución")

for nombre, (codigo, texto) in zip(ACEPTA, vistas_acepta):
    pedir(codigo == 0, f"acepta: {nombre}" + ("" if codigo == 0 else "\n" + texto))

for nombre, (codigo, texto) in zip(MAL_APP, vistas_app):
    parte = texto.split("== Tus pruebas")[0]
    falla = "FALLA" in parte and "se cortó" not in parte and "no se pudo usar" not in parte
    print(f"      {nombre}:", "; ".join(r[6:] for r in parte.splitlines() if r.startswith("FALLA")))
    pedir(codigo == 1 and falla, f"rechaza la aplicación: {nombre}" + ("" if codigo == 1 and falla else "\n" + texto))

for (nombre, (_, cuantas)), (codigo, texto) in zip(MAL_PRUEBAS.items(), vistas_pruebas):
    bien = codigo == 1 and texto.endswith(f"Para revisar: {cuantas}.\n") and "FALLA" not in texto.split("== Tus pruebas")[0]
    pedir(bien, f"rechaza las pruebas: {nombre}" + ("" if bien else "\n" + texto))

if problemas:
    print("\nPara corregir:")
    for problema in problemas:
        print("-", problema.splitlines()[0])
    sys.exit(1)
print("\nTodo bien.")
