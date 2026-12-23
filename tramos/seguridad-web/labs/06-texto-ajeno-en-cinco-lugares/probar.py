"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador."""
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

from navegador import Navegador

lab, tmp = Path(sys.argv[1]), Path(sys.argv[2])
clase = lab.parent.parent / "clases" / "06-texto-ajeno-en-la-pagina"
inicial = lab / "inicial"
BLOQUE = re.compile(r"^```(?:python|html|js)\n(.*?)^```$", re.M | re.S)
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


print(sys.version, "| Flask", version("flask"), "| Jinja", version("jinja2"), "| Werkzeug", version("werkzeug"))
for archivo in ("lectura-1", "lectura-2", "lectura-3", "practica", "solucion-practica"):
    pedir(BLOQUE.findall(leer(archivo)) == BLOQUE.findall(leer(archivo, ".en")),
          f"{archivo}: mismos programas en ES y EN")

# --- El arreglo publicado, archivo por archivo ---
ORIGINAL = {n: (inicial / "taller" / n).read_text("utf-8") for n in (
    "reparaciones.py", "templates/reparacion.html", "templates/resumen.html", "static/pagina.js")}
RUTAS = bloque("solucion-practica", "def foto_permitida")
PLANTILLA = bloque("solucion-practica", "{% elif reparacion.foto %}")
RESUMEN = bloque("solucion-practica", "{% for renglon in resumen %}")
SCRIPT = bloque("solucion-practica", "renglon.textContent")

# Cada lugar por separado: (archivo, lo que había, lo que va).
FOTO_VIEJA = '{% if reparacion.foto %}\n<p><a href="{{ reparacion.foto }}">Ver la foto</a></p>\n{% endif %}\n'
FOTO_NUEVA = PLANTILLA[PLANTILLA.index("{% if foto %}"):PLANTILLA.index("{% endif %}") + len("{% endif %}\n")]
PAGINA_VIEJA = ORIGINAL["reparaciones.py"][ORIGINAL["reparaciones.py"].index("def pagina("):
                                           ORIGINAL["reparaciones.py"].index("def resumir(")]
IMPORT, _, RUTAS_CUERPO = RUTAS.partition("\n\n\n")
IMPORT, ESQUEMAS = IMPORT.split("\n\n")
RUTAS_CUERPO = RUTAS_CUERPO.rstrip("\n") + "\n\n\n"
LUGARES = {
    "titulo": [("templates/reparacion.html", "{{ reparacion.titulo | safe }}", "{{ reparacion.titulo }}")],
    "apellido": [("templates/reparacion.html", "value={{ reparacion.apellido }}", 'value="{{ reparacion.apellido }}"')],
    "foto y equipo": [
        ("templates/reparacion.html", FOTO_VIEJA, FOTO_NUEVA),
        ("templates/reparacion.html", "{{ datos | safe }}", "{{ datos | tojson }}"),
        ("reparaciones.py", "import json\n", IMPORT + "\n"),
        ("reparaciones.py", '# Qué reparaciones ve cada rol.', ESQUEMAS + "\n\n# Qué reparaciones ve cada rol."),
        ("reparaciones.py", PAGINA_VIEJA, RUTAS_CUERPO)],
    "comentario": [("static/pagina.js", "renglon.innerHTML", "renglon.textContent")],
    "resumen": [("reparaciones.py", 'return "<br>".join(renglones)', "return renglones"),
                ("templates/resumen.html", "<p>{{ resumen | safe }}</p>\n", RESUMEN)],
}
SOLO_FOTO = [("templates/reparacion.html", FOTO_VIEJA, FOTO_VIEJA.replace(
    "{% if reparacion.foto %}", "{% if (reparacion.foto or '').startswith(('https://', 'http://')) %}"))]
SOLO_EQUIPO = [("templates/reparacion.html", "{{ datos | safe }}",
                "{numero: {{ reparacion.id }}, equipo: {{ reparacion.equipo | tojson }}}")]
BUENA = [c for cambios in LUGARES.values() for c in cambios]
for renglon in ("<h1>{{ reparacion.titulo }}</h1>", 'value="{{ reparacion.apellido }}"', "{{ datos | tojson }}"):
    pedir(renglon in PLANTILLA, f"la solución publica {renglon}")
pedir(SCRIPT.strip() in cambiar(ORIGINAL["static/pagina.js"], "renglon.innerHTML", "renglon.textContent"),
      "el renglón de pagina.js es el publicado")

PRUEBAS = bloque("solucion-practica", "def test_el_titulo_se_ve_como_texto")
BASE_PRUEBAS = (inicial / "pruebas" / "test_salida.py").read_text("utf-8")


def pruebas(cuerpo):
    return cambiar(BASE_PRUEBAS, "    # Escribí acá tus pruebas.\n", cuerpo)


def armar(nombre, cambios=(), prueba=None):
    carpeta = tmp / nombre
    shutil.copytree(inicial, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    for archivo, viejo, nuevo in cambios:
        camino = carpeta / "taller" / archivo
        camino.write_text(cambiar(camino.read_text("utf-8"), viejo, nuevo), "utf-8")
    if prueba:
        texto = prueba if prueba.startswith("import nada") else pruebas(prueba)
        if "json." in prueba:
            texto = "import json\n" + texto
        (carpeta / "pruebas" / "test_salida.py").write_text(texto, "utf-8")
    return carpeta


def unittest(carpeta):
    return correr(carpeta, "-m", "unittest", "discover", "-s", "pruebas")


def sin_tiempo(salida):
    return re.sub(r"^(Ran \d+ tests?) in .*$", r"\1", salida, flags=re.M)


# --- Partes 1 a 5 ---
vieja, buena = armar("vieja"), armar("buena", BUENA, PRUEBAS)
mostrar("explorar.py, como viene", correr(vieja, "explorar.py"))
pedir(unittest(vieja).rstrip().endswith("OK"), "las tres pruebas que trae la práctica pasan")
rojo = sin_tiempo(unittest(armar("rojo", prueba=PRUEBAS)))
print("\n--- antes.txt entero\n" + rojo)
mostrar("antes.txt, los renglones que importan",
        "".join(re.findall(r"^(?:FAIL|ERROR|AssertionError|Ran|OK).*\n|^FAILED.*\n", rojo, re.M)))
pedir("ERROR" not in rojo, "antes del arreglo fallan por comparación")
mostrar("despues.txt", sin_tiempo(unittest(buena)))
# «Rompelo»: qué pruebas se enteran si vuelve cada falla.
for lugar, esperadas in {"titulo": {"test_el_titulo_se_ve_como_texto", "test_los_textos_comunes_se_ven_igual"},
                         "comentario": set()}.items():
    rota = unittest(armar(f"rota_{lugar}", [c for l, cs in LUGARES.items() if l != lugar for c in cs], PRUEBAS))
    fallan = set(re.findall(r"^(?:FAIL|ERROR): (\w+)", rota, re.M))
    pedir(fallan == esperadas and "Ran 9 tests" in rota, f"si vuelve la falla de {lugar}, fallan {sorted(esperadas)}")
mostrar("explorar.py, con el arreglo", correr(buena, "explorar.py"))
texto = (inicial / "borrar_no_alcanza.py").read_text("utf-8")
EJEMPLOS = bloque("solucion-practica", "EJEMPLOS = {")
corte = texto.index("EJEMPLOS = {"), texto.index("}\n", texto.index("EJEMPLOS = {")) + 2
(vieja / "borrar_no_alcanza.py").write_text(texto[:corte[0]] + EJEMPLOS + texto[corte[1]:], "utf-8")
mostrar("borrar_no_alcanza.py", correr(vieja, "borrar_no_alcanza.py"))


# --- Lecturas y parte 6: las plantillas sueltas, con el mismo Jinja ---
def plantilla(texto, **datos):
    from flask import Flask, render_template_string
    with Flask("suelta").app_context():
        return render_template_string(texto, **datos)


pedir(plantilla("<h1>{{ t }}</h1>", t="Cambiar <b>vidrio</b>") + "\n" == bloque("lectura-1", "&lt;b&gt;vidrio"),
      "lectura 1: el título escapado")
perfil = {"apodo": "Sol Vega", "sitio": "https://sol.example", "aviso": 'Cancha 2 "techada" </script>'}
suelta = plantilla(bloque("lectura-2", "perfil.apodo"), perfil=perfil)
print("\n--- lectura 2\n" + suelta)
pedir('"Cancha 2 \\"techada\\" \\u003c/script\\u003e"' in suelta, "lectura 2: tojson no deja salir </script>")

espacio = {}
exec(bloque("practica", "def limpiar"), espacio)
AVISO = {"titulo": "Truco & retruco", "sitio": "JavaScript:void(0)", "correo": "sol@club.example"}
salida = plantilla(bloque("practica", "aviso.titulo"), aviso=AVISO, limpiar=espacio["limpiar"], sugerencia="Va <b>bien</b>.")
mostrar("parte 6", salida.rstrip("\n") + "\n")
pedir(espacio["limpiar"]("javajavascript:script:void(0)") == "javascript:void(0)", "parte 6: borrar deja otro esquema armado")


# --- Lo que hace el navegador ---
RAIZ = "http://127.0.0.1:8018"


def usar_taller(carpeta, tarea):
    proceso = subprocess.Popen([sys.executable, "-X", "utf8", "-u", "servir.py"], cwd=carpeta, text=True,
                               encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    try:
        clave, paginas, renglon = None, {}, proceso.stdout.readline()
        while "Running on" not in renglon and proceso.poll() is None:
            partes = renglon.split()
            if partes[:1] == ["carla"]:
                clave = partes[1]
            elif len(partes) == 2 and partes[1].startswith(RAIZ):
                paginas[partes[0]] = partes[1]
            renglon = proceso.stdout.readline()
        pedir(RAIZ in renglon and clave and len(paginas) == 5, "servir.py escucha en 127.0.0.1:8018 y trae cinco páginas")
        # Que el registro de pedidos no llene la salida del proceso.
        ThreadPoolExecutor(1).submit(proceso.stdout.read)
        return tarea(clave, paginas)
    finally:
        proceso.terminate()
        proceso.wait(20)


def mirar(nav, arreglada):
    nombre = nav.nombre

    def tarea(clave, paginas):
        print(f"     {nombre} {nav.version}")
        nav.abrir(RAIZ + "/ingresar")
        nav.escribir("input[name=nombre]", "carla")
        nav.escribir("input[name=clave]", clave)
        nav.tocar("form button")
        for _ in range(50):
            if nav.titulo() == "Reparaciones":
                break
            time.sleep(0.1)

        def titulo_despues():
            limite = time.time() + 2.5
            while time.time() < limite and nav.titulo() != "cambiado":
                time.sleep(0.1)
            return nav.titulo()

        visto = {}
        for lugar, direccion in paginas.items():
            nav.abrir(direccion)
            if lugar == "apellido":
                antes = nav.titulo()
                nav.tocar("input[name=apellido]")
                pedir(antes != "cambiado", f"{nombre}: en apellido no cambia nada hasta tocar el campo")
            if lugar == "foto":
                if nav.correr("return [...document.querySelectorAll('a')].some(a => a.textContent === 'Ver la foto')"):
                    nav.correr("[...document.querySelectorAll('a')].find(a => a.textContent === 'Ver la foto').id = 'foto'")
                    nav.tocar("#foto")
                else:
                    visto[lugar] = "no hay enlace"
                    continue
            visto[lugar] = titulo_despues()
            if arreglada and lugar == "comentario":
                pedir("<img src=x" in nav.correr("return document.querySelector('#comentarios li').textContent"),
                      f"{nombre}: con el arreglo el comentario se lee entero")
            if arreglada and lugar == "equipo":
                pedir("</script><script>" in nav.correr("return document.querySelector('#etiqueta').textContent"),
                      f"{nombre}: con el arreglo la etiqueta se lee entera")
        nav.abrir(RAIZ + "/resumen")
        visto["resumen"] = titulo_despues()
        nav.abrir(RAIZ + "/reparaciones/2")
        campo = nav.correr("return document.querySelector('input[name=apellido]').value")
        visto["De la Fuente"] = f"se lee «{campo}»"
        # La variante del título, cargada como comentario.
        nav.escribir("textarea", "<script>document.title = 'cambiado'</script>")
        nav.correr("document.querySelector('textarea').form.querySelector('button').id = 'comentar'")
        nav.tocar("#comentar")
        for _ in range(50):
            if nav.correr("return document.querySelectorAll('#comentarios li').length"):
                break
            time.sleep(0.1)
        visto["variante del título en un comentario"] = titulo_despues()
        pedir(nav.correr("return document.querySelectorAll('#comentarios li').length") == 1,
              f"{nombre}: el comentario quedó en la lista")
        return visto
    return tarea


vistos = {}
# Un navegador nuevo por corrida. Chrome y Firefox arrancan a la vez, que es lo que más tarda.
for carpeta, arreglada in ((vieja, False), (buena, True)):
    with ThreadPoolExecutor(2) as grupo:
        abiertos = {nombre: grupo.submit(Navegador, nombre) for nombre in ("chrome", "firefox")}
    try:
        for nombre, abierto in abiertos.items():
            try:
                vistos.setdefault(nombre, []).append(usar_taller(carpeta, mirar(abierto.result(), arreglada)))
            except FileNotFoundError:
                print(f"aviso: no hay {nombre} con su programa WebDriver. Esa parte no se probó.")
                vistos.pop(nombre)
    finally:
        for abierto in abiertos.values():
            if not abierto.exception():
                abierto.result().cerrar()
tablas = []
for nombre, (antes, despues) in vistos.items():
    tablas.append("".join(f"{lugar}: {antes[lugar]} -> {despues[lugar]}\n" for lugar in antes))
    print(f"\n--- {nombre}\n{tablas[-1]}", end="")
if tablas:
    pedir(len(set(tablas)) == 1, "los navegadores probados muestran lo mismo")
    mostrar("título de la página, antes y después del arreglo", tablas[0])


# --- El verificador ---
def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], text=True, encoding="utf-8",
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=600)
    return r.returncode, r.stdout


def verificar_varias(carpetas):
    with ThreadPoolExecutor(4) as grupo:
        return list(grupo.map(verificar, carpetas))


codigo, salida = verificar(buena)
print(f"\n--- check.sh\n{salida}", end="")
pedir(codigo == 0, "check.sh acepta la solución")
mostrar("check.sh, tus pruebas", salida[salida.index("== Tus pruebas"):])


def sin(*lugares):
    return [c for lugar, cambios in LUGARES.items() if lugar not in lugares for c in cambios]


T, J, P = "templates/reparacion.html", "static/pagina.js", "reparaciones.py"
SIN_FE = sin("foto y equipo")
ACEPTA = {
    "comillas simples": sin("apellido") + [(T, "value={{ reparacion.apellido }}", "value='{{ reparacion.apellido }}'")],
    "la lista de esquemas en la plantilla y un objeto con tojson": SIN_FE + SOLO_FOTO + SOLO_EQUIPO,
    "json.dumps con < escapado": SIN_FE + SOLO_FOTO + [
        (P, 'ensure_ascii=False)\n', 'ensure_ascii=False).replace("<", "\\\\u003c")\n')],
    "append con el texto": sin("comentario") + [(J, "renglon.innerHTML = ", "renglon.append("),
                                               (J, "comentario.texto;", "comentario.texto);")],
    "vaciar la lista y usar innerText": sin("comentario") + [
        (J, "renglon.innerHTML", "renglon.innerText"),
        (J, "  for (const", '  lista.innerHTML = "";\n  // Antes: renglon.innerHTML\n  for (const')],
    "Markup con <br>": sin("resumen") + [
        (P, 'return "<br>".join', 'from markupsafe import Markup\n    return Markup("<br>").join'),
        ("templates/resumen.html", "resumen | safe", "resumen")],
}
vistas = verificar_varias([armar(f"acepta{i}", cambios, PRUEBAS) for i, cambios in enumerate(ACEPTA.values())])
for nombre, (codigo, texto) in zip(ACEPTA, vistas):
    pedir(codigo == 0, f"acepta: {nombre}" + ("" if codigo == 0 else "\n" + texto))

BORRAR = '.replace("<script", "")'
MAL_APP = {
    "sin arreglo": [],
    "falta el título": sin("titulo"),
    "falta el apellido": sin("apellido"),
    "falta la foto": SIN_FE + SOLO_EQUIPO,
    "falta el equipo": SIN_FE + SOLO_FOTO,
    "falta el comentario": sin("comentario"),
    "falta el resumen": sin("resumen"),
    "borrar <script del título": sin("titulo") + [
        (T, "{{ reparacion.titulo | safe }}", "{{ reparacion.titulo | replace('<script', '') | safe }}")],
    "borrar etiquetas del título": sin("titulo") + [(T, "titulo | safe", "titulo | striptags")],
    "bloquear javascript:": SIN_FE + SOLO_EQUIPO + [
        (T, "{% if reparacion.foto %}", "{% if reparacion.foto and not reparacion.foto.startswith('javascript:') %}")],
    "sin ningún enlace": SIN_FE + SOLO_EQUIPO + [(T, FOTO_VIEJA, "")],
    "equipo escapado para HTML": SIN_FE + SOLO_FOTO + [
        (T, "{{ datos | safe }}", '{"numero": {{ reparacion.id }}, "equipo": "{{ reparacion.equipo }}"}')],
    "tojson de un texto ya armado": SIN_FE + SOLO_FOTO + [(T, "datos | safe", "datos | tojson")],
    "insertAdjacentHTML": sin("comentario") + [(J, "renglon.innerHTML = ", 'renglon.insertAdjacentHTML("beforeend", '),
                                               (J, "comentario.texto;", "comentario.texto);")],
    "comentario escapado en el servidor": sin("comentario") + [
        (P, "jsonify([dict(fila)", 'jsonify([{**fila, "texto": str(__import__("markupsafe").escape(fila["texto"]))}')],
    "sin mostrar el comentario": sin("comentario") + [(J, '    renglon.innerHTML = comentario.nombre + ": " + comentario.texto;\n', "")],
    "resumen con <br> a la vista": sin("resumen") + [("templates/resumen.html", "resumen | safe", "resumen")],
    "escapar al guardar": BUENA + [
        (P, 'valores = {campo: request.form.get(campo, "").strip()',
         'valores = {campo: str(__import__("markupsafe").escape(request.form.get(campo, "").strip()))')],
}
vistas = verificar_varias([armar(f"app{i}", cambios, PRUEBAS) for i, cambios in enumerate(MAL_APP.values())])
for nombre, (codigo, texto) in zip(MAL_APP, vistas):
    seccion = texto.split("== Tus pruebas")[0]
    falla = "FALLA" in seccion and "no se pudo usar" not in seccion
    pedir(codigo == 1 and falla, f"rechaza la aplicación: {nombre}" + ("" if codigo == 1 and falla else "\n" + texto))
    print("".join("        " + r + "\n" for r in seccion.splitlines() if r.startswith("FALLA")), end="")


def quitar(*nombres):
    texto = PRUEBAS
    for nombre in nombres:
        texto, veces = re.subn(rf"    def {nombre}\(self\):\n(?:        .*\n|\n)+?(?=    def |\Z)", "", texto)
        assert veces == 1, nombre
    return texto


MAL_PRUEBAS = {
    "solo el control": ("\n", 6),
    "sin la del título ni la de textos comunes": (quitar("test_el_titulo_se_ve_como_texto", "test_los_textos_comunes_se_ven_igual"), 2),
    "sin la del apellido ni la de textos comunes": (quitar("test_el_apellido_queda_entero", "test_los_textos_comunes_se_ven_igual"), 1),
    "sin la de la foto": (quitar("test_la_foto_solo_enlaza_esquemas_permitidos"), 1),
    "sin la del equipo": (quitar("test_el_equipo_no_cierra_el_script"), 1),
    "sin la del resumen": (quitar("test_el_resumen_del_agente_es_texto"), 1),
    "prueba que falla con el arreglo": (PRUEBAS + "\n    def test_mala(self):\n        self.fail()\n", 1),
    "archivo con un error": ("import nada_que_exista\n", 1),
}
vistas = verificar_varias([armar(f"pruebas{i}", BUENA, prueba) for i, (prueba, _) in enumerate(MAL_PRUEBAS.values())])
for (nombre, (_, cuantas)), (codigo, texto) in zip(MAL_PRUEBAS.items(), vistas):
    bien = codigo == 1 and texto.endswith(f"Para revisar: {cuantas}.\n") and "FALLA" not in texto.split("== Tus pruebas")[0]
    pedir(bien, f"rechaza las pruebas: {nombre}" + ("" if bien else "\n" + texto))

if problemas:
    print("\nPara corregir:")
    for problema in problemas:
        print("-", problema.splitlines()[0])
    sys.exit(1)
print("\nTodo bien.")
