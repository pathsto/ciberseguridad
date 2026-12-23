"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador."""
import http.cookiejar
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
clase = lab.parent.parent / "clases" / "09-la-sesion"
IDIOMAS = ("", ".en")
BLOQUE = re.compile(r"^ *```python\n(.*?)^ *```$", re.M | re.S)
problemas = []


def leer(nombre, sufijo=""):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def bloque(archivo, marca):
    hallados = [b for b in BLOQUE.findall(leer(archivo)) if marca in b]
    assert len(hallados) == 1, f"{archivo}: {len(hallados)} bloques con {marca!r}"
    return hallados[0]


def pedir(condicion, texto):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)


def mostrar(titulo, salida, archivo="solucion-practica"):
    print(f"\n--- {titulo}\n{salida}", end="", flush=True)
    for sufijo in IDIOMAS:
        if f"```text\n{salida}```" not in leer(archivo, sufijo):
            problemas.append(f"{archivo}{sufijo}.md no trae la salida de «{titulo}»")


def correr(carpeta, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", *args], cwd=carpeta, text=True,
                       encoding="utf-8", timeout=180, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.stdout


def cambiar(texto, viejo, nuevo):
    assert texto.count(viejo) == 1, f"{texto.count(viejo)} veces: {viejo!r}"
    return texto.replace(viejo, nuevo)


print(sys.version, "| Flask", version("flask"), "| Werkzeug", version("werkzeug"))

# Los programas son los mismos en los dos idiomas.
for archivo in ("lectura-1", "lectura-2", "lectura-3", "practica", "solucion-practica"):
    for sufijo in IDIOMAS:
        pedir(BLOQUE.findall(leer(archivo)) == BLOQUE.findall(leer(archivo, sufijo)),
              f"{archivo}{sufijo}: mismos programas que en español")

# Las piezas: lo que trae la práctica y lo que publica la solución.
inicial = lab / "inicial"
TABLA = (inicial / "taller" / "sesion_tabla.py").read_text("utf-8")
INGRESO = (inicial / "taller" / "ingreso.py").read_text("utf-8")
CONFIG = (inicial / "taller" / "__init__.py").read_text("utf-8")
PRUEBAS = (inicial / "pruebas" / "test_sesion.py").read_text("utf-8")
P_ENTRAR = bloque("solucion-practica", "def test_al_entrar")
P_VENCER = bloque("solucion-practica", "def test_vence_si")
P_CORTAR = bloque("solucion-practica", "def test_al_salir")
P_COOKIE = bloque("solucion-practica", "def test_la_cookie_de_produccion")
A_ENTRAR = bloque("solucion-practica", "def entrar(")
A_LEER = bloque("solucion-practica", "AND usada >= ? AND creada >= ?")
A_CORTAR = bloque("solucion-practica", "def salir(")
A_COOKIE = bloque("solucion-practica", "def escribir_cookie(")
A_CONFIG = bloque("solucion-practica", "COOKIE_NOMBRE=\"__Host-sesion\"")


def con_funciones(texto, codigo):
    """Reemplaza en texto cada función de primer nivel que trae codigo."""
    for cuerpo, nombre in re.findall(r"^(def (\w+)\(.*?)(?=^def |\Z)", codigo, re.M | re.S):
        patron = re.compile(rf"^def {nombre}\(.*?(?=^def |\Z)", re.M | re.S)
        assert len(patron.findall(texto)) == 1, nombre
        texto = patron.sub(lambda _: cuerpo.rstrip() + "\n\n\n", texto)
    return texto.rstrip() + "\n"


def con_consulta(texto, consulta):
    return cambiar(texto, '    fila = con.execute("SELECT * FROM sesiones WHERE huella = ?", (huella(valor),)).fetchone()\n',
                   consulta)


CONFIG_FINAL = cambiar(CONFIG, '        COOKIE_NOMBRE="sesion",\n        COOKIE_SEGURA=False,\n', A_CONFIG)
CON_TABLA = cambiar(INGRESO, "import sesion_firmada as sesion", "import sesion_tabla as sesion")
paso3 = con_funciones(TABLA, A_ENTRAR)
paso4 = con_consulta(paso3, A_LEER)
paso5 = con_funciones(paso4, A_CORTAR)
FINAL = con_funciones(paso5, A_COOKIE)


def pruebas(*partes):
    return cambiar(PRUEBAS, "    # Escribí acá tus pruebas.\n", "\n".join(partes))


TODAS = pruebas(P_ENTRAR, P_VENCER, P_CORTAR, P_COOKIE)


def armar(nombre, tabla=TABLA, prueba=PRUEBAS, config=CONFIG, ingreso=CON_TABLA):
    carpeta = tmp / nombre
    shutil.copytree(inicial, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    for ruta, texto in (("taller/sesion_tabla.py", tabla), ("pruebas/test_sesion.py", prueba),
                        ("taller/__init__.py", config), ("taller/ingreso.py", ingreso)):
        (carpeta / ruta).write_text(texto, "utf-8")
    return carpeta


def unittest(carpeta):
    salida = correr(carpeta, "-m", "unittest", "discover", "-s", "pruebas")
    return re.sub(r"^(Ran \d+ tests?) in .*$", r"\1", salida, flags=re.M)


def renglones(salida):
    return "".join(re.findall(r"^(?:FAIL|ERROR|AssertionError|Ran|OK).*\n", salida, re.M))


# Partes 1 y 2.
firmada = armar("firmada", ingreso=INGRESO)
mostrar("ver_cookie.py", correr(firmada, "ver_cookie.py"))
mostrar("momentos.py, con la cookie firmada", correr(firmada, "momentos.py"))
pedir(unittest(firmada).rstrip().endswith("OK"), "los controles pasan con la cookie firmada")
tabla = armar("tabla")
mostrar("momentos.py, con la tabla", correr(tabla, "momentos.py"))
pedir(unittest(tabla).rstrip().endswith("OK"), "los controles pasan con la tabla como viene")

# La cookie de Flask: 31 días por defecto, y no a los 30.
MES = """
from unittest.mock import patch
from apoyo import HORA, Taller
taller = Taller()
with patch("time.time", taller.reloj):
    copia = taller.navegador("ana").copiar()
    for dias in (30, 2):
        taller.reloj.adelantar(dias * 24 * HORA)
        print(copia.adentro())
"""
pedir(correr(firmada, "-c", MES) == "True\nFalse\n", "la cookie firmada entra a los 30 días y no a los 32")

# Partes 3 a 6: cada una en rojo, con lo que se arregló hasta ahí.
for parte, tabla_hasta, partes in (
        (3, TABLA, (P_ENTRAR,)), (4, paso3, (P_ENTRAR, P_VENCER)),
        (5, paso4, (P_ENTRAR, P_VENCER, P_CORTAR)), (6, paso5, (P_ENTRAR, P_VENCER, P_CORTAR, P_COOKIE))):
    mostrar(f"antes.txt, parte {parte}", renglones(unittest(armar(f"rojo{parte}", tabla_hasta, pruebas(*partes)))))
buena = armar("buena", FINAL, TODAS, CONFIG_FINAL)
mostrar("despues.txt", unittest(buena))
mostrar("momentos.py, con las reglas", correr(buena, "momentos.py"))
sin_total = cambiar(cambiar(FINAL, " AND creada >= ?", ""), "ahora - SIN_USO, ahora - TOTAL", "ahora - SIN_USO")
mostrar("sin el tiempo total", renglones(unittest(armar("rota", sin_total, TODAS, CONFIG_FINAL))))

# Parte 7.
estudio = {}
exec(bloque("practica", "def vigente"), estudio)
HORA = 3600
filas = {"A": (9, 11 + 50 / 60), "B": (-0.5, 11 + 40 / 60), "C": (10, 10 + 5 / 60), "D": (-4, -3)}
filas = {n: {"creada": c * HORA, "usada": u * HORA} for n, (c, u) in filas.items()}
bien = {n: 12 * HORA - f["usada"] <= HORA and 12 * HORA - f["creada"] <= 12 * HORA for n, f in filas.items()}
pedir([n for n, f in filas.items() if estudio["vigente"](f, 12 * HORA)] == ["A", "B", "C"], "estudio: entran A, B y C")
pedir([n for n in filas if bien[n]] == ["A"], "estudio: tendría que entrar solo A")
pedir(not estudio["vigente"]({"creada": 0, "usada": 0}, 13 * HORA), "estudio: su prueba pasa")
pedir(estudio["vigente"]({"creada": 0, "usada": 0}, 2 * HORA)
      and estudio["vigente"]({"creada": 0, "usada": 13 * HORA}, 13 * HORA), "estudio: las otras dos lo notan")

# Lectura 2: el ejemplo, con el hueco completo.
prestamos = {}
exec(bloque("lectura-2", "def vigente").replace("____", 'ahora - fila["creada"] <= TOTAL'), prestamos)
pedir([prestamos["vigente"]({"creada": c, "usada": u}, 10_000) for c, u in
       ((9_000, 9_900), (9_000, 9_000), (0, 9_900))] == [True, False, False], "lectura 2: vigente")


# El servidor optativo, por HTTP y solo en 127.0.0.1.
def navegar():
    proceso = subprocess.Popen([sys.executable, "-u", "servir.py"], cwd=armar("servir", FINAL, TODAS, CONFIG_FINAL),
                               text=True, encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    try:
        claves, renglon = {}, proceso.stdout.readline()
        while "Running on" not in renglon and proceso.poll() is None:
            partes = renglon.split()
            if len(partes) == 2:
                claves[partes[0]] = partes[1]
            renglon = proceso.stdout.readline()
        raiz = "http://127.0.0.1:8018"
        pedir(raiz in renglon, "servir.py escucha en 127.0.0.1:8018")
        frasco = http.cookiejar.CookieJar()
        abrir = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(frasco)).open

        def mandar(ruta, datos=None, **cabeceras):
            cuerpo = None if datos is None else urllib.parse.urlencode(datos).encode()
            try:
                r = abrir(urllib.request.Request(raiz + ruta, cuerpo, cabeceras), timeout=10)
            except urllib.error.HTTPError as error:
                r = error
            return r.status, r.read().decode()

        datos = {"nombre": "ana", "clave": claves["ana"]}
        pedir(mandar("/ingresar", datos)[0] == 403, "sin Origin, 403")
        pedir(mandar("/ingresar", {**datos, "clave": "otra"}, Origin=raiz)[0] == 401, "contraseña mala, 401")
        codigo, texto = mandar("/ingresar", datos, Origin=raiz)
        pedir(codigo == 200 and "Vidrio partido" in texto, "Ana entra y ve su reparación")
        pedir([c.name for c in frasco] == ["sesion"], "con la cookie de la configuración local")
        pedir(mandar("/reparaciones/2")[0] == 404, "no ve la de Bruno")
        pedir("Ingresar" in mandar("/salir", {}, Origin=raiz)[1] and not list(frasco), "sale y la cookie se borra")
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


def verificar_varias(carpetas):
    """Cada verificación usa su carpeta y no abre puertos: se pueden correr a la vez."""
    with ThreadPoolExecutor(3) as grupo:
        return list(grupo.map(verificar, carpetas))


codigo, texto = verificar(buena)
print("\n--- check.sh con la solución\n" + texto)
mostrar("check.sh, desde tus pruebas", texto[texto.index("== Tus pruebas"):])
pedir(codigo == 0, "acepta la solución")

EN_EL_LUGAR = '''def entrar(cuenta_id):
    if g.sesion is None:
        return crear(cuenta_id)
    valor = secrets.token_urlsafe(32)
    con = abierta()
    con.execute("UPDATE sesiones SET huella = ?, cuenta_id = ?, creada = ? WHERE huella = ?",
                (huella(valor), cuenta_id, current_app.config["AHORA"](), g.sesion["huella"]))
    con.commit()
    g.identificador_nuevo = valor


def cambio_de_clave(cuenta_id):
    abierta().execute("DELETE FROM sesiones WHERE cuenta_id = ? AND huella <> ?",
                      (cuenta_id, g.sesion["huella"]))
    entrar(cuenta_id)
'''
SIN_CREADA = cambiar(cambiar(EN_EL_LUGAR, ", creada = ?", ""), 'current_app.config["AHORA"](), ', "")
CONSERVA_CREADA = '''def cambio_de_clave(cuenta_id):
    con = abierta()
    con.execute("DELETE FROM sesiones WHERE cuenta_id = ?", (cuenta_id,))
    crear(cuenta_id)
    con.execute("UPDATE sesiones SET creada = ? WHERE huella = ?",
                (g.sesion["creada"], huella(g.identificador_nuevo)))
    con.commit()
'''
A_MANO = '''    fila = con.execute("SELECT * FROM sesiones WHERE huella = ?", (huella(valor),)).fetchone()
    if fila is not None and (ahora - fila["usada"] >= SIN_USO or ahora - fila["creada"] >= TOTAL):
        con.execute("DELETE FROM sesiones WHERE huella = ?", (fila["huella"],))
        con.commit()
        return None
'''
CON_LA_COOKIE = '''def salir():
    con = abierta()
    con.execute("DELETE FROM sesiones WHERE huella = ?",
                (huella(request.cookies.get(current_app.config["COOKIE_NOMBRE"], "")),))
    con.commit()
    g.borrar_cookie = True
'''
ACEPTA = {
    "cambia la huella de la misma fila": (con_funciones(FINAL, EN_EL_LUGAR), TODAS, CONFIG_FINAL),
    "al cambiar la contraseña conserva la hora de ingreso": (con_funciones(FINAL, CONSERVA_CREADA), TODAS, CONFIG_FINAL),
    "vence con un if y borra la fila": (con_funciones(con_consulta(paso3, A_MANO), A_CORTAR + "\n\n" + A_COOKIE),
                                       TODAS, CONFIG_FINAL),
    "sale con la huella de la cookie": (con_funciones(FINAL, CON_LA_COOKIE), TODAS, CONFIG_FINAL),
    "SameSite=Strict": (cambiar(FINAL, '"Lax"', '"Strict"'), cambiar(TODAS, "SameSite=Lax", "SameSite=Strict"), CONFIG_FINAL),
    "otro nombre con __Host-": (FINAL, TODAS, cambiar(CONFIG_FINAL, "__Host-sesion", "__Host-taller")),
}
vistas = verificar_varias([armar(f"acepta{i}", *partes) for i, partes in enumerate(ACEPTA.values())])
for nombre, (codigo, texto) in zip(ACEPTA, vistas):
    pedir(codigo == 0, f"acepta: {nombre}" + ("" if codigo == 0 else "\n" + texto))

BORRA_TODAS = '"DELETE FROM sesiones WHERE cuenta_id = ?", (cuenta_id,)'
UNA = '''        con.execute("DELETE FROM sesiones WHERE huella = ?", (g.sesion["huella"],))\n'''
SIN_LA_HORA = "misma fila, sin poner la hora del ingreso"
MAL_APP = {
    "la tabla como viene": (TABLA, CONFIG),
    "no cambia el identificador al entrar": (con_funciones(FINAL, TABLA[TABLA.index("def entrar("):TABLA.index("def salir(")]), CONFIG_FINAL),
    "crea una nueva y deja viva la vieja, con la cuenta": (con_funciones(FINAL, '''def entrar(cuenta_id):
    if g.sesion is not None:
        abierta().execute("UPDATE sesiones SET cuenta_id = ? WHERE huella = ?", (cuenta_id, g.sesion["huella"]))
    crear(cuenta_id)
'''), CONFIG_FINAL),
    "crea una nueva y no toca la vieja": (con_funciones(FINAL, "def entrar(cuenta_id):\n    crear(cuenta_id)\n"), CONFIG_FINAL),
    SIN_LA_HORA: (con_funciones(FINAL, SIN_CREADA), CONFIG_FINAL),
    "sin tiempo total": (sin_total, CONFIG_FINAL),
    "sin falta de uso": (cambiar(cambiar(FINAL, " AND usada >= ?", ""), "ahora - SIN_USO, ahora - TOTAL", "ahora - TOTAL"), CONFIG_FINAL),
    "or en lugar de and": (cambiar(FINAL, "AND usada >= ? AND creada >= ?", "AND (usada >= ? OR creada >= ?)"), CONFIG_FINAL),
    "falta de uso desde que entró": (cambiar(FINAL, "AND usada >= ?", "AND creada >= ?"), CONFIG_FINAL),
    "salir solo borra la cookie": (con_funciones(FINAL, "def salir():\n    g.borrar_cookie = True\n"), CONFIG_FINAL),
    "salir vacía la tabla": (cambiar(FINAL, UNA, '        con.execute("DELETE FROM sesiones")\n'), CONFIG_FINAL),
    "la clave deja la propia": (con_funciones(FINAL, '''def cambio_de_clave(cuenta_id):
    abierta().execute("DELETE FROM sesiones WHERE cuenta_id = ? AND huella <> ?", (cuenta_id, g.sesion["huella"]))
'''), CONFIG_FINAL),
    "la clave borra las de todos": (cambiar(FINAL, BORRA_TODAS, '"DELETE FROM sesiones"'), CONFIG_FINAL),
    "la clave deja afuera a quien la cambió": (cambiar(FINAL, f"    abierta().execute({BORRA_TODAS})\n    crear(cuenta_id)\n",
                                                f"    abierta().execute({BORRA_TODAS})\n"), CONFIG_FINAL),
    "sin HttpOnly": (cambiar(FINAL, '"httponly": True', '"httponly": False'), CONFIG_FINAL),
    "borra la cookie sin atributos": (cambiar(FINAL, "delete_cookie(nombre, **atributos)", "delete_cookie(nombre)"), CONFIG_FINAL),
    "Secure también en la local": (cambiar(FINAL, 'current_app.config["COOKIE_SEGURA"]', "True"), CONFIG_FINAL),
    "producción sin Secure": (FINAL, cambiar(CONFIG_FINAL, "COOKIE_SEGURA=True", "COOKIE_SEGURA=False")),
    "guarda el identificador": (cambiar(FINAL, "return hashlib.sha256(valor.encode()).hexdigest()", "return valor"), CONFIG_FINAL),
}
vistas = verificar_varias([armar(f"app{i}", tabla, TODAS, config) for i, (tabla, config) in enumerate(MAL_APP.values())])
for nombre, (codigo, texto) in zip(MAL_APP, vistas):
    aplicacion = texto.split("== Tus pruebas")[0]
    print("     ", *re.findall(r"^FALLA.*", aplicacion, re.M), sep="\n      ")
    pedir(codigo == 1 and "FALLA" in aplicacion and "se cortó" not in aplicacion, f"rechaza la aplicación: {nombre}")
    if nombre == SIN_LA_HORA:
        pedir(re.findall(r"^FALLA +(.*)", aplicacion, re.M)
              == ["las 8 horas se cuentan desde que entró, no desde la visita sin cuenta"], "y falla solo por eso")


def quitar(nombre):
    return re.sub(rf"    def {nombre}\(self\):\n(?:        .*\n|\n)+?(?=    def |\n*if __name__)", "", TODAS)


MAL_PRUEBAS = {
    "solo los controles": (PRUEBAS, 13),
    "sin la de entrar": (quitar("test_al_entrar_la_cookie_de_antes_deja_de_servir"), 1),
    "sin la de falta de uso": (quitar("test_vence_si_pasan_mas_de_treinta_minutos_sin_uso"), 1),
    "sin la del total": (quitar("test_vence_a_las_ocho_horas_aunque_se_use"), 1),
    "total de golpe": (cambiar(TODAS, "        for _ in range(23):\n            self.taller.reloj.adelantar(20 * MINUTO)\n"
                                      "            self.assertTrue(ana.adentro())\n", "        self.taller.reloj.adelantar(8 * HORA)\n"), 1),
    "sin la de salir": (quitar("test_al_salir_termina_esa_sesion_y_ninguna_otra"), 2),
    "sin la de la contraseña": (quitar("test_al_cambiar_la_clave_termina_todo_lo_anterior"), 3),
    "sin la de producción": (quitar("test_la_cookie_de_produccion_lleva_sus_atributos"), 3),
    "una que falla con el arreglo": (cambiar(TODAS, "        self.assertFalse(telefono.adentro())\n", "        self.assertTrue(telefono.adentro())\n"), 1),
    "un archivo con un error": ("import nada_que_exista\n", 1),
}
vistas = verificar_varias([armar(f"pruebas{i}", FINAL, prueba, CONFIG_FINAL)
                          for i, (prueba, _) in enumerate(MAL_PRUEBAS.values())])
for (nombre, (_, cuantas)), (codigo, texto) in zip(MAL_PRUEBAS.items(), vistas):
    bien = codigo == 1 and texto.endswith(f"Para revisar: {cuantas}.\n") and "FALLA" not in texto.split("== Tus pruebas")[0]
    pedir(bien, f"rechaza las pruebas: {nombre}" + ("" if bien else "\n" + texto))

if problemas:
    print("\nPara corregir:")
    for problema in problemas:
        print("-", problema.splitlines()[0])
    sys.exit(1)
print("\nTodo bien.")
