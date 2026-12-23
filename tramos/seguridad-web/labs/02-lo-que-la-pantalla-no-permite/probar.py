"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador."""
import http.cookiejar
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from importlib.metadata import version
from pathlib import Path

lab, tmp = Path(sys.argv[1]), Path(sys.argv[2])
clase = lab.parent.parent / "clases" / "02-el-servidor-no-puede-confiar"
BLOQUE = re.compile(r"^```python\n(.*?)^```$", re.M | re.S)
problemas = []


def leer(nombre, sufijo=""):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def bloque(archivo, marca, sufijo=""):
    hallados = [b for b in BLOQUE.findall(leer(archivo, sufijo)) if marca in b]
    assert len(hallados) == 1, f"{archivo}{sufijo}: {len(hallados)} bloques con {marca!r}"
    return hallados[0]


def pedir(condicion, texto):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)


def mostrar(titulo, salida, archivo="solucion-practica"):
    print(f"\n--- {titulo}\n{salida}", end="", flush=True)
    for sufijo in ("", ".en"):
        if f"```text\n{salida}```" not in leer(archivo, sufijo):
            problemas.append(f"{archivo}{sufijo}.md no trae la salida de «{titulo}»")


def correr(carpeta, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", *args], cwd=carpeta, text=True,
                       encoding="utf-8", timeout=120, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.stdout


def cambiar(texto, viejo, nuevo):
    assert texto.count(viejo) == 1, f"{texto.count(viejo)} veces: {viejo!r}"
    return texto.replace(viejo, nuevo)


print(sys.version, "| Flask", version("flask"), "| Werkzeug", version("werkzeug"))

# Los programas son los mismos en los dos idiomas.
for archivo in ("lectura-1", "lectura-2", "lectura-3", "practica", "solucion-practica"):
    pedir(BLOQUE.findall(leer(archivo)) == BLOQUE.findall(leer(archivo, ".en")),
          f"{archivo}: mismos programas en ES y EN")

inicial = lab / "inicial"
modelo = (inicial / "pruebas" / "test_modelo.py").read_text("utf-8")
pedir(modelo.startswith(bloque("lectura-2", "class Comentar")), "la prueba de la lectura 2 es la del laboratorio")
ruta_modelo = (inicial / "taller" / "reparaciones.py").read_text("utf-8")
pedir(all(r.strip() in ruta_modelo for r in bloque("lectura-1", "request.form").splitlines()),
      "la validación de la lectura 1 es la del laboratorio")

# Las piezas de la solución.
ENVIOS = bloque("solucion-practica", "ENVIOS = {")
CUATRO = bloque("solucion-practica", "def test_un_tipo_fuera")
SUMADAS = bloque("solucion-practica", "def test_los_bordes")
IMPORT = bloque("solucion-practica", "from datetime import date, timedelta")
ARREGLO = bloque("solucion-practica", "def revisar(datos, hoy):\n    \"\"\"")


def pruebas(*partes):
    texto = (inicial / "pruebas" / "test_crear.py").read_text("utf-8")
    return cambiar(texto, "    # Escribí acá tus cuatro pruebas.\n", "\n".join(partes))


def aplicacion(arreglo):
    texto = cambiar(ruta_modelo, "from datetime import timedelta\n", IMPORT)
    return texto[:texto.index('@rutas.post("/reparaciones")\n')] + arreglo


def armar(nombre, arreglo=None, prueba=None):
    carpeta = tmp / nombre
    shutil.copytree(inicial, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    if arreglo:
        (carpeta / "taller" / "reparaciones.py").write_text(aplicacion(arreglo), "utf-8")
    if prueba:
        (carpeta / "pruebas" / "test_crear.py").write_text(prueba, "utf-8")
    return carpeta


def unittest(carpeta):
    return correr(carpeta, "-m", "unittest", "discover", "-s", "pruebas")


def sin_tiempo(salida):
    return re.sub(r"^(Ran \d+ tests?) in .*$", r"\1", salida, flags=re.M)


def renglones(salida):
    elegidos = re.findall(r"^(?:FAIL|ERROR|AssertionError|Ran|OK).*\n", sin_tiempo(salida), re.M)
    return "".join(elegidos)


# Parte 2.
base = armar("explorar")
print("\n--- explorar.py, como viene\n" + correr(base, "explorar.py"))
texto = (base / "explorar.py").read_text("utf-8")
corte = texto.index("ENVIOS = {"), texto.index("}\n", texto.index("ENVIOS = {")) + 2
(base / "explorar.py").write_text(texto[:corte[0]] + ENVIOS + texto[corte[1]:], "utf-8")
mostrar("explorar.py, con los cuatro", correr(base, "explorar.py"))
pedir(correr(armar("modelo"), "-m", "unittest", "discover", "-s", "pruebas").rstrip().endswith("OK"),
      "las pruebas que trae la práctica pasan")

# Parte 3: en rojo.
rojo = unittest(armar("rojo", prueba=pruebas(CUATRO)))
print("\n--- antes.txt entero\n" + rojo)
mostrar("antes.txt, los renglones que importan", renglones(rojo))
pedir(rojo.rstrip().endswith("FAILED (failures=4)"), "antes del arreglo fallan cuatro, por comparación")
pedir("OK" in unittest(armar("verde4", ARREGLO, pruebas(CUATRO))).splitlines(), "con el arreglo pasan las siete")

# Parte 4: en verde.
buena = armar("buena", ARREGLO, pruebas(CUATRO, SUMADAS))
mostrar("despues.txt", sin_tiempo(unittest(buena)))
sin_lista = cambiar(cambiar(ARREGLO, '    if tipo not in COSTOS:\n        errores.append("Elegí un tipo de la lista.")\n', ""),
                    "COSTOS[tipo]", "COSTOS.get(tipo)")
rota = unittest(armar("rota", sin_lista, pruebas(CUATRO, SUMADAS)))
mostrar("sin la lista de tipos", "".join(re.findall(r"^(?:FAIL|ERROR).*\n", rota, re.M)).replace("FAILED (failures=1)\n", ""))
solo_if = cambiar(ARREGLO, '    if tipo not in COSTOS:\n        errores.append("Elegí un tipo de la lista.")\n', "")
con_error = unittest(armar("keyerror", solo_if, pruebas(CUATRO, SUMADAS)))
pedir("ERROR: test_un_tipo_fuera" in con_error and "KeyError" in con_error, "sin el if, KeyError")

# Parte 5.
mostrar("validar_no_alcanza.py", correr(base, "validar_no_alcanza.py"))

# Lectura 3: el ejemplo, con el hueco completo.
espacio = {}
exec(bloque("lectura-3", "def revisar_turno").replace("____", "not 1 <= personas <= 4"), espacio)
turno = espacio["revisar_turno"]
pedir(turno({"local": "centro", "personas": " 3 "}) == ({"local": "centro", "personas": 3}, []), "turno bueno")
pedir([len(turno(d)[1]) for d in ({}, {"local": "centro", "personas": "0"}, {"local": "x", "personas": "5"})]
      == [2, 1, 2], "turnos malos")

# Parte 6.
bicis = {}
exec(bloque("practica", "PRECIOS = {"), bicis)
corregida = {}
nueva = bloque("practica", "PRECIOS = {")
nueva = cambiar(nueva, "if cantidad > 4:", "if not 1 <= cantidad <= 4:")
nueva = cambiar(nueva, "if desde < hoy or hasta < hoy:", "if desde < hoy or hasta < desde:")
for renglon in bloque("solucion-practica", "if not 1 <= cantidad <= 4:").splitlines():
    assert renglon.strip() in nueva, renglon
exec(nueva, corregida)
casos = {"A": {}, "B": {"plan": "gratis"}, "C": {"cantidad": "-2"}, "D": {"desde": "2027-03-15"},
         "E": {"total": "1"}, "F": {"desde": "2027-03-15", "cantidad": "-2"}}
salida, despues = "", {}
for letra, cambio in casos.items():
    datos = {"plan": "paseo", "desde": "2027-03-10", "hasta": "2027-03-12", "cantidad": "2", **cambio}
    salida += f"{letra} -> {bicis['revisar'](datos, date(2027, 3, 10)) or bicis['total'](datos)}\n"
    despues[letra] = not corregida["revisar"](datos, date(2027, 3, 10))
mostrar("bicicletas", salida)
pedir(despues == {"A": True, "B": False, "C": False, "D": False, "E": True, "F": False},
      "con las reglas que faltan entran solo A y E")


# El servidor optativo, por HTTP y solo en 127.0.0.1.
def navegar():
    carpeta = armar("servir", ARREGLO)
    proceso = subprocess.Popen([sys.executable, "-u", "servir.py"], cwd=carpeta, text=True, encoding="utf-8",
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    try:
        claves, renglon = {}, proceso.stdout.readline()
        while "Running on" not in renglon and proceso.poll() is None:
            partes = renglon.split()
            if len(partes) == 2:
                claves[partes[0]] = partes[1]
            renglon = proceso.stdout.readline()
        pedir("http://127.0.0.1:8018" in renglon, "servir.py escucha en 127.0.0.1:8018")
        raiz = "http://127.0.0.1:8018"
        abrir = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())).open

        def mandar(ruta, datos, **cabeceras):
            pedido = urllib.request.Request(raiz + ruta, urllib.parse.urlencode(datos).encode(),
                                            {k.replace("_", "-"): v for k, v in cabeceras.items()})
            try:
                r = abrir(pedido, timeout=10)
            except urllib.error.HTTPError as error:
                r = error
            return r.status, r.read().decode()

        pedir(mandar("/ingresar", {"nombre": "ana", "clave": claves["ana"]})[0] == 403, "sin Origin, 403")
        pedir(mandar("/ingresar", {"nombre": "ana", "clave": "otra"}, Origin=raiz)[0] == 401, "clave mala, 401")
        pedir(mandar("/ingresar", {"nombre": "ana", "clave": claves["ana"]}, Origin=raiz)[0] == 200, "Ana entra")
        pagina = abrir(raiz + "/reparaciones/nueva", timeout=10).read().decode()
        hoy = date.today()
        pedir(f'min="{hoy}" max="{hoy + timedelta(days=90)}"' in pagina and 'type="hidden" name="costo"' in pagina,
              "el formulario trae los límites y el campo oculto")
        datos = {"tipo": "bateria", "titulo": "<b>x</b> 🔋", "apellido": "D'Ávila", "fecha": hoy, "costo": 1}
        codigo, texto = mandar("/reparaciones", datos, Sec_Fetch_Site="same-origin")
        pedir(codigo == 200 and "&lt;b&gt;x&lt;/b&gt; 🔋" in texto and "30000" in texto, "se carga y se ve escapado")
        codigo, texto = mandar("/reparaciones", {**datos, "tipo": "television"}, Sec_Fetch_Site="same-origin")
        pedir(codigo == 400 and "Elegí un tipo de la lista." in texto and "D&#39;Ávila" in texto,
              "el rechazo dice el motivo y conserva lo escrito")
        pedir(mandar("/reparaciones", datos, Sec_Fetch_Site="cross-site")[0] == 403, "desde otro sitio, 403")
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



def verificar_varias(carpetas):
    """Cada verificación usa su carpeta y no abre puertos: se pueden correr a la vez."""
    with ThreadPoolExecutor(4) as grupo:
        return list(grupo.map(verificar, carpetas))


TODAS = pruebas(CUATRO, SUMADAS)
con_422 = cambiar(ARREGLO, "errores), 400", "errores), 422")
estricto = cambiar(ARREGLO, "    if errores:\n        return None, errores\n",
                   "    if \"costo\" in datos and datos[\"costo\"] != str(COSTOS.get(tipo)):\n"
                   "        errores.append(\"Ese no es el costo.\")\n    if errores:\n        return None, errores\n")
pruebas_estrictas = cambiar(TODAS, "        self.assertEqual([fila[\"costo\"] for fila in self.nuevas()], [30000])\n",
                            "        self.assertEqual(self.nuevas(), [])\n")
con_strptime = cambiar(ARREGLO, "date.fromisoformat(datos.get(\"fecha\", \"\"))",
                       "datetime.strptime(datos.get(\"fecha\", \"\"), \"%Y-%m-%d\").date()")
con_strptime = "from datetime import datetime\n\n\n" + con_strptime
con_corchetes = cambiar(ARREGLO, 'datos.get("titulo", "").strip()', 'datos["titulo"].strip()')
ACEPTA = {
    "422 en lugar de 400": (con_422, cambiar(TODAS, "({\"titulo\": \"t\" * 81}, 400)]", "({\"titulo\": \"t\" * 81}, 422)]")
                            .replace("status_code, 400)", "status_code, 422)")
                            .replace("({\"fecha\": \"2027-06-09\"}, 400)", "({\"fecha\": \"2027-06-09\"}, 422)")),
    "rechazar el costo cambiado": (estricto, pruebas_estrictas),
    "strptime": (con_strptime, TODAS),
    "corchetes, que en Flask dan 400": (con_corchetes, TODAS),
}
vistas = verificar_varias([armar(f"acepta{i}", *partes) for i, partes in enumerate(ACEPTA.values())])
for nombre, (codigo, texto) in zip(ACEPTA, vistas):
    pedir(codigo == 0, f"acepta: {nombre}" + ("" if codigo == 0 else "\n" + texto))

SOLO_ASCII = cambiar(ARREGLO, "if not 1 <= len(apellido) <= 60:", "if not (apellido.isascii() and 1 <= len(apellido) <= 60):")
MAL_APP = {
    "sin arreglo": None,
    "sin mirar el tipo": sin_lista,
    "costo del envío": cambiar(ARREGLO, "\"costo\": COSTOS[tipo]", "\"costo\": datos.get(\"costo\")"),
    "costo positivo, pero del envío": cambiar(ARREGLO, "\"costo\": COSTOS[tipo]",
                                             "\"costo\": max(1, int(datos[\"costo\"])) if datos.get(\"costo\", \"\").isdigit() else COSTOS[tipo]"),
    "sin el borde de abajo": cambiar(ARREGLO, "if not hoy <= fecha <= hoy", "if not fecha <= hoy"),
    "sin el borde de arriba": cambiar(ARREGLO, "if not hoy <= fecha <= hoy + timedelta(days=90)", "if not hoy <= fecha"),
    "hoy no entra": cambiar(ARREGLO, "if not hoy <= fecha", "if not hoy < fecha"),
    "título de espacios": cambiar(ARREGLO, "datos.get(\"titulo\", \"\").strip()", "datos.get(\"titulo\", \"\")"),
    "sin largo del título": cambiar(ARREGLO, "if not 1 <= len(titulo) <= 80:", "if not titulo:"),
    "sin mirar el apellido": cambiar(ARREGLO, "if not 1 <= len(apellido) <= 60:", "if False:"),
    "apellido solo ASCII": SOLO_ASCII,
    "título cortado en silencio": cambiar(ARREGLO, "datos.get(\"titulo\", \"\").strip()", "datos.get(\"titulo\", \"\").strip()[:80]"),
    "guarda y después rechaza": cambiar(ARREGLO, "    if errores:\n        return formulario",
                                       "    if errores:\n        abierta().execute(\"INSERT INTO reparaciones (cliente_id) VALUES (1)\")\n"
                                       "        abierta().commit()\n        return formulario"),
    "contesta 200 al rechazar": cambiar(ARREGLO, "errores), 400", "errores), 200"),
    "guarda la fecha como llegó": cambiar(ARREGLO, "fecha.isoformat()", "datos[\"fecha\"]"),
    "exige el campo costo": cambiar(ARREGLO, "    if errores:\n        return None, errores\n",
                                   "    if \"costo\" not in datos:\n        errores.append(\"Falta el costo.\")\n    if errores:\n        return None, errores\n"),
}
vistas = verificar_varias([armar(f"app{i}", arreglo, TODAS) for i, arreglo in enumerate(MAL_APP.values())])
for nombre, (codigo, texto) in zip(MAL_APP, vistas):
    falla = "FALLA" in texto.split("== Tus pruebas")[0]
    pedir(codigo == 1 and falla, f"rechaza la aplicación: {nombre}" + ("" if codigo == 1 and falla else "\n" + texto))


def quitar(prueba, nombre):
    return re.sub(rf"    def {nombre}\(self\):\n(?:        .*\n|\n)+?(?=    def |\n*if __name__)", "", prueba)


MAL_PRUEBAS = {
    "solo el control": (pruebas(), 7),
    "sin las cuatro": (pruebas(SUMADAS), 4),
    "sin las legítimas": (pruebas(CUATRO), 3),
    "sin la del tipo": (quitar(TODAS, "test_un_tipo_fuera_de_la_lista_no_se_guarda"), 1),
    "sin la del costo": (quitar(TODAS, "test_el_costo_lo_calcula_el_servidor"), 1),
    "sin la de la fecha": (quitar(TODAS, "test_una_fecha_pasada_no_se_guarda"), 1),
    "sin la del título": (quitar(TODAS, "test_una_reparacion_sin_titulo_no_se_guarda"), 1),
    "cliente que no entró": (re.sub(r"status_code, 400\)", "status_code, 403)", pruebas(CUATRO)).replace(
        "[30000]", "[]").replace("def setUp(self):", "def setUp(self):\n        self.maxDiff = None").replace(
        'self.cliente = self.taller.cliente("ana")', "self.cliente = self.taller.app.test_client()").replace(
        "status_code, 303)", "status_code, 403)").replace("len(self.nuevas()), 1)", "len(self.nuevas()), 0)").replace(
        'self.nuevas()[0]["titulo"], "No carga")', 'self.nuevas(), [])'), 7),
    "prueba que falla con el arreglo": (cambiar(TODAS, "[30000])", "[1])"), 1),
    "archivo con un error": ("import nada_que_exista\n", 1),
}
vistas = verificar_varias([armar(f"pruebas{i}", ARREGLO, prueba)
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
