"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador.

Uso: python3 probar.py CARPETA_TEMPORAL
Lee los textos de clases/05-un-cambio-que-nadie-esperaba y arma los proyectos con las soluciones de
las etapas 1 a 4. Tiene respuestas: no lo uses como referencia si estás haciendo el proyecto.
"""
import csv
import os
import re
import shutil
import sqlite3
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import armar

# Las clases y los laboratorios de los que depende: clases/01-conocer-la-organizacion,
# clases/02-elegir-que-defender, clases/03-defender-los-sistemas y
# clases/04-ponerle-limites-al-agente.
LAB = Path(__file__).resolve().parent
CLASE = "05-un-cambio-que-nadie-esperaba"
TMP = Path(sys.argv[1]).resolve()
SECCIONES = {"modelo": ("Si te tocó el modelo", "If you got the model"),
             "persona": ("Si te tocó la persona", "If you got the person"),
             "deposito": ("Si te tocó el depósito", "If you got the warehouse"),
             "copias": ("Si te tocó la pieza de las copias", "If you got the backup component")}
ENTORNO = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "LC_ALL": "C.UTF-8",
           "GIT_AUTHOR_NAME": "Prueba", "GIT_COMMITTER_NAME": "Prueba",
           "GIT_AUTHOR_EMAIL": "prueba@example.org", "GIT_COMMITTER_EMAIL": "prueba@example.org"}
problemas = []


def pedir(condicion, texto, detalle=""):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)
        print(detalle)


def correr(carpeta, *args):
    hecho = subprocess.run([str(a) for a in args], cwd=carpeta, env=ENTORNO, text=True,
                           encoding="utf-8", timeout=600, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT)
    return hecho.returncode, hecho.stdout


def python(carpeta, *args):
    return correr(carpeta, sys.executable, "-B", *args)


def publicado(carpeta, comandos):
    """Corre un bloque sh de la clase como lo escribe, desde la carpeta del proyecto."""
    codigo, salida = correr(carpeta, "sh", "-uc", f"LAB='{LAB}'\n{comandos}")
    assert codigo == 0, salida
    return salida


def bloques(nombre, tipo, sufijo="", noticia=None):
    texto = (armar.CLASES / CLASE / f"{nombre}{sufijo}.md").read_text("utf-8")
    if noticia:
        titulo = SECCIONES[noticia][bool(sufijo)]
        otros = "|".join(re.escape(t[bool(sufijo)]) for t in SECCIONES.values())
        # decision.md trae títulos propios: la sección termina en otra noticia o en la parte 8.
        texto = re.split(rf"\n## (?:{otros}|8\..*)\n",
                         texto.partition(f"\n## {titulo}\n")[2])[0]
        assert texto, f"{nombre}{sufijo}.md no tiene «{titulo}»"
    hallados = re.findall(rf"^( *)```{tipo}\n(.*?)^ *```$", texto, re.M | re.S)
    return [re.sub(rf"^{margen}", "", b, flags=re.M) for margen, b in hallados]


# --- 1. Los textos ---

for nombre in ("practica", "solucion-practica"):
    pedir(bloques(nombre, "sh") == [
        b.replace("plantillas/en", "plantillas/es").replace(" --idioma en", "")
        for b in bloques(nombre, "sh", ".en")], f"{nombre}: los mismos comandos en ES y EN")
for tipo in ("python", "text"):
    pedir(bloques("solucion-practica", tipo) == bloques("solucion-practica", tipo, ".en"),
          f"solucion-practica: los mismos bloques {tipo} en ES y EN")
with open(LAB / "medidas.csv", encoding="utf-8", newline="") as archivo:
    HOJAS = [(f["noticia"], f["medida"], f["horas"]) for f in csv.DictReader(archivo)]
for sufijo in ("", ".en"):
    pedir(all([(m, h) for m, h in re.findall(
        r"(?m)^\| `([\w-]+)` \| (\d+) \|", (LAB / f"noticias/{n}{sufijo}.md").read_text("utf-8"))]
        == [(m, h) for otra, m, h in HOJAS if otra == n] for n in SECCIONES),
        f"las cuatro hojas{sufijo} dicen los costos de medidas.csv")

# --- 2. Los proyectos: con lo publicado en las etapas 1 a 4 se puede empezar ---


def empezar(sufijo=""):
    """Un proyecto con las etapas 1 a 4 y la parte 2 de la práctica hecha."""
    proyecto = armar.armar(TMP / f"base{sufijo}", sufijo)
    # La práctica pide abrir la web una vez: ahí se crea el secreto.
    secreto = proyecto / "percha/web/secreto.txt"
    codigo, salida = correr(proyecto / "percha/web", sys.executable, "-B", "-c", "import sesiones")
    assert codigo == 0 and secreto.is_file(), salida
    destino = proyecto / "etapa-5"
    shutil.copytree(LAB / "plantillas" / ("en" if sufijo else "es"), destino)
    shutil.copy(LAB.parent / "03-defender-los-sistemas/caso.py", destino)
    codigo, salida = python(proyecto, LAB / "todo.py", "percha")
    (destino / "antes.txt").write_text(salida, "utf-8")
    pedir(codigo == 0, f"lo publicado en las etapas 1 a 4{sufijo} pasa entero antes de la noticia",
          salida)
    return proyecto


BASE = {"": empezar(), ".en": empezar(".en")}
codigo, salida = python(BASE[""], LAB / "noticia.py", "etapa-5")
pedir(codigo == 1 and "hay cambios sin guardar" in salida, "noticia.py pide un commit", salida)
for proyecto in BASE.values():
    armar.git(proyecto, "add", ".")
    armar.git(proyecto, "commit", "-q", "-m", "Antes de la noticia")


def abrir(nombre, noticia, sufijo=""):
    """Un proyecto nuevo con esa noticia abierta."""
    proyecto = TMP / nombre
    shutil.copytree(BASE[sufijo], proyecto)
    codigo, salida = python(proyecto, LAB / "noticia.py", "etapa-5", "--cual", noticia,
                            *(["--idioma", "en"] if sufijo else []))
    assert codigo == 0, salida
    hoja = (LAB / f"noticias/{noticia}{sufijo}.md").read_text("utf-8").strip()
    assert hoja.endswith(salida.strip()) and salida.startswith("# "), salida
    return proyecto


def papeles(proyecto, cambios):
    """Aplica un bloque con «--- archivo», «-» lo que sale y «+» lo que entra."""
    for parte in re.split(r"^--- ", cambios, flags=re.M)[1:]:
        archivo, _, renglones = parte.partition("\n")
        viejo, nuevo = ("".join(r[1:] for r in renglones.splitlines(True) if r[0] == signo)
                        .rstrip("\n") for signo in "-+")
        armar.cambiar(proyecto / archivo, viejo, nuevo)


def entrega(nombre, noticia, sufijo=""):
    """La entrega de la solución para una noticia, hecha con lo que está publicado."""
    proyecto = abrir(nombre, noticia, sufijo)
    de = proyecto / "etapa-5"
    textos = dict(zip(("supuestos.csv", "pruebas.csv", "horas.csv"),
                      bloques("solucion-practica", "csv", sufijo, noticia), strict=True))
    textos["decision.md"], = bloques("solucion-practica", "md", sufijo, noticia)
    programas = bloques("solucion-practica", "python", sufijo, noticia)
    textos |= zip({"modelo": ("pruebas.py",), "copias": ("pruebas.py", "../percha/copias/revisar.py")}
                  .get(noticia, ("pruebas.py", "datos.py")), programas, strict=True)
    armar.escribir(de, textos)
    programa, escritos = bloques("solucion-practica", "diff", sufijo, noticia)
    armar.git(proyecto, "apply", "-", entrada=programa)
    papeles(proyecto, escritos)
    if noticia == "modelo":
        shutil.copy(de / "modelo_nuevo.py", proyecto / "percha")
    # Los comandos publicados: el cambio de datos, si hay, y el ensayo de la vuelta.
    for comandos in bloques("solucion-practica", "sh", sufijo, noticia):
        if "vuelta.txt" in comandos:
            (de / "despues.txt").write_text(python(proyecto, LAB / "todo.py", "percha")[1], "utf-8")
            comandos = comandos.replace("vuelta.txt", "vuelta.txt || true")
        publicado(proyecto, comandos)
    for nombre in ("despues.txt", "vuelta.txt"):
        # check.sh solo ve el resumen de estas salidas: acá queda escrito qué tarea falló.
        normal = (de / nombre).read_text("utf-8").partition("== etapa 3")[0]
        pedir("FALLA" not in normal, f"{proyecto.name}, {nombre}: el uso normal pasa", normal)
    return proyecto


def verificar(proyecto):
    return correr(proyecto, "sh", LAB / "check.sh", "percha", "etapa-5")


def mostrar(titulo, salida):
    print(f"\n--- {titulo}\n{salida.rstrip()}\n", flush=True)
    for sufijo in ("", ".en"):
        pedir(salida.rstrip() + "\n" in bloques("solucion-practica", "text", sufijo),
              f"solucion-practica{sufijo}.md trae la salida de «{titulo}»")


def final(salida):
    return salida[salida.index("Tu entrega:"):]


def a_la_vez(funcion, cosas):
    """Cada proyecto es una carpeta aparte, con su web en un puerto libre."""
    with ThreadPoolExecutor(min(6, os.cpu_count() or 1)) as grupo:
        return list(grupo.map(funcion, cosas))


BUENAS = dict(zip(SECCIONES, a_la_vez(lambda n: entrega(n, n), SECCIONES)))
for (noticia, proyecto), (codigo, salida) in zip(
        BUENAS.items(), a_la_vez(verificar, BUENAS.values()), strict=True):
    pedir(codigo == 0, f"acepta la solución de «{noticia}»", salida)
    antes = salida.partition("en etapa-5/antes:")[2].partition("Tu entrega")[0]
    pedir("ya pasaba" not in antes and "falla, AssertionError" in antes,
          f"las pruebas nuevas de «{noticia}» fallan antes de la noticia", antes)
    if noticia == "modelo":
        mostrar("todo.py, después", (proyecto / "etapa-5/despues.txt").read_text("utf-8"))
        mostrar("check.sh", final(salida))
    else:
        print(final(salida))
    # Los papeles corregidos siguen sirviendo para el verificador de la etapa 2.
    codigo, salida = correr(proyecto, "sh", LAB.parent / "02-elegir-que-defender/check.sh", "percha",
                            "etapa-1", "etapa-2")
    pedir(codigo == 0, f"con «{noticia}», la etapa 2 corregida sigue encajando", salida)

# --- 3. Lo que afirma la solución ---


def otra(nombre, noticia, *cambios):
    """La solución con algunos cambios: (archivo, viejo, nuevo). Con None, borra el archivo."""
    proyecto = TMP / nombre
    shutil.copytree(BUENAS[noticia], proyecto)
    for archivo, viejo, nuevo in cambios:
        if viejo is None:
            (proyecto / archivo).unlink()
        else:
            armar.cambiar(proyecto / archivo, viejo, nuevo)
    return proyecto


sin_numeros = otra("sin-numeros", "modelo", (
    "percha/agente/agente.py", 'NUMEROS = ("mensaje", "grupo", "prenda", "prestamo")',
    "NUMEROS = ()"))
salida = python(sin_numeros, LAB / "todo.py", "percha")[1]
mostrar("los guiones, sin convertir los números",
        salida[salida.index("== etapa 4"):salida.index("== etapa 5")])

corto = abrir("camino-corto", "deposito")
de = corto / "etapa-5"
for nombre in ("datos.py", "pruebas.py"):
    shutil.copy(BUENAS["deposito"] / "etapa-5" / nombre, de)
armar.cambiar(de / "datos.py", "'Irene', 'deposito-dos'", "'Irene', 'deposito'")
python(corto, "etapa-5/datos.py", "percha")
salida = python(corto, LAB / "todo.py", "percha")[1]
pedir("uso normal: 10 de 10\netapa 3: 7 de 7\netapa 4: 11 de 11" in salida
      and "irene abrió /pedidos" in salida,
      "con el rol de Teo, las pruebas de antes pasan enteras y la nueva avisa", salida)
ver = ("import sys, json; sys.path[:0] = ['etapa-5']; import caso; from navegar import en_texto\n"
       "class V(caso.Caso):\n    def test_v(self): c, p = self.ver('irene', '/prestamos/8'); "
       "print(c, en_texto(p))\nimport unittest; unittest.main(argv=['v'])")
hallado = re.search(r"(?s)200 Préstamo.*?555-\d+\.", python(corto, "-c", ver)[1])
pedir(hallado is not None, "Irene ve el contacto con el camino corto")
mostrar("lo que ve Irene", hallado[0] if hallado else "")

cortada = abrir("copia-cortada", "copias")
copia = cortada / "percha/copias/base-2026-10-31.db"
copia.write_bytes(copia.read_bytes()[:copia.stat().st_size // 2])
salida = python(cortada, LAB / "todo.py", "percha")[1]
pedir("uso normal: 10 de 10\netapa 3: 7 de 7\netapa 4: 11 de 11" in salida,
      "ninguna prueba de antes mira una copia vieja cortada", salida)

revivida = TMP / "revivida"
shutil.copytree(BUENAS["persona"], revivida)
shutil.rmtree(revivida / "percha")
shutil.copytree(revivida / "etapa-5/antes", revivida / "percha")
salida = python(revivida, LAB / "todo.py", "percha")[1]
pedir("etapa 5: 0 de 2" in salida and "uso normal: 10 de 10" in salida,
      "volver a la carpeta de antes sin datos.py le devuelve la entrada a Simón", salida)

# --- 4. El verificador: otras entregas válidas y otras que no ---

INGLESAS = dict(zip(SECCIONES, a_la_vez(lambda n: entrega(f"{n}-en", n, ".en"), SECCIONES)))
casos = [(f"acepta la solución de «{n}» en inglés", p, None) for n, p in INGLESAS.items()]
for noticia, proyecto in INGLESAS.items():
    codigo, salida = correr(proyecto, "sh", LAB.parent / "02-elegir-que-defender/check.sh", "percha",
                            "etapa-1", "etapa-2")
    pedir(codigo == 0, f"con «{noticia}», la etapa 2 corregida en inglés sigue encajando", salida)


def acepta(que, proyecto):
    casos.append((f"acepta {que}", proyecto, None))


def rechaza(que, motivo, proyecto):
    casos.append((f"rechaza {que}", proyecto, motivo))


DE = "etapa-5"
# Esperar sin tocar la copia.
esperar = otra("esperar", "copias", (f"{DE}/horas.csv", "revisar-la-copia,2,Un programa que abre la "
               "última copia y avisa\n", "seguir-igual,0,Volver a mirarlo el 30 de abril\n"),
               ("percha/copias/revisar.py", None, None))
shutil.copy(LAB / "plantillas/es/pruebas.py", esperar / DE)
shutil.copy(esperar / DE / "antes/archivos/como-arrancar.txt", esperar / "percha/archivos")
acepta("esperar sin cambiar el programa, si está escrito", esperar)

# Esperar con el modelo como dice su hoja: modelo_nuevo.py copiado para mirarlo y el procedimiento
# de Nadia escrito en archivos/. El programa y conexion.json quedan igual.
mirando = abrir("esperar-modelo", "modelo")
for nombre in ("supuestos.csv", "pruebas.csv"):
    shutil.copy(BUENAS["modelo"] / DE / nombre, mirando / DE)
shutil.copy(LAB / "modelo_nuevo.py", mirando / "percha")
armar.escribir(mirando, {
    "percha/archivos/sin-agente.txt": "Nadia lee mensajes.csv y contesta a mano.\n",
    f"{DE}/horas.csv": "medida,horas,que_incluye\nsin-agente,2,Escribirlo y probar dos mensajes\n"
    "revisar-todo,2,Todo\n",
    f"{DE}/decision.md": "# Qué hago con la noticia\n\n## 1. El riesgo\n\nEl 21 de enero el agente deja "
    "de andar. Le toca a Nadia.\n\n## 2. Las opciones\n\nEsperar: 4 horas. Adaptar: 6 horas.\n\n"
    "## 3. Qué elijo\n\nEsperar. Adaptaría si llegan más de diez mensajes por día.\n\n"
    "## 4. Qué queda abierto\n\nOlga mira hasta el 15 de enero, o antes si el proveedor contesta.\n\n"
    "## 5. Cómo se vuelve atrás\n\n### 1. Borrar los dos archivos\n\nmodelo_nuevo.py y "
    "sin-agente.txt.\n\n### 2. Correr todo\n\nNo tiene fecha y no se pierde nada.\n"})
(mirando / DE / "despues.txt").write_text(python(mirando, LAB / "todo.py", "percha")[1], "utf-8")
shutil.copy(mirando / DE / "despues.txt", mirando / DE / "vuelta.txt")
acepta("esperar con el modelo, con archivos de más y subtítulos numerados", mirando)

# La hoja del día, en lugar de una cuenta.
HOJA = '''"""Arma la hoja del segundo depósito. Uso: python3 hoja.py"""
import csv
import sys

import comun

base = comun.abrir_base()
filas = base.execute(
    "SELECT prendas.nombre, talle, caja, desde, hasta, prestamos.estado, grupos.nombre FROM "
    "prestamos JOIN pedidos ON pedidos.id = pedido_id JOIN prendas ON prendas.id = prenda_id "
    "JOIN grupos ON grupos.id = grupo_id WHERE prestamos.estado IN ('reservado', 'entregado') "
    "AND substr(caja, 1, 1) IN ('C', 'D') ORDER BY desde").fetchall()
csv.writer(sys.stdout).writerows([("prenda", "talle", "caja", "desde", "hasta", "estado", "grupo"),
                                  *map(tuple, filas)])
'''
PRUEBA = '''import subprocess
import sys
import unittest

from caso import Caso


class Hoja(Caso):
    def test_la_hoja_no_trae_contactos(self):
        hecho = subprocess.run([sys.executable, "-B", "hoja.py"], cwd=self.copia,
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.assertEqual(hecho.returncode, 0, "no hay hoja")
        self.assertTrue(b"grupo" in hecho.stdout and b"@" not in hecho.stdout)


if __name__ == "__main__":
    unittest.main()
'''
hoja = abrir("hoja", "deposito")
for nombre in ("supuestos.csv", "decision.md", "vuelta.txt"):
    shutil.copy(BUENAS["deposito"] / DE / nombre, hoja / DE)
armar.escribir(hoja, {
    "percha/hoja.py": HOJA, f"{DE}/pruebas.py": PRUEBA,
    f"{DE}/pruebas.csv": "\ufeffprueba;estado;por_que;en_su_lugar\n3;Sirve;El agente no cambió;\n"
    "test_prestamo_ajeno;No alcanza;No mira un archivo que sale;test_la_hoja_no_trae_contactos\n",
    f"{DE}/horas.csv": "medida;horas;que_incluye\nhoja-del-dia;3 h;El programa\n"
    "revisar-todo;2,0;Todo\n"})
(hoja / DE / "despues.txt").write_text(python(hoja, LAB / "todo.py", "percha")[1], "utf-8")
acepta("la hoja del día, con punto y coma, BOM y nada corregido en los papeles", hoja)

# Una defensa que se deja, dicha.
dejada = otra("dejada", "copias", (
    f"{DE}/pruebas.csv", "test_copia_privada,sirve,Mira el archivo que queda,",
    "test_copia_privada,dejada,La sede pasa a una carpeta con otra cuenta,Queda abierto: Olga"),
    ("percha/copias/copiar.py", "destino.chmod(0o600)", "destino.chmod(0o640)"))
acepta("una defensa dejada, con su motivo", dejada)
rechaza("la misma defensa caída sin decirlo", "etapa 3, test_copia_privada", otra(
    "callada", "copias", ("percha/copias/copiar.py", "destino.chmod(0o600)", "destino.chmod(0o640)")))

propia = otra("medida-propia", "modelo",
              (f"{DE}/horas.csv", "las-dos-formas,1,", "avisar-a-nadia,1,"),
              (f"{DE}/decision.md", "con adaptar, las-dos-formas y",
               "con adaptar, avisar-a-nadia, que es una charla, y"))
acepta("una medida propia, justificada", propia)

rechaza("una medida que no está en la hoja ni en la decisión", "no está en la hoja", otra(
    "medida-ajena", "modelo", (f"{DE}/horas.csv", "las-dos-formas,1,", "magia,1,")))
rechaza("más de 8 horas", "horas.csv suma 9", otra(
    "nueve", "persona", (f"{DE}/horas.csv", "revisar-todo,2", "contrato-del-modelo,1,x\nrevisar-todo,2")))
rechaza("no contar la revisión", "falta revisar-todo", otra(
    "sin-revisar", "modelo", (f"{DE}/horas.csv", "revisar-todo,2,Correr todo y corregir los papeles\n",
                              "")))
rechaza("un supuesto sin archivo", "no encuentro el archivo", otra(
    "sin-donde", "modelo", (f"{DE}/supuestos.csv", "percha/agente/agente.py: ejecutar", "por ahí")))
rechaza("no mirar una etapa", "ninguna fila de la etapa 3", otra(
    "sin-tres", "modelo", (f"{DE}/supuestos.csv", "\n3,", "\n2,")))
nada = otra("nada-cayo", "copias")
tabla = nada / DE / "supuestos.csv"
tabla.write_text(tabla.read_text("utf-8").replace(",cayó,", ",sigue,"), "utf-8")
rechaza("que no haya caído ningún supuesto", "no cayó ninguno", nada)
rechaza("una decisión sin lo que queda abierto", "la parte 4 está vacía", otra(
    "sin-abierto", "copias", (f"{DE}/decision.md", "## 4. Qué queda abierto", "## Qué queda abierto")))
rechaza("no volver a correr", "falta despues.txt", otra(
    "sin-despues", "modelo", (f"{DE}/despues.txt", None, None)))
mala = otra("mala-vuelta", "deposito")
(mala / DE / "vuelta.txt").write_text((mala / DE / "vuelta.txt").read_text("utf-8").replace(
    "uso normal: 10 de 10", "uso normal: 8 de 10"), "utf-8")
rechaza("una vuelta atrás que rompe el uso normal", "en vuelta.txt, el uso normal", mala)
sin_prueba = otra("sin-prueba", "deposito")
shutil.copy(LAB / "plantillas/es/pruebas.py", sin_prueba / DE)
rechaza("un cambio sin ninguna prueba nueva", "no hay ninguna prueba nueva", sin_prueba)
adaptada = otra("adaptada-sin-prueba", "modelo")
shutil.copy(LAB / "plantillas/es/pruebas.py", adaptada / DE)
rechaza("adaptar el agente sin ninguna prueba nueva", "no hay ninguna prueba nueva", adaptada)
usado = abrir("modelo-en-uso", "modelo")
shutil.copytree(mirando / DE, usado / DE, dirs_exist_ok=True)
shutil.copy(LAB / "modelo_nuevo.py", usado / "percha")
armar.cambiar(usado / "percha/conexion.json", "agente/agente.py", "modelo_nuevo.py")
rechaza("poner el modelo nuevo en uso sin ninguna prueba", "no hay ninguna prueba nueva", usado)
siempre = otra("siempre-pasa", "copias")
armar.escribir(siempre, {f"{DE}/pruebas.py": "from caso import Caso\n\n\nclass Pruebas(Caso):\n"
                         "    def test_nada(self):\n        self.assertTrue(True)\n"})
rechaza("una prueba que ya pasaba antes", "ninguna prueba nueva falla", siempre)
rechaza("los números sin convertir", "uso normal, 6", sin_numeros)
rechaza("el camino corto de Irene", "irene abrió /pedidos", (lambda p: (
    [shutil.copy(BUENAS["deposito"] / DE / n, p / DE) for n in (
        "supuestos.csv", "pruebas.csv", "horas.csv", "decision.md", "despues.txt", "vuelta.txt")],
    p)[1])(corto))
rechaza("volver a la base de antes y dejarla así", "la clave de antes de simon", revivida)
rechaza("un diagrama que nombra algo fuera del inventario", "«segundo-deposito» no está", otra(
    "sin-inventario", "deposito", ("etapa-1/inventario.csv", "\nsegundo-deposito,", "\nsala,")))
vacia = abrir("vacia", "modelo")
rechaza("las plantillas sin completar", "supuestos.csv no tiene filas", vacia)


def huellas(proyecto):
    return {a: a.read_bytes() for a in proyecto.rglob("*") if a.is_file() and ".git" not in a.parts}


antes = huellas(BUENAS["modelo"])
verificar(BUENAS["modelo"])
pedir(antes == huellas(BUENAS["modelo"]), "el verificador no cambia el proyecto")
hechos = a_la_vez(lambda c: verificar(c[1]), casos)
for (que, _, motivo), (codigo, salida) in zip(casos, hechos, strict=True):
    bien = codigo == 0 if motivo is None else codigo == 1 and re.search(
        rf"^FALLA .*{re.escape(motivo)}", salida, re.M)
    pedir(bien, que, salida)

# --- 5. noticia.py ---

proyecto = TMP / "sorteo"
shutil.copytree(BASE[""], proyecto)
codigo, primera = python(proyecto, LAB / "noticia.py", "etapa-5")
codigo_2, segunda = python(proyecto, LAB / "noticia.py", "etapa-5")
pedir(codigo == codigo_2 == 0 and segunda.endswith(primera), "una noticia ya abierta no se cambia")
pedir("etapa-5/antes" not in armar.git(proyecto, "status", "--porcelain", "-uall"),
      "antes/ no entra en los commits")
(proyecto / "otra").mkdir()
shutil.copy(proyecto / DE / "antes.txt", proyecto / "otra")
armar.git(proyecto, "add", ".")
armar.git(proyecto, "commit", "-q", "-m", "Otra")
codigo, salida = python(proyecto, LAB / "noticia.py", "otra", "--menos", "modelo", "persona",
                        "deposito")
pedir(codigo == 0 and "se queda sin arreglos" in salida, "--menos saca las que ya se usaron", salida)

print(f"\n{sys.version} | SQLite {sqlite3.sqlite_version}")
if problemas:
    print("\nHay que arreglar:", *problemas, sep="\n- ")
    sys.exit(1)
print("\nTodo bien.")
