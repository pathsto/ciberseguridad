"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador.

Lee los textos de clases/03-defender-los-sistemas. Tiene las respuestas de esta etapa: no lo uses
como referencia si estás haciendo el proyecto.
"""
import contextlib
import csv
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parent
ETAPA_1 = LAB.parent / "01-conocer-la-organizacion"
CLASE = LAB.parent.parent / "clases" / "03-defender-los-sistemas"
TMP = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(ETAPA_1), str(ETAPA_1 / "organizacion")]
import preparar  # noqa: E402
from comprobar import puerto_libre  # noqa: E402
from navegar import Visita  # noqa: E402
from uso_normal import levantar  # noqa: E402

DEFENSAS = ("test_prestamo_ajeno", "test_aceptar_solo_prestamos", "test_buscar_con_apostrofo",
            "test_nota_es_texto", "test_copia_trae_lo_ultimo", "test_copia_privada",
            "test_secreto_viejo_no_sirve")
problemas = []


def pedir(condicion, texto, detalle=""):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)
        print(detalle)


def correr(*args, cwd=TMP, entrada=None):
    hecho = subprocess.run([str(a) for a in args], cwd=cwd, input=entrada,
                           env={**os.environ, "LC_ALL": "C.UTF-8"}, text=True, encoding="utf-8",
                           timeout=600, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, hecho.stdout


def python(*args, cwd=TMP):
    return correr(sys.executable, "-B", *args, cwd=cwd)


def git(carpeta, *args, entrada=None):
    return correr("git", "-c", "user.name=Prueba", "-c", "user.email=prueba@example.org",
                  "-C", carpeta, *args, entrada=entrada)


def commit(proyecto, mensaje):
    git(proyecto, "add", ".")
    codigo, salida = git(proyecto, "commit", "-m", mensaje)
    assert codigo == 0, salida
    return git(proyecto, "rev-parse", "--short", "HEAD")[1].strip()


def cambiar(archivo, viejo, nuevo):
    texto = archivo.read_text("utf-8")
    assert texto.count(viejo) == 1, f"{archivo.name}: {texto.count(viejo)} veces {viejo!r}"
    archivo.write_text(texto.replace(viejo, nuevo), "utf-8")


# --- Lo que publica la clase ---

def bloques(nombre, tipo, sufijo=""):
    texto = (CLASE / f"{nombre}{sufijo}.md").read_text("utf-8")
    hallados = re.findall(rf"^( *)```{tipo}\n(.*?)^ *```$", texto, re.M | re.S)
    return [re.sub(rf"^{margen}", "", bloque, flags=re.M) for margen, bloque in hallados]


def mostrar(titulo, salida):
    print(f"\n--- {titulo}\n{salida}", end="", flush=True)
    for sufijo in ("", ".en"):
        if salida not in bloques("solucion-practica", "text", sufijo):
            problemas.append(f"solucion-practica{sufijo}.md no trae la salida de «{titulo}»")


print(sys.version, "| SQLite", sqlite3.sqlite_version)
for nombre in ("practica", "solucion-practica"):
    for tipo in ("sh", "diff"):
        pedir(bloques(nombre, tipo) == [b.replace("plantillas/en", "plantillas/es")
                                        for b in bloques(nombre, tipo, ".en")],
              f"{nombre}: los mismos bloques {tipo} en ES y EN")
DIFFS = bloques("solucion-practica", "diff")
pedir(len(DIFFS) == len(DEFENSAS), "la solución trae un cambio por defensa")
for sufijo in ("", ".en"):
    # La prueba y el cambio que da la práctica son los de la solución.
    prueba, cambio = bloques("practica", "python", sufijo)[:2]
    pedir(prueba.rstrip() in bloques("solucion-practica", "python", sufijo)[0],
          f"practica{sufijo}: la primera prueba es la de la solución")
    pedir(all(f"+{r}" in DIFFS[0] for r in cambio.splitlines()[:3]),
          f"practica{sufijo}: el primer cambio es el de la solución")


def entrega(proyecto, sufijo="", carpeta="etapa-3"):
    """La entrega de referencia, armada con las plantillas y los bloques de la solución."""
    destino = proyecto / carpeta
    shutil.copytree(LAB / "plantillas" / ("en" if sufijo else "es"), destino)
    for nombre in ("caso.py", "comparar.py"):
        shutil.copy(LAB / nombre, destino)
    (destino / "pruebas.py").write_text(bloques("solucion-practica", "python", sufijo)[0], "utf-8")
    tabla, aparte = bloques("solucion-practica", "csv", sufijo)
    (destino / "pruebas.csv").write_text(tabla, "utf-8")
    (destino / "sin-comprobar.csv").write_text(aparte, "utf-8")
    for nombre, texto in zip(("permisos", "web", "copias", "secreto"),
                             bloques("solucion-practica", "md", sufijo), strict=True):
        (destino / "decisiones" / f"{nombre}.md").write_text(texto, "utf-8")
    buena = [b for b in bloques("solucion-practica", "text") if "Coinciden las 7" in b]
    (destino / "restauracion.txt").write_text(buena[0], "utf-8")
    return destino


def pruebas(proyecto, *cuales, carpeta="etapa-3"):
    """{prueba: mensaje} de las que fallan, y la salida completa."""
    _, salida = python(f"{carpeta}/pruebas.py", *(f"Pruebas.{c}" for c in cuales), cwd=proyecto)
    fallas = {}
    for parte in re.split(r"^=+$", salida, flags=re.M)[1:]:
        cual = re.match(r"\s*(FAIL|ERROR): (\w+)", parte)
        fallas[cual[2]] = parte if cual[1] == "FAIL" else "ERROR " + parte
    assert "Ran " in salida, salida
    return fallas, salida


# --- 1. Las plantillas y la versión inicial ---

proyecto = TMP / "proyecto"
proyecto.mkdir()
git(proyecto, "init", "-q")
percha = preparar.armar(27, proyecto / "percha")
(proyecto / ".gitignore").write_text("__pycache__/\n", "utf-8")
inicial = commit(proyecto, "Versión inicial del caso")
for idioma in ("es", "en"):
    codigo, salida = correr(sys.executable, "-B", "-c", "import sys; sys.path[:0] = sys.argv[1:]\n"
                            "import pruebas", LAB / "plantillas" / idioma, LAB, cwd=proyecto)
    pedir(codigo != 0 and "No encuentro una copia" in salida,
          f"plantillas/{idioma}: sin la carpeta percha, avisa", salida)
carpeta = entrega(proyecto)
en_ingles = entrega(proyecto, ".en", "etapa-3-en")
for sufijo, donde in (("", carpeta), (".en", en_ingles)):
    filas = list(csv.DictReader((donde / "pruebas.csv").read_text("utf-8").splitlines()))
    pedir(tuple(f["prueba"] for f in filas) == DEFENSAS,
          f"solucion-practica{sufijo}: la tabla nombra las siete pruebas")
    fallas, salida = pruebas(proyecto, carpeta=donde.name)
    pedir(set(fallas) == set(DEFENSAS), "en la versión inicial fallan las siete", salida)
    for fila in filas:
        detalle = fallas.get(fila["prueba"], "")
        pedir("AssertionError" in detalle and fila["antes"] in detalle,
              f"{fila['prueba']} falla con «{fila['antes']}»", detalle)
commit(proyecto, "Pruebas")

# --- 2. Un cambio por vez ---

permiso = TMP / "permiso"
shutil.copytree(percha, permiso)
cambiar(permiso / "web/permisos.py", "return accion not in ROLES or persona[\"rol\"] in ROLES[accion]",
        "return persona[\"rol\"] in ROLES.get(accion, ())")
cambiar(permiso / "conexion.json", ":8040", f":{puerto_libre()}")
mostrar("el uso normal, solo negando lo que no figura",
        python("uso_normal.py", "--levantar", cwd=permiso)[1])

cambiar(percha / "conexion.json", ":8040", f":{puerto_libre()}")
commit(proyecto, "Otro puerto")
commits = []
for numero, (nombre, diff) in enumerate(zip(DEFENSAS, DIFFS), 1):
    if nombre == "test_secreto_viejo_no_sirve":
        (proyecto / ".gitignore").write_text("__pycache__/\nsecreto.txt\n", "utf-8")
    codigo, salida = git(proyecto, "apply", "-", entrada=diff)
    assert codigo == 0, salida
    commits.append(commit(proyecto, nombre))
    fallas, salida = pruebas(proyecto)
    pedir(set(fallas) == set(DEFENSAS[numero:]), f"con el cambio {numero} pasa {nombre}", salida)
    duplicado = TMP / f"uso-{numero}"
    shutil.copytree(percha, duplicado)
    codigo, salida = python("uso_normal.py", "--levantar", cwd=duplicado)
    pedir(codigo == 0, f"y el uso normal pasa entero ({numero})", salida)

# --- 3. Sacar cada defensa, con los comandos de la práctica ---

sacar = next(b for b in bloques("practica", "sh") if "git apply -R" in b).splitlines()
for nombre, identificador in zip(DEFENSAS, commits):
    codigo, salida = correr("bash", "-o", "pipefail", "-c",
                            sacar[1].replace("IDENTIFICADOR", identificador), cwd=proyecto)
    if nombre == "test_copia_trae_lo_ultimo":
        pedir("patch does not apply" in salida and not git(proyecto, "status", "--short")[1],
              "la copia que trae lo último no se puede sacar sola, y no cambia nada", salida)
        continue
    fallas, detalle = pruebas(proyecto)
    pedir(codigo == 0 and set(fallas) == {nombre}, f"sin su cambio falla solo {nombre}",
          salida + detalle)
    correr("bash", "-c", sacar[3].replace("IDENTIFICADOR", identificador), cwd=proyecto)
    pedir(not git(proyecto, "status", "--short")[1], "y vuelve a quedar como estaba")
pedir(not git(proyecto, "status", "--short")[1], "todo volvió a su lugar")
busqueda, propio = next(b for b in bloques("practica", "sh") if "git log --oneline -S" in b).splitlines()
pedir(correr("bash", "-c", busqueda, cwd=proyecto)[1].split("\n")[0].startswith(commits[-1])
      and len(correr("bash", "-c", busqueda, cwd=proyecto)[1].splitlines()) == 2,
      "el secreto viejo aparece en dos commits")
pruebas(proyecto, "test_secreto_viejo_no_sirve")
pedir(correr("bash", "-c", propio, cwd=proyecto)[1] == "", "el secreto nuevo no está en ninguno")

# --- 4. Restaurar ---


@contextlib.contextmanager
def web(carpeta):
    conexion = json.loads((carpeta / "conexion.json").read_text("utf-8"))
    programa = levantar(carpeta, conexion)
    try:
        yield conexion
    finally:
        programa.terminate()
        programa.wait(60)


def restaurar(nombre, copiar):
    carpeta, vacia = TMP / nombre, TMP / f"{nombre}-restaurada"
    shutil.copytree(percha, carpeta)
    (carpeta / "copias/copiar.py").write_text(copiar, "utf-8")
    vacia.mkdir()
    with web(carpeta) as conexion:
        codigo, _ = Visita(conexion).entrar("lola").enviar(
            "/prendas/3", "/pedidos", {"desde": "2031-05-05", "hasta": "2031-05-09"})
        assert codigo == 303
        vieja = python(LAB / "comparar.py", carpeta / "base.db",
                       carpeta / "copias/base-2026-10-31.db")
        codigo, salida = python("copias/copiar.py", cwd=carpeta)
        assert codigo == 0, salida
        archivo = salida.strip().rpartition(" ")[2]
        shutil.copyfile(carpeta / archivo, vacia / "base.db")
        return vieja, python(LAB / "comparar.py", carpeta / "base.db", vacia / "base.db")


vieja, nueva = restaurar("restaurar", (percha / "copias/copiar.py").read_text("utf-8"))
mostrar("contra la copia del 31 de octubre", vieja[1])
mostrar("contra la copia restaurada", nueva[1])
pedir(vieja[0] == 1 and nueva[0] == 0, "comparar.py termina en 1 si no coincide y en 0 si coincide")
sin_defensa = restaurar("sin-defensa", (ETAPA_1 / "organizacion/copias/copiar.py").read_text("utf-8"))[1]
mostrar("la copia inicial, con la web abierta", sin_defensa[1])
pedir(python(LAB / "comparar.py", "nada.db", percha / "base.db")[0] == 1, "avisa si falta una base")
otra = TMP / "otra.db"
shutil.copyfile(percha / "copias/base-2026-10-31.db", otra)
base = sqlite3.connect(otra)
base.execute("UPDATE prendas SET caja = 'Z9' WHERE id = 5")
base.commit()
pedir(base.execute("SELECT 1 FROM personas WHERE usuario = 'gaspar'").fetchone(),
      "la copia vieja trae la cuenta de gaspar")
base.close()
codigo, salida = python(LAB / "comparar.py", percha / "copias/base-2026-10-31.db", otra)
pedir(codigo == 1 and "1 solo en la base, 1 solo en la copia" in salida,
      "ve un dato cambiado aunque la cantidad de filas sea la misma", salida)

# --- 5. El caso de la parte 8: el equipo se queda sin el detalle ---

teo = TMP / "teo"
shutil.copytree(percha, teo)
parte_8 = bloques("practica", "python")[-1].splitlines()
cambiar(teo / "web/rutas.py", 'if persona["rol"] == "grupo" and fila["grupo_id"] != persona["grupo_id"]:',
        parte_8[0].strip())
with web(teo) as conexion:
    codigo, pagina = Visita(conexion).entrar("teo").pedir("GET", "/prestamos/8")
    lista = Visita(conexion).entrar("teo").pedir("GET", "/prestamos")[1]
pedir(codigo == 403 and "no es de tu grupo" in pagina and "/prestamos/8/entregar" in lista,
      "con el código de la parte 8, Teo no abre el detalle y sí ve el botón en la lista")
pedir(python("uso_normal.py", "--levantar", cwd=teo)[0] == 0, "y las diez tareas pasan igual")

# --- 6. El verificador acepta ---


def verificar(copia, carpeta):
    return correr("sh", LAB / "check.sh", copia, carpeta)


antes = git(proyecto, "status", "--short")[1]
codigo, salida = verificar(percha, carpeta)
mostrar("check.sh", salida)
pedir(codigo == 0, "acepta la entrega de referencia")
pedir(git(proyecto, "status", "--short")[1] == antes, "el verificador no cambia la copia")
codigo, salida = verificar(percha, en_ingles)
pedir(codigo == 0, "acepta la entrega de referencia en inglés", salida)


def variante(nombre, *cambios, origen=carpeta):
    destino = proyecto / nombre
    shutil.copytree(origen, destino, ignore=shutil.ignore_patterns("__pycache__"))
    for cambio in cambios:
        cambio(destino)
    return destino


def reemplazar(archivo, viejo, nuevo):
    return lambda destino: cambiar(destino / archivo, viejo, nuevo)


def planilla(destino):
    filas = list(csv.reader((destino / "pruebas.csv").read_text("utf-8").splitlines()))
    with open(destino / "pruebas.csv", "w", encoding="utf-8-sig", newline="") as archivo:
        csv.writer(archivo, delimiter=";").writerows(f[::-1] for f in filas)


def con_commits(destino):
    archivo = destino / "pruebas.csv"
    texto = archivo.read_text("utf-8")
    for identificador in commits:
        texto = texto.replace("el tuyo", identificador, 1)
    archivo.write_text(texto, "utf-8")


def con_salida(destino):
    (destino / "regla.txt").write_text("antes: contesta\ndespués: no contesta\n", "utf-8")
    cambiar(destino / "pruebas.csv", "La copia la lee solo quien la hace,base y copias,test_copia_privada",
            "La regla de red,red,regla.txt")


for que, *cambios in (
        ("punto-y-coma", planilla), ("commits-de-verdad", con_commits),
        ("prueba-en-maquina-virtual", con_salida),
        ("nombre-completo", reemplazar("pruebas.csv", "test_nota_es_texto", "pruebas.py: Pruebas.test_nota_es_texto")),
        ("seis-y-nada-aparte",
         lambda d: (d / "sin-comprobar.csv").unlink(),
         lambda d: (d / "pruebas.csv").write_text("".join(
             r for r in (d / "pruebas.csv").read_text("utf-8").splitlines(True)
             if "test_copia_privada" not in r), "utf-8")),
        ("dos-comparaciones", lambda d: (d / "restauracion.txt").write_text(
            vieja[1] + "\n" + nueva[1], "utf-8"))):
    codigo, salida = verificar(percha, variante(f"buena-{que}", *cambios))
    pedir(codigo == 0, f"acepta {que}", salida)
    if que == "prueba-en-maquina-virtual":
        pedir("mirá  regla.txt" in salida, "y pide mirar la salida que no puede correr")

# Otra manera de defender: seis defensas distintas, con sus pruebas.
OTRAS = '''import unittest

from caso import Caso, Visita, cookie_vieja


class Otras(Caso):
    def test_prestamo_ajeno(self):
        self.assertEqual(self.ver("ines", "/prestamos/1")[0], 404)
        self.assertEqual(self.ver("vera", "/prestamos/1")[0], 200)

    def test_baja(self):
        self.assertFalse(self.entra("gaspar", self.conexion["cuentas"]["gaspar"]))
        self.assertTrue(self.entra("nadia", self.conexion["cuentas"]["nadia"]))

    def test_archivos(self):
        for usuario in ("hugo", "lola"):
            with self.subTest(usuario):
                self.assertEqual(self.ver(usuario, "/archivos/contactos.csv")[0], 403)
        self.assertEqual(self.ver("nadia", "/archivos/contactos.csv")[0], 200)

    def test_otra_pagina(self):
        antes = self.dato("SELECT COUNT(*) FROM pedidos")
        self.visita("lola").pedir("POST", "/pedidos", {
            "prenda": "3", "desde": "2031-05-05", "hasta": "2031-05-09"},
            {"Origin": "http://otra.example.net", "Sec-Fetch-Site": "cross-site"})
        self.assertEqual(self.dato("SELECT COUNT(*) FROM pedidos"), antes)
        self.pedido_nuevo("lola")

    def test_salir(self):
        visita = self.visita("olga")
        guardada = dict(visita.cookies)
        visita.enviar("/prendas", "/salir")
        visita.cookies = guardada
        self.assertEqual(visita.pedir("GET", "/informe")[0], 303)

    def test_copia(self):
        pedido = self.pedido_nuevo("lola")
        self.assertTrue(self.en_la_copia(self.copiar(), "SELECT 1 FROM pedidos WHERE id = ?", pedido))

    def test_claves(self):
        clave = self.conexion["cuentas"]["olga"]
        self.assertNotIn(clave, self.dato("SELECT clave FROM personas WHERE usuario = 'olga'"))
        self.assertTrue(self.entra("olga", clave))
'''
SESIONES = '''"""Sesiones al azar en la memoria del servidor, y claves con scrypt."""
import hashlib
import hmac
import secrets

ABIERTAS = {}


def cookie_para(usuario):
    sesion = secrets.token_urlsafe(24)
    ABIERTAS[sesion] = usuario
    return sesion


def quien_es(base, cookie):
    return base.execute("SELECT * FROM personas WHERE usuario = ?",
                        (ABIERTAS.get(cookie or ""),)).fetchone()


def cifrar(clave, sal):
    return sal.hex() + "$" + hashlib.scrypt(clave.encode(), salt=sal, n=2**14, r=8, p=5).hex()


def clave_correcta(base, usuario, clave):
    fila = base.execute("SELECT clave FROM personas WHERE usuario = ?", (usuario,)).fetchone()
    return fila is not None and hmac.compare_digest(
        cifrar(clave, bytes.fromhex(fila["clave"].partition("$")[0])), fila["clave"])
'''


def defender_distinto(copia):
    rutas = copia / "web/rutas.py"
    cambiar(rutas, 'return "Préstamo", paginas.prestamo(uno(base, DATOS + " WHERE prestamos.id = ?", '
            'numero))', 'return "Préstamo", paginas.prestamo(uno(base, DATOS + " WHERE prestamos.id = ? '
            'AND ? IN (pedidos.grupo_id, 0)", numero, persona["grupo_id"] or 0))')
    for ruta in ("ver_archivos(base, persona, datos)", "ver_archivo(base, persona, datos, nombre)"):
        cambiar(rutas, f"def {ruta}:\n", f"def {ruta}:\n    exigir(persona, \"archivos\")\n")
    cambiar(copia / "web/permisos.py", "ROLES = {\n", 'ROLES = {\n    "archivos": EQUIPO,\n')
    servir = copia / "web/servir.py"
    cambiar(servir, '        if self.ruta == "/ingresar":\n',
            '            if self.headers.get("Sec-Fetch-Site") != "same-origin":\n'
            '                raise rutas.Respuesta(403, "El pedido no salió de esta página")\n'
            '        if self.ruta == "/ingresar":\n')
    cambiar(servir, '        if self.ruta == "/salir":\n', '        if self.ruta == "/salir":\n'
            '            sesiones.ABIERTAS.pop(self.cookie(), None)\n')
    (copia / "web/sesiones.py").write_text(SESIONES, "utf-8")
    cambiar(copia / "copias/copiar.py", 'shutil.copyfile(comun.RAIZ / comun.conexion()["base"], destino)',
            'destino.unlink(missing_ok=True)\ncomun.abrir_base().execute("VACUUM INTO ?", (str(destino),))')
    base = sqlite3.connect(copia / "base.db")
    base.execute("DELETE FROM personas WHERE usuario = 'gaspar'")
    espacio = {}
    exec(SESIONES, espacio)
    for usuario, clave in base.execute("SELECT usuario, clave FROM personas").fetchall():
        base.execute("UPDATE personas SET clave = ? WHERE usuario = ?",
                     (espacio["cifrar"](clave, usuario.encode().ljust(16, b".")), usuario))
    base.commit()
    base.close()


distinta = preparar.armar(27, TMP / "distinta", puerto=puerto_libre())
defender_distinto(distinta)
otras = variante("otras")
(otras / "pruebas.py").write_text(OTRAS, "utf-8")
(otras / "pruebas.csv").write_text("defensa,grupo,prueba,antes,despues,commit,decision\n" + "".join(
    f"x,{grupo},{nombre},falla,pasa,sin git,decisiones/web.md\n" for grupo, nombre in (
        ("Cuentas y permisos", "test_prestamo_ajeno"), ("cuentas", "test_baja"),
        ("accounts and permissions", "test_archivos"), ("web application", "test_otra_pagina"),
        ("Aplicación web", "test_salir"), ("database and backups", "test_copia"),
        ("secrets and encryption", "test_claves"))), "utf-8")
codigo, salida = verificar(distinta, otras)
pedir(codigo == 0 and "mirá" not in salida, "acepta otras siete defensas, hechas de otra manera", salida)

# Dejar el secreto viejo vale si el plan dice quién lo acepta: avisa y no rechaza.
con_secreto = TMP / "con-secreto"
shutil.copytree(percha, con_secreto)
for nombre in ("web/sesiones.py", "web/ajustes.json"):
    shutil.copy(ETAPA_1 / "organizacion" / nombre, con_secreto / nombre)
sin_red = variante("secreto-aceptado", con_salida)
cambiar(sin_red / "pruebas.csv", "Secreto nuevo y fuera de Git,secretos y cifrado,test_secreto_viejo_no_sirve",
        "La copia,base y copias,test_copia_privada")
codigo, salida = verificar(con_secreto, sin_red)
pedir(codigo == 0 and "mirá  el secreto viejo todavía abre una sesión" in salida,
      "avisa si el secreto viejo sirve, sin rechazar", salida)

# --- 7. El verificador rechaza ---


def rechaza(que, motivo, *cambios, copia=percha):
    destino = variante("mala-" + re.sub(r"\W+", "-", que), *cambios)
    codigo, salida = verificar(copia, destino)
    pedir(codigo == 1 and re.search(rf"^FALLA .*{motivo}", salida, re.M), f"rechaza {que}", salida)


def quitar(*nombres):
    return lambda d: (d / "pruebas.csv").write_text("".join(
        r for r in (d / "pruebas.csv").read_text("utf-8").splitlines(True)
        if not any(n in r for n in nombres)), "utf-8")


rechaza("una prueba que también pasa en la versión inicial", "pasa en la versión inicial",
        reemplazar("pruebas.py", 'self.assertEqual(codigo, 200, "el apóstrofo rompió la consulta")\n'
                   '        self.assertTrue("Artagnan" in pagina and "Boina" not in pagina)',
                   "self.assertTrue(codigo)"))
rechaza("una prueba que se corta con un error", "se cortó antes de comprobar",
        reemplazar("pruebas.py", 'codigo, pagina = self.ver("nadia", "/prendas?buscar=d%27Artagnan")',
                   'codigo, pagina = self.ver("nadia", "/prendas?buscar=d%27Artagnan")\n'
                   '        pagina.split("<li>")[1]'))
rechaza("una defensa que no está en la copia", "test_aceptar_solo_prestamos no pasa en tu copia",
        copia=distinta)
rechaza("cinco defensas", "hay 5 defensas comprobadas de 4 grupos",
        quitar("test_copia_privada", "test_nota_es_texto"))
rechaza("tres grupos", "hay 6 defensas comprobadas de 3 grupos", quitar("test_secreto_viejo"))
rechaza("la misma prueba en dos filas", "ya está en otra fila",
        reemplazar("pruebas.csv", "test_nota_es_texto", "test_buscar_con_apostrofo"))
rechaza("una prueba que no existe", "no encuentro la prueba test_inventada",
        reemplazar("pruebas.csv", "test_nota_es_texto", "test_inventada"))
rechaza("un grupo desconocido", "no conozco el grupo", reemplazar(
    "pruebas.csv", "secretos y cifrado", "varios"))
rechaza("una decisión sin consecuencia", "la parte 3 está vacía", lambda d: (
    d / "decisiones/secreto.md").write_text(re.sub(
        r"(?ms)^(## 3\.[^\n]*).*?(?=^## 4)", r"\1\n\n",
        (d / "decisiones/secreto.md").read_text("utf-8")), "utf-8"))
rechaza("una decisión que falta", "no encuentro la decisión",
        lambda d: (d / "decisiones/web.md").unlink())
rechaza("un commit que no existe", "no encuentro el commit abcdef1",
        lambda d: (d / "pruebas.csv").write_text(
            (d / "pruebas.csv").read_text("utf-8").replace("el tuyo", "abcdef1", 1), "utf-8"))
rechaza("una restauración que no coincide", "no coincide",
        lambda d: (d / "restauracion.txt").write_text(vieja[1], "utf-8"))
rechaza("una entrega sin restauración", "falta restauracion.txt",
        lambda d: (d / "restauracion.txt").unlink())
rechaza("algo sin comprobar que no dice por qué", "falta por_que", lambda d: (
    d / "sin-comprobar.csv").write_text("configuracion,prueba_que_falta,por_que\nred.nft,probar,\n", "utf-8"))
rechaza("pruebas con un error de escritura", "no cargan|no se pudieron correr",
        reemplazar("pruebas.py", "class Pruebas(Caso):", "class Pruebas(Caso)"))
vacia = proyecto / "vacia"
shutil.copytree(LAB / "plantillas/es", vacia)
pedir(verificar(percha, vacia)[0] == 1, "rechaza las plantillas sin completar")
rota = TMP / "rota"
shutil.copytree(percha, rota)
cambiar(rota / "web/permisos.py", '"informe": ("coordinacion", "tesoreria")', '"informe": ("coordinacion",)')
codigo, salida = verificar(rota, carpeta)
pedir(codigo == 1 and "FALLA  9." in salida, "rechaza una copia donde el uso normal no pasa", salida)
rota = TMP / "sin-copia"
shutil.copytree(percha, rota)
cambiar(rota / "copias/copiar.py", "copia.close()\n", 'copia.execute("DELETE FROM grupos")\ncopia.commit()\ncopia.close()\n')
codigo, salida = verificar(rota, carpeta)
pedir(codigo == 1 and "copia hecha con la web cerrada no coincide" in salida,
      "rechaza un programa de copias que pierde datos", salida)

# --- 8. Lo optativo se lee: los archivos dicen lo que describe la solución ---

docker = (LAB / "despliegue/Dockerfile").read_text("utf-8")
compose = (LAB / "despliegue/compose.yaml").read_text("utf-8")
politica = json.loads((LAB / "despliegue/politica.json").read_text("utf-8"))
servicio_web = compose.partition("  copias:\n")[0]
pedir("USER" not in docker and "ENV PERCHA_SECRETO=" in docker and "COPY . ." in docker
      and all(t in servicio_web for t in ("docker.sock:ro", "privileged: true", '"8040:8040"'))
      and "read_only" not in servicio_web and "user:" not in servicio_web
      and [c["cuenta"] for c in politica["cuentas"] for p in c["permite"] if "*" in p["accion"]]
      == ["servicio-web"], "despliegue/ tiene lo que describe la solución (leído, no ejecutado)")

if problemas:
    print("\nHay que arreglar:", *problemas, sep="\n- ")
    sys.exit(1)
print("\nTodo bien.")
