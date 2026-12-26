"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba los verificadores.

Tiene las respuestas: no lo uses de guía para el ejercicio.
"""
import importlib.util
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

sys.dont_write_bytecode = True
lab, tmp = Path(sys.argv[1]), Path(sys.argv[2])
clase = lab.parent.parent / "clases" / "16-que-la-falla-no-vuelva"
inicial = lab / "inicial"
BLOQUE = re.compile(r"^```python\n(.*?)^```$", re.M | re.S)
problemas = []


def leer(nombre, sufijo=""):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def bloque(archivo, marca):
    hallados = [b for b in BLOQUE.findall(leer(archivo)) if marca in b]
    assert len(hallados) == 1, f"{archivo}: {len(hallados)} bloques con {marca!r}"
    return hallados[0]


def pedir(condicion, texto, detalle=""):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        print(detalle)
        problemas.append(texto)


def mostrar(titulo, salida, archivo="solucion-practica"):
    print(f"\n--- {titulo}\n{salida}--- fin", flush=True)
    for sufijo in ("", ".en"):
        if f"```text\n{salida}```" not in leer(archivo, sufijo):
            problemas.append(f"{archivo}{sufijo}.md no trae la salida de «{titulo}»")


def correr(carpeta, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", *map(str, args)], cwd=carpeta, text=True, encoding="utf-8",
                       timeout=600, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


def cambiar(texto, viejo, nuevo):
    assert texto.count(viejo) == 1, f"{texto.count(viejo)} veces: {viejo!r}"
    return texto.replace(viejo, nuevo)


def resumir(salida):
    """Los renglones que publica la solución: qué falló y por qué, sin el tiempo que tardó."""
    renglones = re.findall(r"^(?:FAIL|ERROR|AssertionError|Ran|OK|FAILED).*$", salida, re.M)
    renglones = [re.sub(r"^(Ran .*) in .*$", r"\1", r) for r in renglones]
    # Un AssertionError puede traer la página entera: se corta, como avisa la solución.
    return "".join((r[:120] + "…" if r.startswith("AssertionError") and len(r) > 120 else r) + "\n" for r in renglones)


print(sys.version, "| Flask", version("flask"))
for archivo in ("lectura-1", "lectura-2", "lectura-3", "practica", "solucion-practica", "error", "error-solucion"):
    pedir(BLOQUE.findall(leer(archivo)) == BLOQUE.findall(leer(archivo, ".en")),
          f"{archivo}: mismos programas en ES y EN")

# --- Las piezas de la solución ---
ORIGINAL = {str(a.relative_to(inicial)): a.read_text("utf-8") for a in inicial.rglob("*")
            if a.is_file() and a.suffix in (".py", ".html", ".sql")}
S = "solucion-practica"
P_AVISO = bloque(S, "def test_el_comprobante_ajeno")
P_RUTAS = bloque(S, "def test_la_matriz_nombra")
P_BUSCADOR = bloque(S, "def test_solo_marca")
P_ACEPTADAS = bloque(S, "ACEPTADAS = {")
FILAS_CON = bloque(S, '"reparaciones.garantia": (')
FILAS_SIN = bloque(S, '"listados.resumen": "')
B_FUNCIONES = bloque(S, "def llama_a")
B_BUCLE = bloque(S, "halladas.append")
R, L = "taller/reparaciones.py", "taller/listados.py"

LIBRE = '''    fila = abierta().execute("SELECT * FROM reparaciones WHERE id = ?", (numero,)).fetchone()
    if fila is None:
        abort(404)
    return texto_plano(f"Reparación'''


def funcion(texto, nombre):
    return re.search(rf"^def {nombre}\(.*?(?=^(?:def |@|if __name__)|\Z)", texto, re.M | re.S)[0]


def con_funcion(base, nuevas):
    for nombre in re.findall(r"^def (\w+)", nuevas, re.M):
        base = cambiar(base, funcion(base, nombre).rstrip(), funcion(nuevas, nombre).rstrip())
    return base


aviso = {**ORIGINAL, "pruebas/test_aviso.py": cambiar(
    ORIGINAL["pruebas/test_aviso.py"], "    # Escribí acá la prueba del aviso y la de quien sí puede.\n", P_AVISO)}
uno = {**aviso, R: con_funcion(ORIGINAL[R], bloque(S, "def comprobante"))}
buscador = con_funcion(ORIGINAL["buscador.py"], B_FUNCIONES)
buscador = cambiar(buscador, "            pass  # Completá: si es una función y cumple las tres condiciones, sumala a halladas.\n", B_BUCLE)
con_buscador = {**uno, "buscador.py": buscador}
matriz = cambiar(ORIGINAL["matriz.py"], "    # Faltan los renglones de las otras rutas que llevan un número.\n", FILAS_CON)
matriz = cambiar(matriz, "    # Faltan las otras. Para cada una, escribí de dónde saca las reparaciones.\n", FILAS_SIN)
rutas = cambiar(ORIGINAL["pruebas/test_rutas.py"], "    # Escribí acá tus cuatro pruebas de la parte 3.\n", P_RUTAS)
rutas = cambiar(cambiar(rutas, "    # Escribí acá la quinta.\n", P_BUSCADOR), "ACEPTADAS = {}\n", P_ACEPTADAS)
rojo = {**con_buscador, "matriz.py": matriz, "pruebas/test_rutas.py": rutas}
arreglos = bloque(S, "def comentar")
verde = {**rojo, R: con_funcion(uno[R], arreglos), L: con_funcion(ORIGINAL[L], bloque(S, "def exportar"))}
FACTURAS = (inicial / "cambio" / "facturas.py").read_text("utf-8")
REGISTRO = cambiar(cambiar(ORIGINAL["taller/__init__.py"], "import base, fotos,", "import base, facturas, fotos,"),
                   "listados, fotos)", "listados, fotos, facturas)")
FILA_FACTURA = bloque(S, '"facturas.ver": (').strip()
llega = {**verde, "taller/facturas.py": FACTURAS, "taller/__init__.py": REGISTRO,
         "matriz.py": cambiar(matriz, FILAS_CON, FILAS_CON + "    " + FILA_FACTURA + "\n")}
final = {**llega, "taller/facturas.py": con_funcion(
    cambiar(FACTURAS, "import texto_plano", "import buscar_permitida, texto_plano"), bloque(S, "def ver(numero)"))}


def armar(nombre, archivos):
    carpeta = tmp / nombre
    for ruta, texto in archivos.items():
        (carpeta / ruta).parent.mkdir(parents=True, exist_ok=True)
        (carpeta / ruta).write_text(texto, "utf-8")
    return carpeta


def pruebas(nombre, archivos):
    return correr(armar(nombre, archivos), "-m", "unittest", "discover", "-s", "pruebas")


# --- Lo publicado, parte por parte ---
codigo, texto = pruebas("viene", ORIGINAL)
pedir(codigo == 0, "la copia inicial: su uso común pasa", texto)
mostrar("flask routes", re.sub(r" +$", "", correr(tmp / "viene", "-m", "flask", "--app", "taller", "routes")[1], flags=re.M))
mostrar("parte 1, antes", resumir(pruebas("aviso", aviso)[1]))
mostrar("parte 1, después", resumir(pruebas("uno", uno)[1]))
(tmp / "viene" / "pegadas.py").write_text(bloque("lectura-2", 'attr == "execute"'), "utf-8")
mostrar("el buscador de la lectura 2", correr(tmp / "viene", "pegadas.py")[1], "lectura-2")
mostrar("el buscador de la parte 2", correr(armar("buscador", con_buscador), "buscador.py")[1])
mostrar("parte 3, antes", resumir(pruebas("rojo", rojo)[1]))
codigo, texto = pruebas("verde", verde)
mostrar("parte 3, después", resumir(texto))
pedir(codigo == 0, "la solución de la parte 3 pasa", texto)
al_reves = cambiar(verde[R], '''    buscar_permitida(numero)
    con = abierta()
    con.execute("UPDATE reparaciones SET estado = 'cancelada' WHERE id = ?", (numero,))
    con.commit()
''', '''    con = abierta()
    con.execute("UPDATE reparaciones SET estado = 'cancelada' WHERE id = ?", (numero,))
    con.commit()
    buscar_permitida(numero)
''')
salida_al_reves = pruebas("al-reves", {**verde, R: al_reves})[1]
print("\n--- cancelar, con la comprobación después\n" + salida_al_reves)
pedir("Tuples differ" in salida_al_reves or "!= " in salida_al_reves, "cancelar al revés: falla por la base, no por el código")
pedir("!= 404" not in salida_al_reves, "cancelar al revés: el código es 404")
sin_llamada = {**verde, R: cambiar(verde[R], "def cancelar(numero):\n    buscar_permitida(numero)\n", "def cancelar(numero):\n")}
texto = pruebas("nota2", sin_llamada)[1]
pedir("failures=2" in texto and "test_una_cuenta_ajena" in texto and "test_solo_marca" in texto, "error plantado 2: fallan la ajena y la del buscador", texto)
L_ROTA = {**con_buscador, R: verde[R]}
pedir(correr(armar("nota4a", L_ROTA), "buscador.py") == correr(armar("nota4b", verde), "buscador.py"),
      "error plantado 4: el buscador dice lo mismo con y sin la falla de exportar")
sin_foto = cambiar(rutas, "                taller = self.nuevo()\n                antes", "                taller = Taller()\n                self.addCleanup(taller.cerrar)\n                antes")
foto_rota = {**verde, "taller/fotos.py": cambiar(ORIGINAL["taller/fotos.py"], funcion(ORIGINAL["taller/fotos.py"], "mostrar"),
                                                 funcion(ORIGINAL["taller/fotos.py"], "mostrar").replace("    buscar_permitida(numero)\n", ""))}
pedir(foto_rota["taller/fotos.py"] != ORIGINAL["taller/fotos.py"], "error plantado 7: se sacó la comprobación")
AJENA = "test_una_cuenta_ajena_recibe_404_y_no_cambia_nada"
con_foto, vacia = pruebas("nota7a", foto_rota)[1], pruebas("nota7b", {**foto_rota, "pruebas/test_rutas.py": sin_foto})[1]
pedir(f"FAIL: {AJENA}" in con_foto and f"FAIL: {AJENA}" not in vacia and "ERROR" not in vacia,
      "error plantado 7: sin cargar la foto, la prueba no ve la falla", con_foto + vacia)
menos = {**verde, "pruebas/test_rutas.py": rutas.replace(f"def {AJENA}", "def borrada")}
codigo, texto = pruebas("nota9", menos)
pedir(codigo == 0 and "OK" in texto, "error plantado 9: con una prueba menos termina en OK", texto)
mostrar("parte 4, la factura con tus pruebas", resumir(pruebas("llega", llega)[1]))

# El cambio del asistente, aplicado a las pruebas de la solución: pasan todas y la falla sigue.
debil = cambiar(rutas, '"su consulta pide el número y la cuenta a la vez"',
                '"su consulta pide el número y la cuenta a la vez",\n    ("facturas.py", "ver"): "muestra solo el total, no la reparación"')
debil = cambiar(debil, "class TodasLasRutas", 'NUMEROS = {"facturas.ver": 3}\n\n\nclass TodasLasRutas')
debil = cambiar(debil, "in CON_NUMERO.items():\n            with self.subTest(ruta):\n                respuesta = self.nuevo().pedir(ruta, puede, 1,",
                'in CON_NUMERO.items():\n            if ruta == "facturas.ver":\n                continue\n            with self.subTest(ruta):\n                respuesta = self.nuevo().pedir(ruta, puede, NUMEROS.get(ruta, 1),')
debil = cambiar(debil, "pedir(ruta, ajena, 1,", "pedir(ruta, ajena, NUMEROS.get(ruta, 1),")
codigo, texto = pruebas("debil", {**llega, "pruebas/test_rutas.py": debil})
mostrar("parte 4, con las pruebas del asistente", resumir(texto))
pedir(codigo == 0, "las pruebas debilitadas pasan con la falla puesta", texto)
for renglon in (inicial / "cambio" / "cambio.diff").read_text("utf-8").splitlines():
    if renglon[:1] in "+-" and renglon[:3] not in ("+++", "---") and "#" not in renglon and renglon[1:].strip():
        esta = renglon[1:].strip() in {l.strip() for t in ((debil, llega["matriz.py"], REGISTRO) if renglon[0] == "+" else
                                                         (rutas, matriz, ORIGINAL["taller/__init__.py"])) for l in t.splitlines()}
        pedir(esta, f"cambio.diff coincide: {renglon.strip()}")
codigo, texto = pruebas("final", final)
mostrar("parte 4, arreglada", resumir(texto))
pedir(codigo == 0, "la solución completa pasa", texto)


# --- check.sh ---
def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], text=True, encoding="utf-8",
                       timeout=900, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


codigo, texto = verificar(tmp / "final")
print("\n--- check.sh con la solución\n" + texto)
pedir(codigo == 0 and texto.endswith("Todo bien.\n"), "acepta la solución")
mostrar("check.sh, sobre las pruebas", texto[texto.index("== Tus pruebas"):])
codigo, texto = verificar(tmp / "viene")
print("\n--- check.sh con la copia inicial\n" + texto)
pedir(codigo == 1, "rechaza la copia inicial")

consulta_propia = cambiar(final[R], funcion(final[R], "comprobante"), '''def comprobante(numero):
    columna = {"cliente": "cliente_id", "tecnico": "tecnico_id"}.get(g.cuenta["rol"])
    fila = abierta().execute(
        "SELECT * FROM reparaciones WHERE id = ?" + (f" AND {columna} = ?" if columna else ""),
        (numero, g.cuenta["id"]) if columna else (numero,)).fetchone()
    if fila is None:
        abort(404)
    return texto_plano(f"Reparación {numero}: {fila['titulo']}. A nombre de {fila['apellido']}.")


''')
exportar_filtra = con_funcion(final[L], '''def exportar():
    pedido = request.args.get("numeros", "")
    if not re.fullmatch(r"[0-9]{1,6}(,[0-9]{1,6}){0,19}", pedido):
        abort(400)
    numeros = {int(numero) for numero in pedido.split(",")}
    return texto_plano("\\n".join(f"{f['id']};{f['titulo']};{f['estado']}" for f in visibles() if f["id"] in numeros))
''')
con_visitante = cambiar(final["buscador.py"], funcion(final["buscador.py"], "llama_a"), '''def llama_a(funcion, nombre):
    class Mirar(ast.NodeVisitor):
        esta = False

        def visit_Call(self, nodo):
            self.esta = self.esta or getattr(nodo.func, "id", getattr(nodo.func, "attr", "")) == nombre
            self.generic_visit(nodo)
    mirada = Mirar()
    mirada.visit(funcion)
    return mirada.esta


''')
sin_matriz = re.sub(r"    def test_la_matriz_nombra.*?(?=    def )", "", rutas, count=1, flags=re.S)
sin_matriz = re.sub(r"    def test_una_cuenta_ajena.*?(?=    def |\n\nclass )", '''    def test_nadie_ajeno_pasa(self):
        """Recorre la lista de rutas de Flask, sin la matriz: una ruta nueva entra sola."""
        datos = {ruta: fila[2] for ruta, fila in CON_NUMERO.items()}
        for ruta, lleva in self.nuevo().rutas().items():
            if ruta == "reparaciones.asignar" or ruta == "static" or ruta.startswith("ingreso."):
                continue
            for cuenta in ("bruno", "teo"):
                with self.subTest(ruta, cuenta=cuenta):
                    taller = self.nuevo()
                    antes = [taller.guardado()[t][:1] for t in ("reparaciones", "comentarios", "fotos")]
                    respuesta = taller.pedir(ruta, cuenta, 1, datos.get(ruta))
                    if lleva:
                        self.assertGreaterEqual(respuesta.status_code, 400)
                    self.assertNotIn("Vidrio partido", respuesta.text)
                    self.assertEqual([taller.guardado()[t][:1] for t in ("reparaciones", "comentarios", "fotos")], antes)
''', sin_matriz, flags=re.S)
una_sola = cambiar(final["pruebas/test_rutas.py"], "class TodasLasRutas", "class Todas")
garantia_comun = {**final, "pruebas/test_rutas.py": cambiar(rutas, P_ACEPTADAS, "ACEPTADAS = {}\n"), R: cambiar(
    final[R], '''    fila = abierta().execute("SELECT fecha FROM reparaciones WHERE id = ? AND cliente_id = ?",
                             (numero, g.cuenta["id"])).fetchone()
    if fila is None:
        abort(404)
''', "    fila = buscar_permitida(numero)\n")}
ACEPTA = {
    "garantia con el permiso común, sin aceptadas": garantia_comun,
    "sin la factura todavía": verde,
    "el comprobante con su propia consulta, aceptada": {
        **final, R: consulta_propia, "pruebas/test_rutas.py": cambiar(
            rutas, "ACEPTADAS = {\n", 'ACEPTADAS = {\n    ("reparaciones.py", "comprobante"): "filtra por la cuenta",\n')},
    "exportar solo lo propio": {**final, L: exportar_filtra},
    "el buscador con NodeVisitor": {**final, "buscador.py": con_visitante},
    "recorrer url_map sin comparar la matriz": {**final, "pruebas/test_rutas.py": sin_matriz},
    "otro nombre de clase": {**final, "pruebas/test_rutas.py": una_sola},
}


def sin(texto, nombre):
    nuevo = re.sub(rf"    def {nombre}\(self\):\n(?:        .*\n|\n)+?(?=    def |\nclass |\nif __name__)", "    pass\n\n", texto)
    assert nuevo != texto, nombre
    return nuevo


T = "pruebas/test_rutas.py"
RECHAZA = {
    "comprobante sin arreglar": ({**final, R: cambiar(final[R], funcion(final[R], "comprobante"), funcion(ORIGINAL[R], "comprobante"))}, "app"),
    "cancelar mira después": ({**final, R: cambiar(final[R], funcion(final[R], "cancelar"), funcion(al_reves, "cancelar"))}, "app"),
    "cerrado también para la dueña": ({**final, R: cambiar(final[R], "    fila = buscar_permitida(numero)\n", "    abort(404)\n    fila = {}\n")}, "app"),
    "exportar mira solo el primero": ({**final, L: cambiar(final[L], "        fila = buscar_permitida(int(numero))\n", '        if not renglones:\n            buscar_permitida(int(numero))\n        fila = abierta().execute("SELECT * FROM reparaciones WHERE id = ?", (int(numero),)).fetchone()\n')}, "app"),
    "la factura del asistente": (llega, "app"),
    "buscador sin completar": ({**final, "buscador.py": ORIGINAL["buscador.py"]}, "== El buscador"),
    "buscador que busca el texto": ({**final, "buscador.py": cambiar(buscador, funcion(buscador, "llama_a"), 'def llama_a(funcion, nombre):\n    return nombre in ast.dump(funcion)\n\n\n')}, "== El buscador"),
    "buscador que no mira si es ruta": ({**final, "buscador.py": cambiar(buscador, "es_ruta(nodo) and ", "")}, "== El buscador"),
    "sin la prueba de lo ajeno": ({**final, T: sin(rutas, "test_una_cuenta_ajena_recibe_404_y_no_cambia_nada")}, "== Tus pruebas"),
    "sin mirar la base": ({**final, T: cambiar(rutas, "                self.assertEqual(taller.guardado(), antes)\n", "")}, "== Tus pruebas"),
    "sin la de quien puede": ({**final, T: sin(rutas, "test_quien_puede_llega")}, None),
    "sin comparar la matriz": ({**final, T: sin(rutas, "test_la_matriz_nombra_todas_las_rutas")}, "== Tus pruebas"),
    "sin las rutas sin número": ({**final, T: sin(rutas, "test_las_rutas_sin_numero_no_traen_lo_ajeno")}, "== Tus pruebas"),
    "sin la del buscador": ({**final, T: sin(rutas, "test_solo_marca_lo_que_ya_miramos")}, "== Tus pruebas"),
    "las pruebas del asistente": ({**final, T: debil}, "== Tus pruebas"),
    "una que falla": ({**final, T: cambiar(rutas, "status_code, 404", "status_code, 403")}, "== Tus pruebas"),
}


def caso_acepta(i, nombre, archivos):
    codigo, texto = verificar(armar(f"acepta{i}", archivos))
    return codigo == 0, f"acepta: {nombre}", texto


def caso_rechaza(i, nombre, archivos, donde):
    codigo, texto = verificar(armar(f"rechaza{i}", archivos))
    if donde is None:  # la del aviso ya cuida a la dueña del comprobante: es válida así
        return codigo == 0, f"acepta: {nombre}, porque la del aviso cubre a la dueña", texto
    partes = dict(zip(("app", "== El buscador", "== Tus pruebas"), re.split(r"(?m)^(?=== (?:El busc|Tus pru))", texto)))
    return codigo == 1 and "FALLA" in partes.get(donde, ""), f"rechaza: {nombre}", texto


# --- fallas.py ---
def cargar(nombre):
    definicion = importlib.util.spec_from_file_location(nombre, lab / f"{nombre}.py")
    modulo = importlib.util.module_from_spec(definicion)
    sys.modules[nombre] = modulo
    definicion.loader.exec_module(modulo)
    return modulo


fallas, banco = cargar("fallas"), cargar("banco")

# La aplicación arreglada del ensayo es la misma que publica la solución.
(tmp / "referencia").mkdir()
fallas.armar_taller(tmp / "referencia", [], banco)
for archivo in (R, L, "taller/facturas.py", "taller/__init__.py"):
    pedir((tmp / "referencia" / archivo).read_text("utf-8") == final[archivo], f"la referencia coincide con la solución: {archivo}")


def caso_banco(grupo, elegidas):
    """Con esas fallas puestas, las sondas ven esas y ninguna otra, y el uso común anda."""
    nombre = f"banco-{grupo}-" + "-".join(f.id for f in elegidas)
    carpeta = armar(nombre, {k: v for k, v in final.items() if not k.startswith("taller/")})
    fallas.armar_taller(carpeta, elegidas, banco)
    dato = fallas.pedir(carpeta, grupo)
    bien = sorted(dato["abiertas"]) == sorted(f.id for f in elegidas) and not dato["roto"]
    del_equipo = fallas.pedir(carpeta, "pruebas")
    return bien and not del_equipo["malas"], f"banco, {grupo}: {', '.join(f.id for f in elegidas) or 'ninguna'}", f"{dato}\n{del_equipo}"


def poner(nombre, *opciones, semilla="ejemplo-2"):
    """Lo mismo que «fallas.py poner», con una semilla conocida."""
    orden = ("import runpy, sys, pathlib; f = runpy.run_path(sys.argv[1]);"
             "f['poner'](pathlib.Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5])")
    grupo, idioma = "evaluacion" if "--evaluacion" in opciones else "practica", "en" if "--en" in opciones else "es"
    codigo, texto = correr(tmp / "final", "-c", orden, lab / "fallas.py", tmp / nombre, grupo, idioma, semilla)
    pedir(codigo == 0, f"poner arma {nombre}", texto)
    return tmp / nombre, texto


def comparar(carpeta):
    return correr(carpeta, lab / "fallas.py", "comparar", ".")


def arreglar(carpeta, ids):
    for falla in banco.PRACTICA:
        if falla.id in ids:
            fallas.cambiar(carpeta, [(archivo, nuevo, viejo) for archivo, viejo, nuevo in falla.cambios])


ensayo, texto = poner("ensayo16")
mostrar("parte 5, poner", texto)
pedir(not any(a.name in ("banco.py", "fallas.py") for a in ensayo.rglob("*")), "el ensayo no lleva las respuestas")
codigo, texto = correr(ensayo, "-m", "unittest", "discover", "-s", "pruebas")
pedir(codigo == 0, "las pruebas de antes pasan con las cinco fallas puestas", texto)
mostrar("parte 5, las pruebas de antes", resumir(texto))
codigo, texto = comparar(ensayo)
pedir(codigo == 2 and "informe.md está como vino" in texto, "comparar espera el informe", texto)
with (ensayo / "informe.md").open("a", encoding="utf-8") as informe:
    informe.write("Encontré algo.\n")
codigo, texto = comparar(ensayo)
pedir(codigo == 1 and texto.count("sigue abierta") == 5 and texto.count("no la detectan") == 5, "comparar, sin arreglar nada", texto)
P_ENSAYO = bloque(S, "class Ensayo")
(ensayo / "pruebas" / "test_ensayo.py").write_text(P_ENSAYO, "utf-8")
codigo, texto = correr(ensayo, "-m", "unittest", "discover", "-s", "pruebas")
mostrar("parte 5, las pruebas nuevas antes", resumir(texto))
# Se arreglan tres, a mano como lo haría quien estudia; quedan la del origen y la de la foto.
salir = bloque(S, "def salir")
ingreso = ensayo / "taller" / "ingreso.py"
ingreso.write_text(con_funcion(ingreso.read_text("utf-8"), salir), "utf-8")
arreglar(ensayo, ("comentarios", "costo"))
codigo, texto = comparar(ensayo)
mostrar("parte 5, comparar", texto)
pedir(codigo == 0, "comparar acepta tres arregladas y con prueba")

# Un juego de pruebas que detecta todo: usa las mismas sondas del banco.
SONDAS = '''import importlib.util
import sys
import unittest

from apoyo import Taller

definicion = importlib.util.spec_from_file_location("banco", {ruta!r})
banco = importlib.util.module_from_spec(definicion)
sys.modules["banco"] = banco
definicion.loader.exec_module(banco)


class Sondas(unittest.TestCase):
    def test_ninguna_abierta(self):
        for falla in banco.GRUPOS[{grupo!r}]:
            with self.subTest(falla.id):
                self.assertFalse(banco.intentar(falla.sonda, Taller, True))
'''


def caso_comparar(nombre, opciones, semilla, grupo):
    carpeta, _ = poner(nombre, *opciones, semilla=semilla)
    ids = [f.id for f in banco.GRUPOS[grupo]]
    shutil.rmtree(carpeta / "taller")
    fallas.armar_taller(carpeta, [], banco)
    (carpeta / "pruebas" / "test_sondas.py").write_text(SONDAS.format(ruta=str(lab / "banco.py"), grupo=grupo), "utf-8")
    with (carpeta / "informe.md").open("a", encoding="utf-8") as informe:
        informe.write("Algo.\n")
    codigo, texto = comparar(carpeta)
    total = "Fixed and with a test that detects them: 5 of 5." if "--en" in opciones else "la detectan"
    return codigo == 0 and total in texto and "no la detectan" not in texto, f"comparar: {nombre}, {len(ids)} en el grupo", texto


# El ensayo trae la aplicación de referencia: con garantia sin reescribir y con la factura.
def en_el_ensayo(nombre, archivos):
    armar(nombre, archivos)
    correr(tmp / nombre, lab / "fallas.py", "poner", tmp / f"{nombre}-ensayo")
    return correr(tmp / f"{nombre}-ensayo", "-m", "unittest", "discover", "-s", "pruebas")


codigo, texto = en_el_ensayo("reescrita", garantia_comun)
pedir(codigo == 1 and "failures=1" in texto and "('reparaciones.py', 'garantia')" in texto,
      "ensayo: garantia reescrita y sin aceptar, el buscador la marca", texto)
codigo, texto = en_el_ensayo("reescrita-aceptada", {**garantia_comun, "pruebas/test_rutas.py": rutas})
pedir(codigo == 0, "ensayo: garantia sumada a ACEPTADAS, pasan todas", texto)
codigo, texto = en_el_ensayo("sin-factura", verde)
pedir(codigo == 1 and "failures=1" in texto and "test_la_matriz_nombra" in texto,
      "error plantado 8: hace falta el renglón de la factura", texto)
evaluacion, texto = poner("evaluacion16", "--evaluacion", "--en", semilla="otra")
print(texto, (evaluacion / "afirmaciones.md").read_text("utf-8"), sep="\n")
pedir(len((evaluacion / "registro.jsonl").read_text("utf-8").splitlines()) >= 15, "la evaluación trae su registro")
codigo, texto = correr(tmp / "final", lab / "fallas.py", "poner", tmp / "azar")
pedir(codigo == 0 and (tmp / "azar" / ".fallas").exists(), "poner, como lo corre quien estudia", texto)
codigo, texto = correr(tmp / "final", lab / "fallas.py", "poner", tmp / "azar")
pedir(codigo != 0 and "ya existe" in texto, "poner no pisa una carpeta", texto)
codigo, texto = correr(lab, lab / "fallas.py", "poner", tmp / "azar2")
pedir(codigo != 0 and "carpeta de trabajo" in texto, "poner avisa si no es la carpeta de trabajo", texto)

with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as grupo:
    tareas = [grupo.submit(caso_acepta, i, n, a) for i, (n, a) in enumerate(ACEPTA.items())]
    tareas += [grupo.submit(caso_rechaza, i, n, *d) for i, (n, d) in enumerate(RECHAZA.items())]
    for nombre, todas in banco.GRUPOS.items():
        tareas += [grupo.submit(caso_banco, nombre, elegidas) for elegidas in [[], *([f] for f in todas), todas]]
    tareas += [grupo.submit(caso_comparar, *caso) for caso in (
        ("completo-a", (), "a", "practica"), ("completo-b", (), "b", "practica"),
        ("completo-c", ("--evaluacion",), "c", "evaluacion"), ("completo-d", ("--evaluacion", "--en"), "d", "evaluacion"))]
    for tarea in tareas:
        bien, texto, detalle = tarea.result()
        pedir(bien, texto, detalle)
    print("\n--- comparar en inglés, evaluación\n" + tareas[-1].result()[2])

if problemas:
    print("\nPara corregir:")
    for problema in problemas:
        print("-", problema.splitlines()[0])
    sys.exit(1)
print("\nTodo bien.")
