"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

lab, tmp = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
clase = lab.parent.parent / "clases" / "14-lo-que-instalas-tambien-es-tu-aplicacion"
inicial = lab / "inicial"
BLOQUE = re.compile(r"^ *```(\w+)\n(.*?)^ *```$", re.M | re.S)
problemas = []
# Como quien estudia: sin la configuración de pip de esta máquina.
for clave in [k for k in os.environ if k.startswith(("PIP_", "PYTHON"))]:
    del os.environ[clave]
os.environ.update(PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")


def leer(nombre, sufijo=""):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def bloque(archivo, marca):
    hallados = [b for _, b in BLOQUE.findall(leer(archivo)) if marca in b]
    assert len(hallados) == 1, f"{archivo}: {len(hallados)} bloques con {marca!r}"
    return hallados[0]


def pedir(condicion, texto, detalle=""):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)
        if detalle:
            print(detalle, flush=True)


def mostrar(titulo, salida, archivo="solucion-practica"):
    print(f"\n--- {titulo}\n{salida}--- fin", flush=True)
    for sufijo in ("", ".en"):
        if f"```text\n{salida}```" not in leer(archivo, sufijo):
            problemas.append(f"{archivo}{sufijo}.md no trae la salida de «{titulo}»")


print(sys.version)
for archivo in ("lectura-1", "lectura-2", "lectura-3", "practica", "solucion-practica"):
    pedir(BLOQUE.findall(leer(archivo)) == BLOQUE.findall(leer(archivo, ".en")),
          f"{archivo}: mismos bloques en ES y EN")

# Los wheels del repositorio son los que arman las fuentes, y solo uno cambia entre las dos carpetas.
armado = tmp / "armado"
subprocess.run([sys.executable, "-I", str(lab / "fuentes" / "armar.py"), str(armado)], check=True,
               stdout=subprocess.DEVNULL)
for carpeta in ("paquetes", "espejo"):
    ahi = {p.name: p.read_bytes() for p in (inicial / carpeta).iterdir()}
    pedir(ahi == {p.name: p.read_bytes() for p in (armado / carpeta).iterdir()},
          f"{carpeta}/ sale de fuentes/")
HASH = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (inicial / "paquetes").iterdir()}
CAMBIADO = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (inicial / "espejo").iterdir()}
pedir([n for n in sorted(HASH) if HASH[n] != CAMBIADO[n]] == ["taller_textos-1.0.3-py3-none-any.whl"],
      "entre paquetes/ y espejo/ cambia solo taller-textos")

# --- La práctica, como la hace quien estudia ---
t = tmp / "taller14"
shutil.copytree(inicial, t, ignore=shutil.ignore_patterns("__pycache__"))
APP = ("presupuesto.py", "datos/reparacion-6.json")
APP7 = ("presupuesto.py", "datos/reparacion-7.json")
PRUEBAS = ("-m", "unittest", "discover", "-s", "pruebas")


def correr(entorno, *args, carpeta=t):
    python = t / entorno / "bin" / "python" if entorno else sys.executable
    r = subprocess.run([str(python), *args], cwd=carpeta, text=True, encoding="utf-8", timeout=180,
                       stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    salida = re.sub(r"file://\S*/taller14/", "file:///…/taller14/", r.stdout)
    return r.returncode, re.sub(r"^(Ran \d+ tests?) in .*$", r"\1", salida, flags=re.M)


def crear(entorno):
    codigo, salida = correr("", "-m", "venv", entorno)
    pedir(codigo == 0, f"se crea {entorno}", salida)


def instalar(entorno, carpeta, *opciones):
    return correr(entorno, "-m", "pip", "install", "--no-index", "--find-links", carpeta, *opciones,
                  "-r", "requirements.txt")


def error(salida):
    """Desde el renglón de ERROR hasta el final, sin renglones vacíos."""
    return "".join(r + "\n" for r in salida[salida.index("ERROR:"):].splitlines() if r.strip())


def instalados(entorno):
    lista = json.loads(correr(entorno, "-m", "pip", "list", "--format", "json",
                              "--disable-pip-version-check")[1])
    return {p["name"]: p["version"] for p in lista if p["name"].startswith("taller")}


# Parte 1
crear("entorno-revisado")
print(correr("entorno-revisado", "-m", "pip", "--version")[1])
codigo, salida = instalar("entorno-revisado", "paquetes")
pedir(codigo == 0 and len(instalados("entorno-revisado")) == 4, "parte 1: instala los cuatro", salida)
buena = correr("entorno-revisado", *APP)[1]
mostrar("app-revisado", buena)

# Parte 2
crear("entorno-espejo")
codigo, salida = instalar("entorno-espejo", "espejo")
print(salida)
pedir(codigo == 0, "parte 2: pip acepta el paquete cambiado", salida)
mostrar("instala-espejo", "".join(re.findall(r"^(?:Installing collected|Successfully).*\n", salida, re.M)))
mala = correr("entorno-espejo", *APP)[1]
mostrar("app-espejo", mala)
pedir(mala.startswith(buena) and mala.count("\n") == buena.count("\n") + 1, "parte 2: un renglón de más")
codigo, salida = correr("entorno-espejo", *PRUEBAS)
mostrar("pruebas-espejo", salida)
pedir(codigo == 0, "parte 2: las pruebas pasan con el paquete cambiado")
textos = "taller_textos-1.0.3-py3-none-any.whl"
codigo, salida = correr("entorno-revisado", "-m", "pip", "hash", f"paquetes/{textos}", f"espejo/{textos}")
mostrar("hash-textos", salida)

# Parte 3
ORIGINAL = (inicial / "requirements.txt").read_text("utf-8")
COMPLETO = bloque("solucion-practica", "taller-plantillas==2.3.0 \\")
FINAL = bloque("solucion-practica", "taller-plantillas==2.3.1 \\")
TRES = COMPLETO.replace(f" \\\n    --hash=sha256:{HASH[textos]}", "")
pedir(TRES != COMPLETO and TRES.count("--hash") == 3, "parte 3: el archivo con tres hashes")


def escribir(texto):
    (t / "requirements.txt").write_text(texto, "utf-8")


escribir(TRES)
crear("entorno-hash")
codigo, salida = instalar("entorno-hash", "espejo", "--require-hashes")
pedir(codigo != 0 and not instalados("entorno-hash"), "parte 3: con tres hashes no instala nada", salida)
pedir(CAMBIADO[textos] in salida, "parte 3: el mensaje ofrece el hash del archivo cambiado")
mostrar("falta-uno", error(salida))
print("pip list:", correr("entorno-hash", "-m", "pip", "list")[1])
escribir(COMPLETO)
mostrar("requirements-3", COMPLETO)
codigo, salida = instalar("entorno-hash", "espejo", "--require-hashes")
pedir(codigo != 0 and not instalados("entorno-hash"), "parte 3: rechaza el cambiado", salida)
mostrar("rechazo", error(salida))
codigo, salida = instalar("entorno-hash", "paquetes", "--require-hashes")
pedir(codigo == 0 and correr("entorno-hash", *APP)[1] == buena, "parte 3: desde paquetes instala bien", salida)
codigo, salida = instalar("entorno-espejo", "paquetes", "--require-hashes")
pedir(codigo == 0 and correr("entorno-espejo", *APP)[1] == mala, "parte 3: donde ya estaba, no compara", salida)
salida = re.sub(r"(satisfied: \S+) in \S+ (.*)", r"\1 in ./entorno-espejo/lib/… \2", salida)
print(salida)
mostrar("ya-estaba", "".join(re.findall(r"^Requirement already.*\n", salida, re.M)))
codigo, salida = instalar("entorno-espejo", "espejo", "--require-hashes", "--force-reinstall")
pedir(codigo != 0 and "DO NOT MATCH" in salida, "--force-reinstall sí compara", salida)
codigo, salida = instalar("entorno-espejo", "paquetes", "--require-hashes", "--force-reinstall")
pedir(codigo == 0 and correr("entorno-espejo", *APP)[1] == buena, "--force-reinstall repara el entorno", salida)

# Parte 4
hallado = subprocess.run('grep -n "leer(" presupuesto.py entorno-hash/lib/python3*/site-packages/taller_*.py',
                         shell=True, cwd=t, capture_output=True, text=True, encoding="utf-8").stdout
mostrar("grep", re.sub(r"^entorno\S*/", "", hallado, flags=re.M))
pedir(correr("entorno-hash", "-c", "from taller_importes import leer; print(leer('500,00'), leer('-500,00'))")[1]
      == "50000 50000\n", "aviso B: leer descarta el signo")
caso = json.loads((t / "datos" / "reparacion-6.json").read_text("utf-8"))
caso.update(numero=7, nota="¿Cuánto les sale? {repuesto}")
(t / "datos" / "reparacion-7.json").write_text(json.dumps(caso, ensure_ascii=False), "utf-8")
mostrar("app-7-antes", correr("entorno-hash", *APP7)[1])

# Parte 5
PRUEBA = bloque("solucion-practica", "def test_la_nota_no_completa")
MARCA = "    # Escribí acá tu prueba del aviso A.\n"
SUITE = (inicial / "pruebas" / "test_presupuesto.py").read_text("utf-8")
assert SUITE.count(MARCA) == 1


def con_prueba(texto):
    return SUITE.replace(MARCA, texto)


(t / "pruebas" / "test_presupuesto.py").write_text(con_prueba(PRUEBA), "utf-8")
codigo, salida = correr("entorno-hash", *PRUEBAS)
print(salida)
mostrar("antes", "".join(re.findall(r"^(?:FAIL|ERROR|AssertionError|Ran).*\n", salida, re.M)))
NUMERO = COMPLETO.replace("taller-plantillas==2.3.0", "taller-plantillas==2.3.1")
escribir(NUMERO)
crear("entorno-nuevo")
codigo, salida = instalar("entorno-nuevo", "paquetes", "--require-hashes")
pedir(codigo != 0, "parte 5: con el hash viejo no instala")
mostrar("numero-solo", error(salida))
escribir(FINAL)
mostrar("requirements-5", FINAL)
codigo, salida = instalar("entorno-nuevo", "paquetes", "--require-hashes")
pedir(codigo == 0, "parte 5: con el hash nuevo instala", salida)
codigo, salida = correr("entorno-nuevo", *PRUEBAS)
mostrar("despues", salida)
mostrar("app-7-despues", correr("entorno-nuevo", *APP7)[1])
pedir(correr("entorno-nuevo", *APP)[1] == buena, "parte 5: la reparación 6 sale igual")

# El error plantado: copiar Got aprueba el cambiado, y sin la indirecta no instala nada.
def en_nuevo(nombre, texto, carpeta):
    escribir(texto)
    crear(nombre)
    return instalar(nombre, carpeta, "--require-hashes")


codigo, salida = en_nuevo("entorno-got", FINAL.replace(HASH[textos], CAMBIADO[textos]), "espejo")
pedir(codigo == 0 and correr("entorno-got", *APP)[1] == mala, "nota 2: copiar Got aprueba el cambiado", salida)
sin_textos = re.sub(r"taller-textos==.*\n.*\n", "", FINAL)
codigo, salida = en_nuevo("entorno-sin", sin_textos, "paquetes")
pedir(codigo != 0 and "taller-textos" in salida and not instalados("entorno-sin"),
      "nota 6: sin la indirecta no instala nada", salida)


# La lectura 1: pip no compara RECORD con el código. Si esto cambia, hay que corregir la clase.
viejo = tmp / "record-viejo"
shutil.copytree(inicial / "paquetes", viejo)
with zipfile.ZipFile(inicial / "paquetes" / textos) as z, zipfile.ZipFile(inicial / "espejo" / textos) as otro:
    partes = {n: z.read(n) for n in z.namelist()}
    lista = partes["taller_textos-1.0.3.dist-info/RECORD"]
    pedir(lista != otro.read("taller_textos-1.0.3.dist-info/RECORD"), "RECORD: el del espejo está rehecho")
    partes["taller_textos.py"] = otro.read("taller_textos.py")
with zipfile.ZipFile(viejo / textos, "w") as z:
    for ruta, dato in partes.items():
        z.writestr(ruta, dato)
escribir(ORIGINAL)
crear("entorno-record")
codigo, salida = instalar("entorno-record", str(viejo))
pedir(codigo == 0 and correr("entorno-record", *APP)[1] == mala,
      "RECORD: con el código cambiado y la lista vieja, pip instala igual", salida)
codigo, salida = en_nuevo("entorno-record-hash", COMPLETO, str(viejo))
pedir(codigo != 0 and "DO NOT MATCH" in salida and not instalados("entorno-record-hash"),
      "RECORD: con hashes, ese mismo archivo se rechaza", salida)


# --- El verificador ---
def armar(nombre, pedido=FINAL, prueba=PRUEBA, app=None):
    carpeta = tmp / "casos" / nombre
    shutil.copytree(inicial, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    (carpeta / "requirements.txt").write_text(pedido, "utf-8")
    (carpeta / "pruebas" / "test_presupuesto.py").write_text(con_prueba(prueba), "utf-8")
    if app:
        texto = (carpeta / "presupuesto.py").read_text("utf-8")
        assert app[0] in texto
        (carpeta / "presupuesto.py").write_text(texto.replace(*app), "utf-8")
    return carpeta


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], text=True, encoding="utf-8",
                       timeout=600, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


escribir(FINAL)
codigo, salida = verificar(t)
mostrar("check", salida)
pedir(codigo == 0 and salida.endswith("Todo bien.\n"), "acepta la solución, con los entornos al lado")
print("\n--- check.sh con la copia inicial\n" + verificar(armar("inicial", ORIGINAL, MARCA))[1])


def linea(nombre, version, *huellas):
    return f"{nombre}=={version} " + " ".join(f"--hash={h}" for h in huellas) + "\n"


def sha(archivo, tipo="sha256"):
    return f"{tipo}:" + hashlib.new(tipo, (inicial / "paquetes" / archivo).read_bytes()).hexdigest()


ARCHIVOS = {"taller-fechas": "3.10.1", "taller-importes": "1.4.0", "taller-plantillas": "2.3.1", "taller-textos": "1.0.3"}
rueda = {n: f"{n.replace('-', '_')}-{v}-py3-none-any.whl" for n, v in ARCHIVOS.items()}
UNA_LINEA = "".join(linea(n, v, sha(rueda[n])) for n, v in reversed(ARCHIVOS.items()))
SHA512 = "".join(linea(n, v, sha(rueda[n], "sha512")) for n, v in ARCHIVOS.items())
CON_VIEJO = FINAL.replace(HASH[rueda["taller-plantillas"]],
                          HASH[rueda["taller-plantillas"]] + " \\\n    --hash=sha256:"
                          + HASH["taller_plantillas-2.3.0-py3-none-any.whl"])
CORTA = '''    def test_corta(self):
        self.assertNotIn("31.200", presupuesto({**REPARACION, "nota": "{repuesto}"}))
'''
TOTAL = '''    def test_con_total(self):
        self.assertIn("{total}", presupuesto({**REPARACION, "nota": "Son {total}?"}))
'''
IGUAL = '''    def test_entero(self):
        nota = "x {entrega} {repuesto}"
        comun = presupuesto(REPARACION).replace(REPARACION["nota"], nota)
        self.assertEqual(presupuesto(dict(REPARACION, nota=nota)), comun)
'''
VERSION = '''    def test_version(self):
        from importlib.metadata import version
        self.assertEqual(version("taller-plantillas"), "2.3.1")
'''
for nombre, opciones in {
    "todo en una línea y en otro orden, sin --no-index": {"pedido": UNA_LINEA},
    "con --require-hashes adentro del archivo": {"pedido": "--require-hashes\n--no-index\n" + UNA_LINEA},
    "con sha512": {"pedido": SHA512},
    "con el hash de la versión vieja además del nuevo": {"pedido": CON_VIEJO},
    "con --find-links paquetes adentro del archivo": {"pedido": "--find-links paquetes\n" + FINAL},
    "una prueba corta": {"prueba": CORTA},
    "una prueba con otro campo": {"prueba": TOTAL},
    "una prueba que compara el texto entero": {"prueba": IGUAL},
}.items():
    codigo, salida = verificar(armar("b-" + re.sub(r"\W+", "-", nombre), **opciones))
    pedir(codigo == 0, "acepta: " + nombre, salida)

for nombre, (aviso, opciones) in {
    "sin hashes": ("se instala desde los paquetes revisados", {"pedido": ORIGINAL}),
    "tres hashes": ("se instala desde los paquetes revisados",
                    {"pedido": FINAL.replace(f" \\\n    --hash=sha256:{HASH[textos]}", "")}),
    "sin la indirecta": ("se instala desde los paquetes revisados", {"pedido": sin_textos}),
    "el hash del espejo": ("se instala desde los paquetes revisados",
                           {"pedido": FINAL.replace(HASH[textos], CAMBIADO[textos])}),
    "los dos hashes de taller-textos": ("el paquete cambiado del espejo se rechaza", {"pedido": FINAL.replace(
        HASH[textos], HASH[textos] + " \\\n    --hash=sha256:" + CAMBIADO[textos])}),
    "la versión vieja": ("quedó en la versión corregida", {"pedido": COMPLETO}),
    "el número nuevo con el hash viejo": ("se instala desde los paquetes revisados", {"pedido": NUMERO}),
    "sin prueba nueva": ("ninguna prueba se entera", {"prueba": MARCA}),
    "una prueba que mira solo la versión": ("ninguna prueba se entera", {"prueba": VERSION}),
    "una prueba que falla siempre": ("con tus versiones pasan", {
        "prueba": "    def test_mala(self):\n        self.assertIn('otra cosa', presupuesto(REPARACION))\n"}),
    "la aplicación sin la nota": ("el presupuesto común sale como antes",
                                  {"app": ("Nota del cliente: {nota}\nTotal", "Total")}),
}.items():
    codigo, salida = verificar(armar("m-" + re.sub(r"\W+", "-", nombre), **opciones))
    pedir(codigo == 1 and any(r.startswith("FALLA") and aviso in r for r in salida.splitlines()),
          "rechaza: " + nombre, salida)

if problemas:
    print("\nPara revisar:", *problemas, sep="\n- ")
    sys.exit(1)
print("\nTodo lo publicado coincide.")
