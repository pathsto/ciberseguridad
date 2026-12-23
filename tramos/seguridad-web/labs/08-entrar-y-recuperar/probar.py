"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador."""
import http.cookiejar
import json
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

lab, tmp = Path(sys.argv[1]), Path(sys.argv[2])
clase = lab.parent.parent / "clases" / "08-entrar-y-recuperar"
BLOQUE = re.compile(r"^```python\n(.*?)^```$", re.M | re.S)
problemas = []


def leer(nombre, sufijo=""):
    archivo = clase / f"{nombre}{sufijo}.md"
    return archivo.read_text("utf-8") if archivo.exists() else ""


def bloque(archivo, marca):
    hallados = [b for b in BLOQUE.findall(leer(archivo)) if marca in b]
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
    return subprocess.run([sys.executable, "-X", "utf8", *args], cwd=carpeta, text=True, encoding="utf-8",
                          timeout=180, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout


def cambiar(texto, viejo, nuevo):
    assert texto.count(viejo) == 1, f"{texto.count(viejo)} veces: {viejo!r}"
    return texto.replace(viejo, nuevo)


print(sys.version, "| Flask", version("flask"), "| Werkzeug", version("werkzeug"))

# Los programas son los mismos en los dos idiomas.
for archivo in ("lectura-1", "lectura-2", "lectura-3", "practica", "solucion-practica"):
    pedir(BLOQUE.findall(leer(archivo)) == BLOQUE.findall(leer(archivo, ".en")),
          f"{archivo}: mismos programas en ES y EN")

inicial = lab / "inicial"
CUENTA = (inicial / "taller" / "cuenta.py").read_text("utf-8")
PRUEBAS = (inicial / "pruebas" / "test_cuenta.py").read_text("utf-8")
modelo = bloque("lectura-1", "class Entrar")
pedir(modelo[modelo.index("    def test_una"):] in PRUEBAS, "la prueba de la lectura 1 es la del laboratorio")
pedir(bloque("lectura-1", "Esa cuenta no existe.").replace("\n", "\n    ").strip() in CUENTA,
      "la falla de la lectura 1 es la del laboratorio")
espacio = {}
exec(bloque("lectura-2", "def espera").replace("____", "(cantidad - 3)"), espacio)
pedir([espacio["espera"](n) for n in (0, 2, 3, 4, 5, 7, 8, 50)] == [0, 0, 30, 60, 120, 480, 900, 900],
      "la espera de la lectura 2 da lo que dice su tabla")

# Las piezas de la solución.
S = "solucion-practica"
DE_NADIE = bloque(S, "CLAVE_DE_NADIE = generate")
SIN_LIMITE = [b for b in BLOQUE.findall(leer(S)) if "def entrar" in b][0]
LIMITE = bloque(S, "def espera(cantidad)")
ENTRAR = [b for b in BLOQUE.findall(leer(S)) if "def entrar" in b][1]
PEDIR = bloque(S, "def pedir_enlace():")
BUSCAR = bloque(S, "def buscar_enlace")
CAMBIAR = bloque(S, "def cambiar_clave")
PRUEBAS_LIMITE = bloque(S, "def test_mientras_ana_espera")
PRUEBAS_ENLACE = bloque(S, "def test_pedir_el_enlace")


def entre(texto, desde, hasta, nuevo):
    """Reemplaza lo que hay desde una marca hasta la que sigue, sin incluirla."""
    a = texto.index(desde)
    return texto[:a] + nuevo + (texto[texto.index(hasta, a):] if hasta else "")


def con_ingreso(texto, entrar, limite=""):
    texto = cambiar(texto, "from flask import Blueprint", bloque(S, "import secrets\n") + "\nfrom flask import Blueprint")
    texto = cambiar(texto, 'rutas = Blueprint("cuenta", __name__)\n', 'rutas = Blueprint("cuenta", __name__)\n\n' + DE_NADIE)
    return entre(texto, '@rutas.post("/ingresar")', "# --- Recuperar", (limite + "\n\n" if limite else "") + entrar + "\n\n")


def con_enlace(texto, pedir_enlace=PEDIR, buscar=BUSCAR, cambiar_clave=CAMBIAR):
    texto = cambiar(texto, "from .ingreso import ahora, cortar_sesiones, dar_sesion\n", bloque(S, "dar_sesion, huella"))
    texto = entre(texto, '@rutas.post("/recuperar")', "def buscar_enlace", pedir_enlace + "\n\n")
    texto = entre(texto, "def buscar_enlace", "def enlace_malo", buscar + "\n\n")
    return entre(texto, '@rutas.post("/restablecer")', None, cambiar_clave)


PARTE2 = con_ingreso(CUENTA, SIN_LIMITE)
PARTE3 = con_ingreso(CUENTA, ENTRAR, LIMITE)
PARTE4 = con_enlace(PARTE3)


def pruebas(limite="", enlace=""):
    texto = cambiar(PRUEBAS, "    # Parte 3: escribí acá tus pruebas del límite.\n", limite)
    return cambiar(texto, "    # Parte 4: escribí acá tus pruebas del enlace.\n", enlace)


TODAS = pruebas(PRUEBAS_LIMITE, PRUEBAS_ENLACE)


def armar(nombre, cuenta=None, prueba=None):
    carpeta = tmp / nombre
    shutil.copytree(inicial, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    if cuenta:
        (carpeta / "taller" / "cuenta.py").write_text(cuenta, "utf-8")
    if prueba:
        (carpeta / "pruebas" / "test_cuenta.py").write_text(prueba, "utf-8")
    return carpeta


def unittest(carpeta):
    salida = correr(carpeta, "-m", "unittest", "discover", "-s", "pruebas")
    return re.sub(r"^(Ran \d+ tests?) in .*$", r"\1", salida, flags=re.M)


def renglones(salida, patron=r"FAIL|ERROR|AssertionError|Ran|OK"):
    return "".join(re.findall(rf"^(?:{patron}).*\n", salida, re.M))


# Parte 1.
mostrar("explorar.py, como viene", correr(armar("explorar"), "explorar.py"))
pedir("FAILED (failures=1)" in unittest(armar("como-viene")), "de las tres pruebas que trae la práctica falla una")

# Parte 2, en tres pasos.
paso1 = cambiar(CUENTA, 'return render_template("ingresar.html", aviso="Esa cuenta no existe."), 404',
                'return render_template("ingresar.html", aviso="Esa cuenta no existe."), 401')
paso2 = cambiar(cambiar(paso1, '"ingresar.html", aviso="Esa cuenta no existe."', '"ingresar.html", aviso="El nombre o la clave no coinciden."'),
                'aviso="La clave no es correcta."', 'aviso="El nombre o la clave no coinciden."')
motivos = [renglones(unittest(armar(f"paso{i}", c)), r"AssertionError: \d|[-+] <p")
           for i, c in enumerate((CUENTA, paso1, paso2))]
mostrar("los tres motivos", "".join(motivos))
pedir("OK\n" in unittest(armar("parte2", PARTE2)), "con el ingreso igualado pasan las tres")
adentro = cambiar(PARTE2, "    cuenta = buscar_cuenta(nombre)\n    guardada = cuenta[\"clave\"] if cuenta else CLAVE_DE_NADIE",
                  "    cuenta = buscar_cuenta(nombre)\n    guardada = cuenta[\"clave\"] if cuenta else generate_password_hash(secrets.token_urlsafe())")
pedir("AssertionError: 1 != 2" in unittest(armar("adentro", adentro)), "calculada adentro solo si no hay cuenta, la prueba cuenta 1 y 2")
movida = cambiar(cambiar(PARTE2, DE_NADIE, ""), "    cuenta = buscar_cuenta(nombre)\n    guardada",
                 "    CLAVE_DE_NADIE = generate_password_hash(secrets.token_urlsafe())\n    cuenta = buscar_cuenta(nombre)\n    guardada")
movida = armar("movida", movida)
pedir("OK\n" in unittest(movida), "con la línea entera movida adentro, las tres pasan")
pedir(re.findall(r"(\d+) hash", correr(movida, "explorar.py"))[:2] == ["2", "2"], "y cuenta 2 y 2")

# Parte 3.
mostrar("antes-limite.txt", renglones(unittest(armar("antes3", PARTE2, pruebas(PRUEBAS_LIMITE)))))
pedir("Ran 7 tests\n\nOK" in unittest(armar("despues3", PARTE3, pruebas(PRUEBAS_LIMITE))), "con el límite pasan las siete")
despues = cambiar(cambiar(ENTRAR, "    # Se anota como fallo antes de calcular el hash, que es lento. Si sale bien, se borra.\n"
                          "    fallos()[nombre] = (cantidad + 1, ahora() + espera(cantidad + 1))\n", ""),
                  "    if cuenta is None or not coincide:\n",
                  "    if cuenta is None or not coincide:\n        fallos()[nombre] = (cantidad + 1, ahora() + espera(cantidad + 1))\n")
solo = cambiar(despues, "        fallos()[nombre] = (cantidad + 1", "        if cuenta:\n            fallos()[nombre] = (cantidad + 1")
mostrar("solo si la cuenta existe", renglones(unittest(armar("solo", con_ingreso(CUENTA, solo, LIMITE), pruebas(PRUEBAS_LIMITE)))))

# Parte 4.
mostrar("antes-enlace.txt", renglones(unittest(armar("antes4", PARTE3, TODAS))))
buena = armar("buena", PARTE4, TODAS)
mostrar("despues-enlace.txt", unittest(buena))
mostrar("explorar.py, con el arreglo", re.sub(r"(token=\S{6})\S+", r"\1…", re.sub(r"token=\S{6}", "token=Ab3xYz", correr(buena, "explorar.py"))))

# Parte 6.
club = {"SOCIA": None}
exec("""
import hashlib
def huella(token): return hashlib.sha256(token.encode()).hexdigest()
def hash_de(clave): return "hash de " + clave
def comprobar(guardada, clave): return guardada == hash_de(clave)
CLAVE_DE_NADIE = "hash de nadie"
SOCIA = {"clave": hash_de("la clave de irene")}
def buscar(nombre): return SOCIA if nombre == "irene" else None
""", club)
ORIGINAL = bloque("practica", "enlaces = {}")
CORREGIDO = cambiar(ORIGINAL, "def entrar(escrito, clave, ahora):\n", "def entrar(escrito, clave, ahora):\n    escrito = escrito.strip().lower()\n")
CORREGIDO = cambiar(CORREGIDO, "        del enlaces[huella(token)]\n", "")
CORREGIDO = cambiar(CORREGIDO, '    enlace["socia"]["clave"] = hash_de(nueva)\n', '    enlace["socia"]["clave"] = hash_de(nueva)\n    del enlaces[huella(token)]\n')


def jugar(programa):
    salida = ""
    casos = {"A": ["irene"] * 4, "B": ["nadie"] * 4, "C": ["irene", "Irene", "IRENE", "irene "],
             "D": ["corta", "c" * 20], "E": ["c" * 20, "d" * 20]}
    for letra, valores in casos.items():
        exec(programa, club)
        club["enlaces"][club["huella"]("token")] = {"socia": club["SOCIA"], "vence": 1800}
        codigos = [club["entrar"](v, "mala", t) if letra in "ABC" else club["cambiar_clave"]("token", v, t)
                   for t, v in enumerate(valores)]
        salida += f"{letra} -> {', '.join(map(str, codigos))}\n"
    return salida


mostrar("el club de ajedrez", jugar(ORIGINAL))
pedir(jugar(CORREGIDO) == "A -> 401, 401, 401, 429\nB -> 401, 401, 401, 429\nC -> 401, 401, 401, 429\nD -> 400, 200\nE -> 200, 400\n",
      "con los dos cambios, el club cumple la nota")


# El servidor optativo, por HTTP y solo en 127.0.0.1.
def navegar():
    carpeta = armar("servir", PARTE4)
    proceso = subprocess.Popen([sys.executable, "-u", "servir.py"], cwd=carpeta, text=True, encoding="utf-8",
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    try:
        claves, renglon = {}, proceso.stdout.readline()
        while "Running on" not in renglon and proceso.poll() is None:
            partes = renglon.split()
            if len(partes) == 2:
                claves[partes[0]] = partes[1]
            renglon = proceso.stdout.readline()
        raiz = "http://127.0.0.1:8018"
        pedir(raiz in renglon, "servir.py escucha en 127.0.0.1:8018")
        abrir = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())).open

        def mandar(ruta, datos=None):
            cuerpo = urllib.parse.urlencode(datos).encode() if datos else None
            try:
                r = abrir(urllib.request.Request(raiz + ruta, cuerpo, {"Sec-Fetch-Site": "same-origin"}), timeout=10)
            except urllib.error.HTTPError as error:
                r = error
            return r.status, r.read().decode(), r.headers

        pedir(mandar("/ingresar", {"nombre": "ana", "clave": "otra"})[0] == 401, "clave mala, 401")
        pedir(mandar("/ingresar", {"nombre": "ana", "clave": claves["ana"]})[0] == 200, "ana entra con la clave que se muestra")
        pedir(mandar("/salir", {"x": "1"})[0] == 200, "ana sale")
        pedir(mandar("/recuperar", {"nombre": "ana"})[0] == 200, "ana pide un enlace")
        texto = json.loads((carpeta / "mensajes.jsonl").read_text("utf-8").splitlines()[-1])["texto"]
        ruta = texto.partition(raiz)[2]
        codigo, pagina, cabeceras = mandar(ruta)
        pedir(codigo == 200 and "Clave nueva" in pagina and cabeceras["Referrer-Policy"] == "no-referrer",
              "la página del enlace abre y no pasa su dirección")
        pedir(mandar(ruta, {"clave": "otra clave, larga y nueva"})[0] == 200, "ana elige otra clave")
        pedir(mandar("/ingresar", {"nombre": "ana", "clave": "otra clave, larga y nueva"})[0] == 200, "y entra con ella")
    finally:
        proceso.terminate()
        proceso.wait(timeout=10)


print("\n--- servir.py")
navegar()


# El verificador.
def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], text=True, encoding="utf-8",
                       timeout=600, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


codigo, texto = verificar(buena)
print("\n--- check.sh con la solución\n" + texto)
mostrar("check.sh, desde tus pruebas", texto[texto.index("== Tus pruebas"):])
pedir(codigo == 0 and texto.endswith("Todo bien.\n"), "acepta la solución")

# El límite del verificador, sin romper nada, no hace fallar ninguna prueba.
salida = tmp / "control.json"
r = subprocess.run([sys.executable, "-I", str(lab / "comprobar.py"), "--interno", "pruebas:control", str(salida)],
                   cwd=buena, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
pedir(salida.exists() and json.loads(salida.read_text())["bien"], "el límite del verificador es el de la clase\n" + r.stdout)


def verificar_varias(carpetas):
    """Cada verificación usa su carpeta y no abre puertos: se pueden correr a la vez."""
    with ThreadPoolExecutor(4) as grupo:
        return list(grupo.map(verificar, carpetas))


# Otras maneras correctas.
HMAC = cambiar(PARTE4, "\nrutas = Blueprint", "\nLLAVE = secrets.token_bytes(32)\n\n\ndef huella(token):\n"
               "    import hmac\n    return hmac.new(LLAVE, token.encode(), 'sha256').hexdigest()\n\n\nrutas = Blueprint")
RECHAZA = cambiar(PARTE4, "    if enlace is None:\n        return enlace_malo()\n    clave =",
                  "    if enlace is None or request.form.get(\"nombre\") != enlace[\"nombre\"]:\n        return enlace_malo()\n    clave =")
CONSTANTE = cambiar(PARTE4, "{current_app.config['DIRECCION']}", "http://127.0.0.1:8018")
HEXA = cambiar(PARTE4, "secrets.token_urlsafe(32)", "secrets.token_hex(16)")
MIRA_HOST = cambiar(PARTE4, "def pedir_enlace():\n", "def pedir_enlace():\n    if request.host != \"127.0.0.1:8018\":\n        return \"no\", 400\n")
MIRA_HOST = cambiar(MIRA_HOST, "{current_app.config['DIRECCION']}", "http://{request.host}")
ANOTA_DESPUES = con_enlace(con_ingreso(CUENTA, despues, LIMITE))
GENERA = cambiar(ANOTA_DESPUES, "    guardada = cuenta[\"clave\"] if cuenta else CLAVE_DE_NADIE\n    coincide = check_password_hash(guardada, clave)\n",
                 "    if cuenta:\n        coincide = check_password_hash(cuenta[\"clave\"], clave)\n    else:\n        generate_password_hash(clave)\n        coincide = False\n")
TODAS_MIRA = cambiar(TODAS, "        self.taller.pedir_enlace(\"ana\", {\"Host\": \"otro.example\"})\n",
                     "        self.taller.pedir_enlace(\"ana\")\n        self.taller.pedir_enlace(\"ana\", {\"Host\": \"otro.example\"})\n")
ACEPTA = {
    "token con HMAC": (HMAC, TODAS), "rechazar un nombre cambiado": (RECHAZA, TODAS),
    "dirección escrita en el programa": (CONSTANTE, TODAS), "token de 16 bytes en hexadecimal": (HEXA, TODAS),
    "Host comprobado contra una lista": (MIRA_HOST, TODAS_MIRA), "anotar el fallo después": (ANOTA_DESPUES, TODAS),
    "generar un hash si no existe": (GENERA, TODAS),
}
vistas = verificar_varias([armar(f"acepta{i}", *partes) for i, partes in enumerate(ACEPTA.values())])
for nombre, (codigo, texto) in zip(ACEPTA, vistas):
    pedir(codigo == 0, f"acepta: {nombre}" + ("" if codigo == 0 else "\n" + texto))


def en(viejo, nuevo):
    return cambiar(PARTE4, viejo, nuevo)


MAL_APP = {
    "como viene": CUENTA,
    "solo el ingreso igualado": PARTE2,
    "sin la recuperación": PARTE3,
    "clave de nadie más barata": en("generate_password_hash(secrets.token_urlsafe())", "generate_password_hash(secrets.token_urlsafe(), \"scrypt:1024:8:1\")"),
    "clave de nadie con otro método": en("generate_password_hash(secrets.token_urlsafe())", "generate_password_hash(secrets.token_urlsafe(), \"pbkdf2\")"),
    "otro texto si no existe": en("aviso=\"El nombre o la clave no coinciden.\"", "aviso=\"El nombre o la clave no coinciden\" + (\".\" if cuenta else \"\")"),
    "límite solo a las que existen": con_enlace(con_ingreso(CUENTA, solo, LIMITE)),
    "bloqueo para siempre": en("return min(30 * 2 ** (cantidad - 3), 15 * 60)", "return 10 ** 12"),
    "sin tope": en("return min(30 * 2 ** (cantidad - 3), 15 * 60)", "return 30 * 2 ** (cantidad - 3)"),
    "espera fija": en("return min(30 * 2 ** (cantidad - 3), 15 * 60)", "return 30"),
    "espera desde el cuarto": en("    if cantidad < 3:", "    if cantidad < 4:"),
    "la buena entra durante la espera": en("    if ahora() < hasta:\n", "    c = buscar_cuenta(nombre)\n    if ahora() < hasta and not (c and check_password_hash(c[\"clave\"], clave)):\n"),
    "insistir alarga": en("    if ahora() < hasta:\n", "    if ahora() < hasta:\n        fallos()[nombre] = (cantidad + 1, ahora() + espera(cantidad + 1))\n"),
    "un límite para todas": PARTE4.replace("fallos().get(nombre", "fallos().get(\"todas\"").replace("fallos()[nombre]", "fallos()[\"todas\"]").replace("fallos().pop(nombre", "fallos().pop(\"todas\"").replace("fallos().pop(enlace[\"nombre\"]", "fallos().pop(\"todas\""),
    "no vuelve a cero": en("    fallos().pop(nombre, None)\n", "    fallos()[nombre] = (cantidad, hasta)\n"),
    "recuperar delata": en("aviso=\"Si esa cuenta existe, le mandamos un enlace.\")", "aviso=\"Si esa cuenta existe, le mandamos un enlace.\"), (200 if cuenta else 202)"),
    "mensaje a cualquiera": en("    return render_template(\"recuperar.html\", aviso=\"Si esa", "    else:\n        escribir(\"nadie@correo.example\", \"Alguien pidió un enlace.\")\n    return render_template(\"recuperar.html\", aviso=\"Si esa"),
    "dirección del pedido": en("{current_app.config['DIRECCION']}", "http://{request.host}"),
    "dirección de X-Forwarded-Host": en("{current_app.config['DIRECCION']}", "http://{request.headers.get('X-Forwarded-Host', '127.0.0.1:8018')}"),
    "token con la hora": en("secrets.token_urlsafe(32)", "huella(str(ahora()) + cuenta[\"nombre\"])"),
    "token con random": en("secrets.token_urlsafe(32)", "'%032x' % __import__(\"random\").getrandbits(128)"),
    "token corto": en("secrets.token_urlsafe(32)", "f\"{secrets.randbelow(10 ** 6):06d}\""),
    "token a la vista": PARTE4.replace("huella(token)", "token"),
    "enlace que no se gasta": en("    gastado = con.execute(\"DELETE FROM restablecimientos WHERE huella = ?\", (enlace[\"huella\"],))\n    if gastado.rowcount != 1:\n        return enlace_malo()\n    con.execute(\"DELETE FROM restablecimientos WHERE cuenta_id = ?\", (enlace[\"cuenta_id\"],))\n", ""),
    "los otros enlaces siguen": en("    con.execute(\"DELETE FROM restablecimientos WHERE cuenta_id = ?\", (enlace[\"cuenta_id\"],))\n", ""),
    "borra los enlaces de todas": en("    con.execute(\"DELETE FROM restablecimientos WHERE cuenta_id = ?\", (enlace[\"cuenta_id\"],))\n", "    con.execute(\"DELETE FROM restablecimientos\")\n"),
    "vencimiento solo al abrir": con_enlace(PARTE3, buscar=cambiar(BUSCAR, "vence > ?", "vence > ?").replace("(huella(token), ahora())", "(huella(token), ahora() if request.method == \"GET\" else 0)")),
    "vence a los 28 minutos": en("ahora() + 30 * 60", "ahora() + 28 * 60"),
    "la cuenta del formulario": en("(nueva, enlace[\"cuenta_id\"])", "(nueva, buscar_cuenta(request.form.get(\"nombre\", \"\"))[\"id\"])"),
    "la clave corta gasta el enlace": en("    if not 15 <= len(clave) <= 200:\n", "    if not 15 <= len(clave) <= 200:\n        abierta().execute(\"DELETE FROM restablecimientos WHERE huella = ?\", (enlace[\"huella\"],))\n        abierta().commit()\n"),
    "abrir la página gasta el enlace": en("    return render_template(\"restablecer.html\", enlace=enlace, aviso=None)", "    abierta().execute(\"DELETE FROM restablecimientos\")\n    abierta().commit()\n    return render_template(\"restablecer.html\", enlace=enlace, aviso=None)"),
    "no corta las sesiones": en("    cortar_sesiones(enlace[\"cuenta_id\"])\n", ""),
    "no borra la espera": en("    fallos().pop(enlace[\"nombre\"], None)\n", ""),
}
vistas = verificar_varias([armar(f"app{i}", cuenta, TODAS) for i, cuenta in enumerate(MAL_APP.values())])
for nombre, (codigo, texto) in zip(MAL_APP, vistas):
    fallas = [r for r in texto.split("== Tus pruebas")[0].splitlines() if r.startswith("FALLA")]
    pedir(codigo == 1 and fallas and "se cortó" not in texto, f"rechaza la aplicación: {nombre} ({'; '.join(f[6:] for f in fallas[:3])})"
          + ("" if codigo == 1 and fallas and "se cortó" not in texto else "\n" + texto))


def quitar(prueba, nombre):
    nueva = re.sub(rf"    def {nombre}\(self\):\n(?:        .*\n|\n)+?(?=    def |\n*class |\n*if __name__)", "", prueba)
    assert nueva != prueba, nombre
    return nueva


# Qué cambios deja pasar cada juego de pruebas incompleto.
MAL_PRUEBAS = {
    "las que trae la práctica": (pruebas(), 13),
    "sin las del límite": (pruebas("", PRUEBAS_ENLACE), 6),
    "sin las del enlace": (pruebas(PRUEBAS_LIMITE), 7),
    "sin la comparación del ingreso": (quitar(quitar(TODAS, "test_una_clave_equivocada_se_ve_igual_exista_o_no_la_cuenta"), "test_despues_de_varios_fallos_se_sigue_viendo_igual"), 3),
    "sin la comparación después de varios fallos": (quitar(TODAS, "test_despues_de_varios_fallos_se_sigue_viendo_igual"), 1),
    "sin la espera que crece": (quitar(TODAS, "test_la_espera_crece_y_se_termina"), 2),
    "sin la de bruno que entra": (quitar(TODAS, "test_mientras_ana_espera_bruno_entra"), 1),
    "sin la comparación al pedir": (quitar(TODAS, "test_pedir_el_enlace_se_ve_igual_y_solo_escribe_a_ana"), 2),
    "sin la de la dirección": (quitar(TODAS, "test_la_direccion_no_sale_de_la_cabecera_host"), 1),
    "sin la del token a la vista": (quitar(TODAS, "test_el_token_no_esta_a_la_vista_en_la_base"), 1),
    "sin la del enlace usado": (quitar(TODAS, "test_un_enlace_usado_no_cambia_la_clave"), 1),
    "sin la del vencido": (quitar(TODAS, "test_un_enlace_vencido_no_cambia_la_clave"), 1),
    "sin la de otra cuenta": (quitar(TODAS, "test_el_enlace_de_ana_no_cambia_la_clave_de_bruno"), 1),
    "una que falla con el arreglo": (cambiar(TODAS, "avanzar(31 * 60)", "avanzar(1)"), 1),
    "archivo con un error": ("import nada_que_exista\n", 1),
}
vistas = verificar_varias([armar(f"pruebas{i}", PARTE4, prueba) for i, (prueba, _) in enumerate(MAL_PRUEBAS.values())])
for (nombre, (_, cuantas)), (codigo, texto) in zip(MAL_PRUEBAS.items(), vistas):
    bien = codigo == 1 and "FALLA" not in texto.split("== Tus pruebas")[0]
    bien = bien and texto.endswith(f"Para revisar: {cuantas}.\n")
    pedir(bien, f"rechaza las pruebas: {nombre}" + ("" if bien else "\n" + texto))

if problemas:
    print("\nPara corregir:")
    for problema in problemas:
        print("-", problema.splitlines()[0])
    sys.exit(1)
print("\nTodo bien.")
