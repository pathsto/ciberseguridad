"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Prueba el código que publican los textos de clases/08-pruebas-que-fallan, sin copiarlo
acá, y compara las salidas publicadas con las de esta corrida.
Uso, con el Python del entorno: mantenimiento.py <orden> [argumentos]. Lo llama probar.sh.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CLASE = AQUI.parents[1] / "clases/08-pruebas-que-fallan"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
ENTORNO = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8", "NO_COLOR": "1"}
FINALES = (".md", ".en.md")

TABLA = """\
1 | test_lista | test_lista | test_lista
2 | test_envio_valido | test_envio_valido | test_envio_valido
3 | test_envio_sin_titulo | test_envio_sin_titulo | test_envio_sin_titulo, test_envio_con_otro_sector
4 | ninguna | ninguna | ninguna
5 | test_envio_valido | test_envio_valido | test_envio_valido
6 | test_envio_sin_titulo | ninguna | test_envio_con_otro_sector
"""


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def bloques(archivo, lenguaje):
    texto = (CLASE / archivo).read_text(encoding="utf-8")
    return re.findall(rf"```{lenguaje}\n(.*?)```", texto, re.S)


def python(carpeta, *argumentos):
    p = subprocess.run([sys.executable, "-B", *argumentos], cwd=carpeta, env=ENTORNO, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True, encoding="utf-8")
    return p.returncode, p.stdout


def limpiar(salida, carpeta):
    """Sin la ruta de la carpeta temporal, y con los tiempos siempre iguales."""
    for ruta in {str(carpeta), str(Path(carpeta).resolve())}:
        salida = salida.replace(ruta + "/", "")
    salida = re.sub(r"(?<=in )[0-9.]+s", "0.000s", salida)
    return "\n".join(renglon.rstrip() for renglon in salida.strip().splitlines())


def exigir_salida(nombre, salida, archivos):
    """La salida tiene que estar, igual salvo los tiempos, en cada archivo."""
    print(f"--- {nombre}\n{salida}")
    mal = [a for a in archivos if salida not in re.sub(r"(?<=in )[0-9.]+s", "0.000s", (CLASE / a).read_text(encoding="utf-8"))]
    for archivo in mal:
        print(f"^^^ NO COINCIDE con {archivo}")
    return not mal


def fallan(carpeta):
    """Los nombres de las pruebas que no pasan en esa carpeta."""
    codigo, salida = python(carpeta, "-m", "unittest")
    nombres = re.findall(r"^(?:FAIL|ERROR): (\S+)", salida, re.M)
    if bool(codigo) != bool(nombres):
        falla(salida)
    return sorted(set(nombres)), salida


def resolver(archivo="solucion-practica.md", completas=True):
    """Pone en trabajo/ las pruebas publicadas y la tabla."""
    preparacion, tres, otra = bloques(archivo, "python")[:3]
    texto = (AQUI / "inicial/test_arreglos.py").read_text(encoding="utf-8")
    texto, veces = re.subn(r" {8}# Escribí acá tres líneas.*?self\.cliente\.\n", lambda _: preparacion, texto, flags=re.S)
    nuevas = tres + ("\n" + otra if completas else "")
    texto, otras = re.subn(r"    # Escribí acá tus pruebas.*\n", lambda _: nuevas, texto)
    if (veces, otras) != (1, 1):
        falla("no encontré dónde poner las pruebas")
    (TRABAJO / "test_arreglos.py").write_text(texto, encoding="utf-8")
    tabla = TRABAJO / "cambios.txt"
    comentarios = [r for r in tabla.read_text(encoding="utf-8").splitlines(True) if r.startswith("#")]
    tabla.write_text("".join(comentarios) + TABLA, encoding="utf-8")


def laboratorio(*argumentos, trabajo=TRABAJO):
    p = subprocess.run([sys.executable, "-B", AQUI / "laboratorio.py", *argumentos], cwd=trabajo,
                       env={**ENTORNO, "TRABAJO": str(trabajo)}, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, encoding="utf-8")
    return p.returncode, p.stdout


def practica():
    """Hace las partes 2 a 5 con las pruebas publicadas y compara cada salida."""
    bien = True
    textos = ["practica.md", "practica.en.md"]
    antes = laboratorio("huella")[1].strip()
    resolver(completas=False)
    codigo, salida = python(TRABAJO, "-m", "unittest", "-v")
    bien &= exigir_salida("las tres, sin cambios", limpiar(salida, TRABAJO), textos)
    esperado = {1: ["test_lista"], 2: ["test_envio_valido"], 3: ["test_envio_sin_titulo"], 4: [], 5: ["test_envio_valido"], 6: []}
    for numero, nombres in esperado.items():
        codigo, aviso = laboratorio("cambio", str(numero))
        orden = aviso.strip().splitlines()[-1].split()
        if codigo or orden[0] != "python":
            falla(aviso)
        codigo, salida = python(TRABAJO, *orden[1:])
        obtenido = re.findall(r"^(?:FAIL|ERROR): (\S+)", salida, re.M)
        if obtenido != nombres or bool(codigo) != bool(nombres):
            falla(f"cambio {numero}: {salida}")
        if numero in (2, 3, 6):
            bien &= exigir_salida(f"cambio {numero}, primera vez", limpiar(salida, TRABAJO), textos)
        else:
            print(f"--- cambio {numero}, primera vez\n{limpiar(salida, TRABAJO)}")
    if laboratorio("revisar")[0] == 0:
        falla("las tres primeras pruebas pasaron la revisión")
    print(laboratorio("revisar")[1])
    resolver()
    codigo, salida = laboratorio("revisar")
    if codigo:
        falla(salida)
    bien &= exigir_salida("revisar", salida.strip(), ["solucion-practica.md", "solucion-practica.en.md"])
    if laboratorio("huella")[1].strip() != antes:
        falla("la base de trabajo cambió")
    bien &= exigir_salida("huella", re.sub(r"\S+$", "", antes).strip(), textos)
    print(antes)
    if not bien:
        falla("hay salidas publicadas que no son las de esta corrida")


def carpeta_con(archivos):
    tmp = tempfile.TemporaryDirectory()
    for nombre, texto in archivos.items():
        (Path(tmp.name) / nombre).write_text(texto, encoding="utf-8")
    return tmp


def cambiar(texto, antes, despues):
    if texto.count(antes) < 1:
        falla(f"no está: {antes!r}")
    return texto.replace(antes, despues)


def comprobar(nombre, archivos, esperado):
    with carpeta_con(archivos) as tmp:
        nombres, salida = fallan(tmp)
        if nombres != sorted(esperado):
            falla(f"{nombre}: se esperaba {esperado} y falló {nombres}\n{salida}")
        print("bien ", nombre, "->", ", ".join(nombres) or "ninguna")
        return limpiar(salida, tmp)


def lecturas():
    bien = True
    for final in FINALES:
        precio, pruebas = bloques("lectura-1" + final, "python")
        archivos = {"precio.py": precio, "test_precio.py": pruebas}
        salida = comprobar("precio", archivos, [])
        bien &= exigir_salida("precio", salida, ["lectura-1" + final])
        descuento = "    if docenas >= 3:\n        total = total - total // 10\n"
        salida = comprobar("sin descuento", {**archivos, "precio.py": cambiar(precio, descuento, "")}, ["test_descuento"])
        bien &= exigir_salida("sin descuento", salida, ["lectura-1" + final])
        comprobar("más de tres", {**archivos, "precio.py": cambiar(precio, ">= 3", "> 3")}, [])
        comprobar("importe", {**archivos, "precio.py": cambiar(precio, "total", "importe")}, [])
        app, clase = bloques("lectura-2" + final, "python")[:2]
        incompleta = bloques("lectura-2" + final, "python")[2]
        completa = incompleta + bloques("solucion-practica" + final, "python")[-1]
        guardar = re.search(r"        with closing.*?commit\(\)\n", app, re.S)[0]
        control = re.search(r"        if not nombre:.*?\n.*?\n", app)[0]
        antes = cambiar(app, control + guardar, guardar + control)
        for nombre, codigo, prueba, esperado in (
                ("encargos", app, completa, []), ("sin commit", cambiar(app, "            base.commit()\n", ""), completa, ["test_anota"]),
                ("guarda antes, incompleta", antes, incompleta, []), ("guarda antes, completa", antes, completa, ["test_sin_nombre"])):
            comprobar(nombre, {"encargos.py": codigo, "test_encargos.py": clase + "\n" + prueba}, esperado)
    if not bien:
        falla("hay salidas de las lecturas que no son las de esta corrida")


def notas():
    """Las nueve notas del error plantado, sobre prestamos/."""
    programa = (AQUI / "prestamos/prestamos.py").read_text(encoding="utf-8")
    pruebas = (AQUI / "prestamos/test_prestamos.py").read_text(encoding="utf-8")
    for final in FINALES:
        funciones, clase = bloques("error" + final, "python")
        if funciones not in programa or clase not in pruebas:
            falla(f"error{final} no muestra el código de prestamos/")
    control = '    if dias < 1 or dias > 21:\n        raise ValueError("Entre 1 y 21 días.")\n'
    guardar = ('    base.execute("INSERT INTO prestamos (libro, socio, dias) VALUES (?, ?, ?)", (libro, socio, dias))\n'
               "    base.commit()\n")
    todas = ["test_prestar", "test_no_presta_de_mas", "test_devolver"]
    casos = [
        ("1", "dias > 21", "dias > 30", []),
        ("2", guardar, guardar.replace("    base.commit()\n", ""), []),
        ("3", ' WHERE libro = ?", (libro,))', '")', []),
        ("4", "(libro, socio, dias))\n", "(libro, socio, 1))\n", []),
        ("5", "def prestados", "def libros_de", ["test_prestamos"]),
        ("7", control + guardar, guardar + control, ["test_no_presta_de_mas"]),
        ("8", re.search(r"def devolver.*?commit\(\)\n", programa, re.S)[0], "def devolver(base, libro):\n    pass\n", ["test_devolver"]),
        ("9", "dias < 1 or ", "", []),
    ]
    comprobar("sin cambios", {"prestamos.py": programa, "test_prestamos.py": pruebas}, [])
    for numero, antes, despues, esperado in casos:
        salida = comprobar(f"nota {numero}", {"prestamos.py": cambiar(programa, antes, despues), "test_prestamos.py": pruebas}, esperado)
        if numero == "7" and "['El mapa'] != []" not in salida:
            falla(salida)
    with carpeta_con({"prestamos.py": programa, "test_prestamos.py": pruebas}) as tmp:
        for prueba in todas:  # nota 6: cada una pasa sola, así que no depende del orden
            codigo, salida = python(tmp, "-m", "unittest", f"test_prestamos.PruebasDePrestamos.{prueba}")
            if codigo:
                falla(salida)
        print("bien  nota 6 -> cada una pasa sola")


def taller():
    """La parte 6: los cuatro cambios, con las pruebas de Lorena y con las corregidas."""
    cabeza = "import sqlite3\nfrom contextlib import closing\n\nfrom flask import Flask, redirect, request\n\n\ndef create_app(config):\n    app = Flask(__name__)\n    app.config.update(config)\n\n"
    for final in FINALES:
        ruta, pruebas = bloques("practica" + final, "python")
        app = cabeza + "".join("    " + r if r.strip() else r for r in ruta.splitlines(True)) + "\n    return app\n"
        preparar = bloques("lectura-2" + final, "python")[1].split("    def test_anota")[0]
        preparar = preparar.replace("from encargos", "from taller").replace("CREATE TABLE encargos (nombre TEXT NOT NULL)", "CREATE TABLE turnos (nombre TEXT, bicis INTEGER)")
        preparar = cambiar(preparar, 'return [fila[0] for fila in base.execute("SELECT nombre FROM encargos")]', 'return base.execute("SELECT nombre, bicis FROM turnos").fetchall()')
        clase = preparar + "".join("    " + r if r.strip() else r for r in pruebas.splitlines(True))
        manda, compara = bloques("solucion-practica" + final, "python")[3:5]
        mejor = cambiar(clase, '        respuesta = self.cliente.post("/turnos", data={"bicis": "9"})\n', "    " + manda)
        mejor = cambiar(mejor, "        self.assertEqual(len(self.guardados()), 1)\n", "    " + compara)
        cambios = {
            "sin cambios": (app, [], []),
            "A": (cambiar(app, re.search(r"        if bicis not in.*?\n.*?\n", app)[0], ""), [], ["test_rechaza_nueve_bicis"]),
            "B": (cambiar(app, "int(bicis)", "1"), [], ["test_reserva"]),
            "C": (cambiar(app, "Falta el nombre.", "Escribí tu nombre."), ["test_falta_el_nombre"], ["test_falta_el_nombre"]),
            "D": (cambiar(app, re.search(r"        if not nombre:.*?\n.*?\n", app)[0], ""), ["test_falta_el_nombre"], ["test_falta_el_nombre"]),
        }
        for nombre, (codigo, primero, despues) in cambios.items():
            comprobar(f"taller {nombre}", {"taller.py": codigo, "test_taller.py": clase}, primero)
            comprobar(f"taller {nombre}, corregidas", {"taller.py": codigo, "test_taller.py": mejor}, despues)


T, C = "test_arreglos.py", "cambios.txt"
FILA = '{\n            "titulo": "Portón que no cierra", "detalle": "Queda abierto.", "sector": "Garaje",\n            "estado": "nuevo", "creado_por": 1}'
VALIDAS = {
    "la solución": [],
    "previsión equivocada": [(C, "1 | test_lista |", "1 | ninguna |")],
    "nombres con la clase y sin coma": [(C, "test_envio_sin_titulo, test_envio_con_otro_sector", "PruebasDeArreglos.test_envio_con_otro_sector test_envio_sin_titulo")],
    "none y comillas": [(C, "4 | ninguna | ninguna | ninguna", "4 | none | none | `none`")],
    "sector que falta en lugar de otro": [(T, ', "sector": "Azotea"', "")],
    "guardados con la lista": [(T, f"self.assertEqual(self.guardados(), [{FILA}])",
                                'pagina = self.cliente.get("/arreglos/1").text\n        for dato in ("Portón que no cierra", "Queda abierto.", "Garaje"):\n            self.assertIn(dato, pagina)')],
    "sigue la redirección": [(T, '"sector": "Garaje"})\n        self.assertEqual(respuesta.status_code, 303)',
                              '"sector": "Garaje"}, follow_redirects=True)\n        self.assertEqual(respuesta.history[0].status_code, 303)')],
    "subTest para los rechazos": [
        (T, "    def test_envio_con_otro_sector(self):", "    def test_rechazos(self):\n        for titulo, sector in ((\"\", \"Patio\"), (\"Luz\", \"Azotea\")):\n            with self.subTest(titulo=titulo):\n                r = self.cliente.post(\"/arreglos\", data={\"titulo\": titulo, \"sector\": sector})\n                self.assertEqual((r.status_code, self.guardados()), (422, []))\n\n    def otra(self):"),
        (C, "test_envio_con_otro_sector\n4", "test_rechazos\n4"), (C, "| test_envio_con_otro_sector\n", "| test_rechazos\n")],
    "tearDown en lugar de addCleanup": [(T, "        self.addCleanup(carpeta.cleanup)\n", "        self.carpeta = carpeta\n"),
                                       (T, "    def poner(", "    def tearDown(self):\n        self.carpeta.cleanup()\n\n    def poner(")],
    "una prueba más": [(T, "    def test_lista(self):", "    def test_no_esta(self):\n        self.assertEqual(self.cliente.get(\"/arreglos/99\").status_code, 404)\n\n    def test_lista(self):")],
}
INVALIDAS = {
    "falta el sector": [(T, '"sector": "Azotea"', '"sector": "Patio", "titulo": ""')],
    "solo el código, en el válido": [(T, f"        self.assertEqual(self.guardados(), [{FILA}])\n", "")],
    "solo el título guardado": [(T, f"self.assertEqual(self.guardados(), [{FILA}])", 'self.assertEqual(self.guardados()[0]["titulo"], "Portón que no cierra")')],
    "solo el código, en los rechazos": [(T, "        self.assertEqual(self.guardados(), [])\n", "")],
    "solo la base, en los rechazos": [(T, "        self.assertEqual(respuesta.status_code, 422)\n", "")],
    "solo la base, en el válido": [(T, "        self.assertEqual(respuesta.status_code, 303)\n", "")],
    "lista con un solo estado": [(T, '"cerrado"', '"nuevo"')],
    "atada al nombre interno": [(T, "from base import crear_base\n", "from base import crear_base\nfrom reglas import buscar_errores\n")],
    "usa la base de trabajo": [(T, ', "BASE": self.base}', "}")],
    "sin tablas": [(T, "        crear_base(self.base)\n", "")],
    "nombre que no corre": [(T, "def test_envio_con_otro_sector", "def envio_con_otro_sector")],
    "salteada": [(T, "    def test_lista", '    @unittest.skip("después")\n    def test_lista')],
    "depende de otra": [(T, "    def test_lista(self):", "    visto = []\n\n    def test_a(self):\n        self.visto.append(1)\n\n    def test_b(self):\n        self.assertEqual(self.visto, [1])\n\n    def test_lista(self):")],
    "error de sintaxis": [(T, "def test_lista(self):", "def test_lista(self)")],
    "al final equivocado": [(C, "5 | test_envio_valido | test_envio_valido | test_envio_valido", "5 | test_envio_valido | test_envio_valido | ninguna")],
    "al final incompleto": [(C, "test_envio_sin_titulo, test_envio_con_otro_sector", "test_envio_sin_titulo")],
    "previsto vacío": [(C, "4 | ninguna |", "4 | |")],
    "falta un cambio": [(C, "4 | ninguna | ninguna | ninguna\n", "")],
}


def variante(nombre, cambios, sale):
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = Path(tmp) / "trabajo"
        shutil.copytree(TRABAJO, carpeta, ignore=shutil.ignore_patterns(".venv", "copias"))
        for archivo, antes, despues in cambios:
            ruta = carpeta / archivo
            ruta.write_text(cambiar(ruta.read_text(encoding="utf-8"), antes, despues), encoding="utf-8")
        codigo, salida = laboratorio("revisar", trabajo=carpeta)
    if codigo != sale or (sale and "falta" not in salida):
        falla(f"«{nombre}»: salió con {codigo}\n{salida}")
    motivo = [renglon for renglon in salida.splitlines() if renglon.startswith("falta")]
    return " | ".join(["rechaza" if sale else "acepta ", nombre, *motivo[:1]])


def variantes():
    casos = [(n, c, 0) for n, c in VALIDAS.items()] + [(n, c, 1) for n, c in INVALIDAS.items()]
    with ThreadPoolExecutor(4) as varios:  # cada una en su carpeta: no se pisan
        for renglon in varios.map(lambda caso: variante(*caso), casos):
            print(renglon, flush=True)
    base = TRABAJO / "arreglos.db"
    original = base.read_bytes()
    base.write_bytes(original + b"x")
    codigo, salida = laboratorio("revisar")
    base.write_bytes(original)
    if codigo != 1 or "arreglos.db no es igual" not in salida:
        falla(salida)
    print("rechaza | la base de trabajo cambió")


def preguntas():
    """Los límites de las preguntas que hacen cuentas."""
    rechaza = {tope: [n for n in (4, 20) if not 1 <= n <= tope] for tope in (8, 10, 3)}
    if rechaza != {8: [20], 10: [20], 3: [4, 20]}:
        falla(rechaza)
    if [e for e in range(9, 16) if (e < 12) != (e <= 12)] != [12]:
        falla("rep-2")
    for archivo in CLASE.glob("*.json"):
        json.loads(archivo.read_text(encoding="utf-8"))
    print("bien  las cuentas de rep-2 y final-2")


ORDENES = {"resolver": resolver, "practica": practica, "lecturas": lecturas, "notas": notas, "taller": taller,
           "variantes": variantes, "preguntas": preguntas}

if __name__ == "__main__":
    ORDENES[sys.argv[1]](*sys.argv[2:])
