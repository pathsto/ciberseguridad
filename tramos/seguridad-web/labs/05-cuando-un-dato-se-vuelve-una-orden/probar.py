"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador.

Sin Flask (con el argumento «parcial») corre solo lo que no lo necesita.
"""
import http.cookiejar
import io
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

lab, tmp = Path(sys.argv[1]), Path(sys.argv[2])
PARCIAL = sys.argv[3:] == ["parcial"]
clase = lab.parent.parent / "clases" / "05-cuando-un-dato-se-vuelve-una-orden"
inicial = lab / "inicial"
BLOQUE = re.compile(r"^```python\n(.*?)^```$", re.M | re.S)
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
    print(f"\n--- {titulo}\n{salida}--- fin", flush=True)
    for sufijo in ("", ".en"):
        if f"```text\n{salida}```" not in leer(archivo, sufijo):
            problemas.append(f"{archivo}{sufijo}.md no trae la salida de «{titulo}»")


def correr(carpeta, *args):
    return subprocess.run([sys.executable, "-X", "utf8", *args], cwd=carpeta, text=True, encoding="utf-8",
                          timeout=120, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout


def cambiar(texto, viejo, nuevo):
    assert texto.count(viejo) == 1, f"{texto.count(viejo)} veces: {viejo!r}"
    return texto.replace(viejo, nuevo)


print(sys.version, "| SQLite", sqlite3.sqlite_version, "" if PARCIAL else "| Flask " + version("flask"))

for archivo in ("lectura-1", "lectura-2", "lectura-3", "practica", "solucion-practica"):
    pedir(BLOQUE.findall(leer(archivo)) == BLOQUE.findall(leer(archivo, ".en")),
          f"{archivo}: mismos programas en ES y EN")

# Las piezas de la solución.
CONSULTAS = (inicial / "taller" / "consultas.py").read_text("utf-8")
ETIQUETAS = (inicial / "taller" / "etiquetas.py").read_text("utf-8")
EXPLORAR = (inicial / "explorar.py").read_text("utf-8")
PRUEBAS = (inicial / "pruebas" / "test_inyeccion.py").read_text("utf-8")
P_CONSULTAS = bloque("solucion-practica", "def test_se_ordena_por_costo")
P_PROGRAMA = bloque("solucion-practica", "def test_el_titulo_no_ejecuta_nada")
LISTAS = bloque("solucion-practica", "ORDENES = {")
FUNCIONES = bloque("solucion-practica", "def filtrar_con_agente")
IMPRIMIR = bloque("solucion-practica", "def imprimir")


def funcion(texto, nombre):
    return re.search(rf"^def {nombre}\(.*?(?=^def |\Z)", texto, re.M | re.S)[0].rstrip() + "\n"


def con_funciones(base, nuevas):
    for nombre in re.findall(r"^def (\w+)", nuevas, re.M):
        base = cambiar(base, funcion(base, nombre), funcion(nuevas, nombre))
    return base


BUENAS = cambiar(con_funciones(CONSULTAS, FUNCIONES), "\n\ndef buscar(", "\n" + LISTAS + "\n\ndef buscar(")
ETIQ_BUENA = con_funciones(ETIQUETAS, IMPRIMIR)
ETIQ_SIN_GUION = cambiar(ETIQ_BUENA, '"--", titulo]', "titulo]")


def pruebas(*partes):
    return cambiar(PRUEBAS, "    # Escribí acá tus siete pruebas.\n", "\n".join(partes))


TODAS = pruebas(P_CONSULTAS, P_PROGRAMA)
bloques = [bloque("solucion-practica", m) for m in ("BUSQUEDAS = [", "PROPUESTAS = [", "TITULOS = [")]
LISTAS_EXPLORAR = dict(re.findall(r"^([A-Z]+ = \[)\n(.*?)^\]\n", "".join(bloques), re.M | re.S))


def explorar(*nombres):
    """explorar.py con las listas de la solución que se piden, y las demás vacías."""
    def reemplazo(m):
        return m[1] + "\n" + (LISTAS_EXPLORAR[m[1]] if m[1].split()[0] in nombres else "") + "]\n"
    return re.sub(r"^([A-Z]+ = \[)\n(.*?)^\]\n", reemplazo, EXPLORAR, flags=re.M | re.S)


def armar(nombre, consultas=CONSULTAS, etiquetas=ETIQUETAS, prueba=PRUEBAS, explora=EXPLORAR):
    carpeta = tmp / nombre
    shutil.copytree(inicial, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    for ruta, texto in (("taller/consultas.py", consultas), ("taller/etiquetas.py", etiquetas),
                        ("pruebas/test_inyeccion.py", prueba), ("explorar.py", explora)):
        (carpeta / ruta).write_text(texto, "utf-8")
    return carpeta


def secciones(salida, *nombres):
    partes = re.split(r"(?m)^(?=== )", salida)
    return "".join(p for p in partes if p.partition("\n")[0][3:] in nombres)


# explorar.py, antes y después. No necesita Flask.
print("\n--- explorar.py, como viene\n" + correr(armar("viene"), "explorar.py"))
CON = ("BUSQUEDAS", "ORDENES", "FILTROS", "PROPUESTAS", "TITULOS")
antes = correr(armar("explorar-antes", explora=explorar(*CON)), "explorar.py")
despues = correr(armar("explorar-despues", BUENAS, ETIQ_BUENA, explora=explorar(*CON)), "explorar.py")
mostrar("consultas, antes", secciones(antes, "búsqueda", "orden", "filtro guardado"))
mostrar("agente, antes", secciones(antes, "filtro del agente"))
mostrar("consultas, después", secciones(despues, "búsqueda", "orden", "filtro guardado", "filtro del agente"))
mostrar("etiquetas, antes", secciones(antes, "etiqueta"))
mostrar("etiquetas, después", secciones(despues, "etiqueta"))

# Lo que se afirma alrededor.
sin_int = cambiar(BUENAS, "        valor = int(valor)  # si no es un número entero, lanza ValueError\n", "        pass\n")
suelto = correr(armar("sin-int", sin_int, explora=explorar("PROPUESTAS")), "explorar.py")
pedir("valores: (1, \"0' OR '1'='1\")\n   filas:   [1, 3, 5]" in suelto, "sin int vuelven las tres de Ana")
marcador = cambiar(cambiar(BUENAS, "titulo LIKE ? ORDER", "titulo LIKE '%?%' ORDER"),
                   '"%" + filtro["texto"] + "%"', 'filtro["texto"]')
pedir("ProgrammingError" in correr(armar("marcador", marcador, explora=explorar("FILTROS")), "explorar.py"),
      "LIKE '%?%' da un error")
orden_parametro = cambiar(BUENAS, '" ORDER BY " + ORDENES[orden], (cuenta_id,)', '" ORDER BY ?", (cuenta_id, orden)')
pedir("filas:   [1, 3, 5]" in correr(armar("orden-parametro", orden_parametro, explora=explorar("ORDENES")), "explorar.py"),
      "ORDER BY ? no ordena")
campo_parametro = cambiar(BUENAS, 'f" AND {CAMPOS[propuesta[\'campo\']]} {OPERADORES[propuesta[\'operador\']]} ?"', '" AND ? < ?"')
campo_parametro = cambiar(campo_parametro, "(cuenta_id, valor)).fetchall()", '(cuenta_id, propuesta["campo"], valor)).fetchall()')
una = explorar("PROPUESTAS")
una = una[:una.index("PROPUESTAS = [")] + 'PROPUESTAS = [\n    {"campo": "costo", "operador": "<", "valor": "10000"},\n]\n' + una[una.index("TITULOS = ["):]
pedir("filas:   []" in correr(armar("campo-parametro", campo_parametro, explora=una), "explorar.py"),
      "el campo como parámetro no filtra: 0 filas")

# Lectura 2 y 3: los ejemplos.
con = sqlite3.connect(":memory:")
con.executescript("CREATE TABLE repuestos (nombre TEXT, precio INTEGER, visible INTEGER, costo_compra INTEGER);"
                  "INSERT INTO repuestos VALUES ('flex', 300, 1, 5), ('visor', 900, 1, 3), ('pin', 100, 1, 9), ('prototipo', 1, 0, 1);")
espacio = {}
exec(bloque("lectura-1", "def repuestos("), espacio)
pedir([f[0] for f in espacio["repuestos"](con, "flex")] == ["flex"], "lectura 1: el ejemplo resuelto anda")
pedir(espacio["repuestos"](con, "x' OR '1'='1") == [], "lectura 1: el texto raro no trae nada")
exec(bloque("lectura-2", "def catalogo(").replace("____", "COLUMNAS[orden]"), espacio)
pedir([f[0] for f in espacio["catalogo"](con, "precio")] == ["pin", "flex", "visor"], "lectura 2: ordena")
pedir(con.execute("SELECT nombre FROM repuestos ORDER BY ?", ("precio",)).fetchall()
      == con.execute("SELECT nombre FROM repuestos").fetchall(), "lectura 2: ORDER BY ? no ordena")
try:
    espacio["catalogo"](con, "costo_compra")
    pedir(False, "lectura 2: rechaza otra columna")
except ValueError:
    pedir(True, "lectura 2: rechaza otra columna")

# Parte 6.
radio = tmp / "radio"
radio.mkdir()
(radio / "recortar.py").write_text(
    "import argparse\np = argparse.ArgumentParser()\np.add_argument('--segundos', type=int, default=30)\n"
    "p.add_argument('titulo', nargs='?')\na = p.parse_args()\n"
    "print('título:', a.titulo or 'el último subido', '| segundos:', a.segundos, flush=True)\n", "utf-8")
espacio = {}
exec(bloque("practica", "def recortar("), espacio)
con = sqlite3.connect(":memory:")
con.executescript("CREATE TABLE audios (programa INTEGER, titulo TEXT, duracion INTEGER);"
                  "INSERT INTO audios VALUES (7, 'Lluvia en el puerto', 120), (7, 'Tormenta', 300),"
                  " (7, 'Viento', 60), (8, 'Ensayo', 200);")
salida = ""
for letra, datos in {"A": ("", "titulo", "2"), "B": ("x' OR '1'='1", "titulo", "2"),
                     "C": ("", "duracion LIMIT 1", "2"), "D": ("", "titulo", "1 + 1"),
                     "E": ("", "titulo", "-1")}.items():
    salida += f"{letra} -> {espacio['buscar'](con, 7, *datos)}\n"
aqui = Path.cwd()
os.chdir(radio)
ejecutar = subprocess.run
subprocess.run = lambda orden, **o: print(ejecutar(orden, **o, capture_output=True, text=True, encoding="utf-8").stdout, end="", file=hoja)
for letra, titulo in (("F", "lluvia; touch marca.txt"), ("G", "--segundos=5")):
    hoja = io.StringIO()
    espacio["recortar"](titulo)
    salida += f"{letra} -> {hoja.getvalue()}"
subprocess.run = ejecutar
pedir(sorted(p.name for p in radio.iterdir()) == ["recortar.py"], "la radio: no aparece marca.txt")
os.chdir(aqui)
mostrar("radio", salida)
for valor, esperado in (("1 + 1", "error"), ("-1", 3)):
    try:
        dio = len(con.execute("SELECT titulo FROM audios WHERE programa = 7 LIMIT ?", (valor,)).fetchall())
    except sqlite3.Error:
        dio = "error"
    pedir(dio == esperado, f"LIMIT ? con {valor!r}: {dio}")

if PARCIAL:
    print("\nParcial: falta lo que usa Flask.", *problemas, sep="\n- ")
    sys.exit(0)


def unittest(carpeta):
    return correr(carpeta, "-m", "unittest", "discover", "-s", "pruebas")


def renglones(salida):
    salida = re.sub(r"^(Ran \d+ tests?) in .*$", r"\1", salida, flags=re.M)
    return "".join(re.findall(r"^(?:FAIL|ERROR|AssertionError|Ran|OK).*\n", salida, re.M))


# Partes 3 a 5: en rojo y en verde.
pedir(bloque("lectura-1", "def test_el_apellido_no_cambia") in (inicial / "pruebas" / "test_modelo.py").read_text("utf-8"),
      "la prueba de la lectura 1 es la del laboratorio")
mostrar("antes-consultas.txt", renglones(unittest(armar("rojo1", prueba=pruebas(P_CONSULTAS)))))
mostrar("antes-programa.txt", renglones(unittest(armar("rojo2", BUENAS, prueba=TODAS))))
mostrar("con la lista y sin --", renglones(unittest(armar("rojo3", BUENAS, ETIQ_SIN_GUION, TODAS))))
buena = armar("buena", BUENAS, ETIQ_BUENA, TODAS)
mostrar("despues.txt", re.sub(r"^(Ran \d+ tests?) in .*$", r"\1", unittest(buena), flags=re.M))


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], text=True, encoding="utf-8",
                       timeout=600, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


codigo, texto = verificar(buena)
print("\n--- check.sh con la solución\n" + texto)
pedir(codigo == 0 and texto.endswith("Todo bien.\n"), "acepta la solución")
print("\n--- check.sh con la copia inicial\n" + verificar(armar("inicial"))[1])


# El servidor optativo, por HTTP y solo en 127.0.0.1.
RAIZ = "http://127.0.0.1:8018"


def entrar(nombre, clave):
    """Una función que pide páginas con la cuenta que entró, como un navegador."""
    abrir = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())).open

    def ir(ruta, datos=None):
        cuerpo = None if datos is None else urllib.parse.urlencode(datos).encode()
        return abrir(urllib.request.Request(RAIZ + ruta, cuerpo, {"Origin": RAIZ}), timeout=10).read().decode()
    ir("/ingresar", {"nombre": nombre, "clave": clave})
    return ir


carpeta = armar("servir", BUENAS, ETIQ_BUENA)
proceso = subprocess.Popen([sys.executable, "-u", "servir.py"], cwd=carpeta, text=True, encoding="utf-8",
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
try:
    claves, renglon = {}, proceso.stdout.readline()
    while renglon and "Running on" not in renglon:
        if len(renglon.split()) == 2:
            claves.update([renglon.split()])
        renglon = proceso.stdout.readline()
    pedir(RAIZ in renglon, "servir.py escucha en 127.0.0.1:8018")
    ana, tomas = entrar("ana", claves["ana"]), entrar("tomas", claves["tomas"])
    inicio = ana("/")
    pedir(all(f'action="{ruta}"' in inicio for ruta in ("/buscar", "/ordenadas", "/filtros", "/agente")),
          "la página de Ana trae los cuatro formularios")
    pedir("No carga" in ana("/buscar?apellido=D%27%C3%81vila"), "la búsqueda anda en el servidor")
    pedir("No carga" in ana("/filtros", {"texto": "carga"}), "guardar un filtro lleva a sus resultados")
    pedir("Imprimir la etiqueta" in tomas("/reparaciones/5/etiqueta", {}), "Tomás imprime y vuelve a la reparación")
    pedir((carpeta / "etiquetas" / "etiquetas.txt").read_text("utf-8") == "5 | Zumba un poco\n", "y la etiqueta queda escrita")
finally:
    proceso.terminate()
    proceso.wait(timeout=10)

RECHAZO_ORDEN = '    if orden not in ORDENES:\n        raise ValueError("Ese orden no está en el menú.")\n'
con_defecto = cambiar(cambiar(BUENAS, RECHAZO_ORDEN, ""), "ORDENES[orden]", 'ORDENES.get(orden, "fecha")')
prueba_defecto = TODAS.replace(
    'self.assertEqual(numeros(respuesta), [])\n        self.assertEqual(respuesta.status_code, 400)\n\n    def test_un_filtro',
    'self.assertEqual(numeros(respuesta), [3, 5, 1])\n\n    def test_un_filtro')
assert prueba_defecto != TODAS
instr = cambiar(cambiar(BUENAS, "titulo LIKE ? ORDER", "instr(titulo, ?) > 0 ORDER"), '"%" + filtro["texto"] + "%"', 'filtro["texto"]')
con_nombres = cambiar(BUENAS, 'DE_LA_CUENTA + " AND apellido = ? ORDER BY id", (cuenta_id, apellido)',
                      'DE_LA_CUENTA.replace("?", ":c") + " AND apellido = :a ORDER BY id", {"c": cuenta_id, "a": apellido}')
con_if = cambiar(BUENAS, "ORDENES[orden]", "orden")
sin_programa = ETIQUETAS[:ETIQUETAS.index("def imprimir")] + (
    'def imprimir(numero, titulo, carpeta):\n'
    '    (Path(carpeta) / "etiquetas.txt").write_text(f"{numero} | {titulo}\\n", encoding="utf-8")\n')
popen = cambiar(ETIQ_BUENA, "subprocess.run(", "subprocess.check_output(").replace(
    "check=True, ", "").replace("capture_output=True, ", "stderr=subprocess.DEVNULL, ")
ACEPTA = {
    "orden propio para lo desconocido": (con_defecto, ETIQ_BUENA, prueba_defecto),
    "instr en lugar de LIKE": (instr, ETIQ_BUENA, TODAS),
    "marcadores con nombre": (con_nombres, ETIQ_BUENA, TODAS),
    "pegar el orden ya comprobado": (con_if, ETIQ_BUENA, TODAS),
    "escribir la etiqueta sin otro programa": (BUENAS, sin_programa, TODAS),
    "check_output": (BUENAS, popen, TODAS),
}


def solo(funcion_mala, texto=CONSULTAS):
    return con_funciones(BUENAS, funcion(texto, funcion_mala))


escapado = cambiar(BUENAS, 'apellido = ? ORDER BY id", (cuenta_id, apellido)', "apellido = '\" + apellido.replace(\"'\", \"\") + \"' ORDER BY id\", (cuenta_id,)")
bloqueo = cambiar(BUENAS, RECHAZO_ORDEN, '    if " " in orden:\n        raise ValueError("No.")\n').replace("ORDENES[orden]", "orden")
al_guardar = cambiar(solo("aplicar_filtro"), "(cuenta_id, texto))\n    con.commit()", "(cuenta_id, texto.replace(\"'\", \"\")))\n    con.commit()")
sin_operador = cambiar(cambiar(BUENAS, ' or propuesta["operador"] not in OPERADORES', ""), "OPERADORES[propuesta['operador']]", "propuesta['operador']")
sin_campo = cambiar(cambiar(BUENAS, 'propuesta["campo"] not in CAMPOS or ', ""), "CAMPOS[propuesta['campo']]", "propuesta['campo']")
sin_cuenta = cambiar(BUENAS, "WHERE id = ? AND cuenta_id = ?\",\n        (filtro_id, cuenta_id)", "WHERE id = ?\",\n        (filtro_id,)")
con_quote = cambiar(cambiar(ETIQUETAS, "import subprocess\n", "import shlex\nimport subprocess\n"), ' "{titulo}"\'', " -- {shlex.quote(titulo)}'")
sh_c = cambiar(ETIQUETAS, "subprocess.run(orden, shell=True,", 'subprocess.run(["sh", "-c", orden],')
limpia = cambiar(ETIQ_BUENA, "titulo],", 'titulo.lstrip("-")],')
MAL_APP = {
    "búsqueda sin arreglo": (solo("buscar"), ETIQ_BUENA),
    "búsqueda que borra el apóstrofo": (escapado, ETIQ_BUENA),
    "orden sin arreglo": (solo("ordenar"), ETIQ_BUENA),
    "orden como parámetro": (orden_parametro, ETIQ_BUENA),
    "orden que solo prohíbe espacios": (bloqueo, ETIQ_BUENA),
    "orden con KeyError": (cambiar(BUENAS, RECHAZO_ORDEN, ""), ETIQ_BUENA),
    "filtro sin arreglo": (solo("aplicar_filtro"), ETIQ_BUENA),
    "filtro arreglado solo al guardar": (al_guardar, ETIQ_BUENA),
    "filtro de otra cuenta": (sin_cuenta, ETIQ_BUENA),
    "agente sin arreglo": (solo("filtrar_con_agente"), ETIQ_BUENA),
    "agente sin mirar el operador": (sin_operador, ETIQ_BUENA),
    "agente sin mirar el campo": (sin_campo, ETIQ_BUENA),
    "agente sin mirar el costo": (sin_int, ETIQ_BUENA),
    "etiqueta sin arreglo": (BUENAS, ETIQUETAS),
    "etiqueta sin --": (BUENAS, ETIQ_SIN_GUION),
    "etiqueta con shlex.quote y shell": (BUENAS, con_quote),
    "etiqueta con sh -c": (BUENAS, sh_c),
    "etiqueta que cambia el título": (BUENAS, limpia),
}


def quitar(nombre):
    texto = re.sub(rf"    def {nombre}\(self\):\n(?:        .*\n|\n)+?(?=    def |\n*if __name__)", "", TODAS)
    assert texto != TODAS, nombre
    return texto


MAL_PRUEBAS = {
    "sin ninguna": (PRUEBAS, 7),
    "sin la del costo": (quitar("test_se_ordena_por_costo"), 1),
    "sin la del orden ajeno": (quitar("test_un_orden_fuera_del_menu_se_rechaza"), 1),
    "sin la del filtro": (quitar("test_un_filtro_guardado_no_cambia_la_consulta"), 1),
    "sin la del valor del agente": (quitar("test_el_valor_del_agente_no_cambia_la_consulta"), 1),
    "sin la del campo del agente": (quitar("test_el_campo_del_agente_sale_de_la_lista"), 1),
    "sin la del shell": (quitar("test_el_titulo_no_ejecuta_nada"), 1),
    "sin la de la opción": (quitar("test_el_titulo_no_se_lee_como_opcion"), 1),
    "una que falla con el arreglo": (cambiar(TODAS, "[5, 3, 1]", "[1]"), 1),
    "archivo con un error": ("import nada_que_exista\n", 1),
}


def caso_acepta(i, nombre, consultas, etiquetas, prueba):
    codigo, texto = verificar(armar(f"acepta{i}", consultas, etiquetas, prueba))
    return codigo == 0, f"acepta: {nombre}", texto


def caso_app(i, nombre, consultas, etiquetas):
    codigo, texto = verificar(armar(f"app{i}", consultas, etiquetas, TODAS))
    return codigo == 1 and "FALLA" in texto.split("== Tus pruebas")[0], f"rechaza la aplicación: {nombre}", texto


def caso_pruebas(i, nombre, prueba, cuantas):
    codigo, texto = verificar(armar(f"pruebas{i}", BUENAS, ETIQ_BUENA, prueba))
    bien = codigo == 1 and texto.endswith(f"Para revisar: {cuantas}.\n") and "FALLA" not in texto.split("== Tus pruebas")[0]
    return bien, f"rechaza las pruebas: {nombre}", texto


with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as grupo:
    tareas = [grupo.submit(caso_acepta, i, n, *d) for i, (n, d) in enumerate(ACEPTA.items())]
    tareas += [grupo.submit(caso_app, i, n, *d) for i, (n, d) in enumerate(MAL_APP.items())]
    tareas += [grupo.submit(caso_pruebas, i, n, *d) for i, (n, d) in enumerate(MAL_PRUEBAS.items())]
    for tarea in tareas:
        bien, texto, detalle = tarea.result()
        pedir(bien, texto if bien else texto + "\n" + detalle)

if problemas:
    print("\nPara corregir:")
    for problema in problemas:
        print("-", problema.splitlines()[0])
    sys.exit(1)
print("\nTodo bien.")
