"""Mantenimiento: lo llama probar.sh. Tiene las respuestas."""
import contextlib
import io
import os
import platform
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

LAB, CLASE = Path(sys.argv[1]), Path(sys.argv[2])
TRABAJO = LAB / "trabajo"
sys.path.insert(0, str(LAB))
import revisar
IDIOMAS = [p for p in ("solucion-practica.md", "solucion-practica.en.md") if (CLASE / p).exists()]


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def correr(*orden, carpeta=LAB, **entorno):
    r = subprocess.run(orden, cwd=carpeta, env=dict(os.environ, **entorno), encoding="utf-8",
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


def check(que, bien, texto=None, motivo=""):
    """Revisa como check.sh. Solo «todo» arranca otro proceso; el resto llama a revisar.py desde acá."""
    if que == "todo":
        codigo, salida = correr("bash", "check.sh")
    else:
        papel = io.StringIO()
        with contextlib.redirect_stdout(papel):
            codigo = revisar.main(que)
        salida = papel.getvalue()
    if (codigo == 0) != bien or (texto and texto not in salida):
        falla(f"check.sh {que}, {motivo}: se esperaba {'bien' if bien else 'mal'} y «{texto}»\n{salida}")
    return salida


def bloques(archivo, lenguaje):
    return re.findall(rf"^```{lenguaje}\n(.*?)^```", (CLASE / archivo).read_text(encoding="utf-8"), re.S | re.M)


def el_bloque(archivo, lenguaje, contiene):
    halla = [b for b in bloques(archivo, lenguaje) if contiene in b]
    if len(halla) != 1:
        falla(f"{archivo}: hay {len(halla)} bloques {lenguaje} con «{contiene}»")
    return halla[0]


def publicado(salida, contiene):
    """Cada renglón del bloque publicado sale tal cual, en los dos idiomas."""
    for archivo in IDIOMAS:
        for renglon in el_bloque(archivo, "text", contiene).splitlines():
            if renglon.rstrip() not in [r.rstrip() for r in salida.splitlines()]:
                falla(f"{archivo} publica «{renglon}» y no sale:\n{salida}")


print(platform.platform(), "Python", platform.python_version(), "SQLite", sqlite3.sqlite_version)

print("== sin completar")
correr("bash", "preparar.sh")
if correr("bash", "preparar.sh")[0] == 0:
    falla("preparar.sh pisó trabajo/")
check("casos", False, "van por lo menos 8", "sin completar")
check("regla", False, "le quedan ____", "sin completar")
check("rotas", False, "version-4 pasa todas", "sin completar")

print("== parte 2: los casos")
CASOS = el_bloque(IDIOMAS[0], "text", "nombre,hora")
for archivo in IDIOMAS[1:]:
    if el_bloque(archivo, "text", "nombre,hora") != CASOS:
        falla(f"{archivo}: los casos son otros")
casos = TRABAJO / "casos.csv"
renglones = CASOS.splitlines()


def con_casos(texto):
    casos.write_text(texto, encoding="utf-8")


con_casos(CASOS)
publicado_casos = check("casos", True, "Los 8 casos coinciden con la hipótesis.", "la solución")
for motivo, texto in (("con punto y coma", CASOS.replace(",", ";")), ("con «si»", CASOS.replace(",sí", ",si")),
                      ("en inglés", CASOS.replace(",sí", ",yes")), ("con fin de línea de Windows", CASOS.replace("\n", "\r\n")),
                      ("con BOM y renglones vacíos", "\ufeff" + CASOS + "\n\n"),
                      ("con otra lista por fallo", CASOS.replace("libros,éxito", "socios,fallo")),
                      ("nueve", CASOS + "mismo segundo,14:00:00,servidor,,exportar,socios,éxito,sí\n")):
    con_casos(texto)
    check("casos", True, "coinciden con la hipótesis", motivo)
con_casos(CASOS + "todo junto,13:00:00,pc-camion,tomas,exportar,libros,éxito,no\n")
check("casos", True, "cambia 3 cosas", "un caso que cambia todo se avisa y no se rechaza")
for motivo, texto, dice in (
        ("siete", "\n".join(renglones[:-1]), "tenés 7"),
        ("dos iguales", "\n".join(renglones[:-1] + [renglones[1].replace("a los cinco", "otro")]), "es el mismo evento"),
        ("un sí equivocado", CASOS.replace("exportar,libros,éxito,no", "exportar,libros,éxito,sí"), "«otra lista» dice sí"),
        ("el vacío como no", CASOS.replace("servidor,,exportar,socios,éxito,sí", "servidor,,exportar,socios,éxito,no"), "«actor vacío» dice no"),
        ("sin borde", CASOS.replace("14:10:00", "14:06:00").replace("14:10:01", "14:20:00"), "justo en el borde"),
        ("sin vacío", CASOS.replace("servidor,,", "servidor,rocio,"), "actor vacío"),
        ("falta una coma", CASOS.replace("servidor,,exportar", "servidor,exportar"), "tiene 7 datos"),
        ("hora mal", CASOS.replace("13:58:00", "13:58"), "no entiendo la hora"),
        ("resultado mal", CASOS.replace("libros,éxito", "libros,ok"), "resultado va con")):
    con_casos(texto)
    check("casos", False, dice, motivo)
con_casos(CASOS)

print("== parte 2: la línea repetida")
prueba = TRABAJO / "test_regla.py"
ORIGINAL = prueba.read_text(encoding="utf-8")
REPETIDA = el_bloque(IDIOMAS[0], "python", "def test_repetida")
MARCA = "    # Acá va tu prueba de la línea repetida: def test_repetida(self):\n"
if MARCA not in ORIGINAL:
    falla("test_regla.py cambió")
prueba.write_text(ORIGINAL.replace(MARCA, REPETIDA), encoding="utf-8")

print("== parte 3: la regla")
regla = TRABAJO / "regla.sql"
INICIAL = regla.read_text(encoding="utf-8")
REGLA = el_bloque(IDIOMAS[0], "sql", "IS NOT 'copias'")
completa = INICIAL
for hueco in ("'socios'", "e.equipo", "0", "600"):
    completa = completa.replace("____", hueco, 1)
AQUI = "  -- acá va la excepción del servicio de copias\n"
con_not = completa.replace(AQUI, "  AND NOT e.actor = 'copias'\n")
limpia = "\n".join(r for r in completa.replace(AQUI, "  AND e.actor IS NOT 'copias'\n").splitlines() if not r.startswith("--"))
if limpia.strip() != REGLA.strip():
    falla("la regla publicada no es la inicial completada")

regla.write_text(con_not, encoding="utf-8")
codigo, salida = correr(sys.executable, "-m", "unittest", carpeta=TRABAJO)
for texto in ("[actor vacío]", "Lists differ: [] != ['E1']", "FAILED (failures=1)"):
    if texto not in salida:
        falla(f"con NOT se esperaba «{texto}»\n{salida}")
check("regla", False, "«actor vacío»: tenía que avisar y calló", "con NOT")
salida = correr(sys.executable, "correr.py")[1]
if "base.log:9" in salida or "2 avisos" not in salida:
    falla(f"con NOT se esperaban dos avisos, sin base.log:9\n{salida}")

regla.write_text(REGLA, encoding="utf-8")
codigo, salida = correr(sys.executable, "-m", "unittest", carpeta=TRABAJO)
if codigo or "Ran 2 tests" not in salida:
    falla(salida)
JOIN = """WITH s AS (SELECT * FROM eventos WHERE fuente = 'ingresos' AND accion = 'sudo' AND resultado = 'éxito')
SELECT DISTINCT e.hora, e.id FROM eventos e JOIN s ON s.equipo = e.equipo
AND strftime('%s', e.hora) >= strftime('%s', s.hora) AND strftime('%s', e.hora) - 600 <= CAST(strftime('%s', s.hora) AS INTEGER)
WHERE e.fuente = 'base' AND e.accion = 'exportar' AND e.objeto = 'socios' AND e.resultado = 'éxito'
AND e.repite IS NULL AND (e.actor <> 'copias' OR e.actor IS NULL)"""
SI, NO = True, False
variantes = [
    (SI, "la solución", REGLA, "cumple la hipótesis"),
    (SI, "con un comentario que trae ____", "-- ____\n" + REGLA, "cumple"),
    (SI, "con <> o vacío", REGLA.replace("e.actor IS NOT 'copias'", "(e.actor <> 'copias' OR e.actor IS NULL)"), "cumple"),
    (SI, "con coalesce", REGLA.replace("e.actor IS NOT 'copias'", "coalesce(e.actor, '') <> 'copias'"), "cumple"),
    (SI, "con JOIN y DISTINCT", JOIN, "cumple"),
    (NO, "con JOIN sin DISTINCT", JOIN.replace("DISTINCT ", ""), "más de una vez"),
    (NO, "con <>", REGLA.replace("IS NOT 'copias'", "<> 'copias'"), "«actor vacío»"),
    (NO, "sin excepción", REGLA.replace("  AND e.actor IS NOT 'copias'\n", ""), "«actor copias»: avisó"),
    (NO, "sin repite", REGLA.replace("  AND e.repite IS NULL\n", ""), "«línea repetida»: avisó"),
    (NO, "por la misma cuenta", REGLA.replace("s.equipo = e.equipo", "s.equipo = e.equipo AND s.actor = e.actor"), "«cinco minutos después»"),
    (NO, "601", REGLA.replace("600", "601"), "«601 segundos después»"),
    (NO, "desde 1", REGLA.replace("BETWEEN 0", "BETWEEN 1"), "«en el mismo segundo»"),
    (NO, "con julianday", REGLA.replace("strftime('%s', e.hora) - strftime('%s', s.hora)", "(julianday(e.hora) - julianday(s.hora)) * 86400"), "«600 segundos después»"),
    (NO, "sin mirar el resultado", REGLA.replace("  AND e.resultado = 'éxito'\n", ""), "«exportación que falló»"),
    (NO, "por hora de reloj", REGLA.replace("strftime('%s', e.hora) - strftime('%s', s.hora) BETWEEN 0 AND 600", "substr(e.hora, 1, 13) = substr(s.hora, 1, 13)"), "«cruza el cambio de hora»"),
    (NO, "sin columna id", REGLA.replace("e.id, ", ""), "columna que se llame id"),
    (NO, "mal escrita", REGLA.replace("EXISTS (", "EXISTS "), "SQLite no pudo"),
    (NO, "que borra", "DELETE FROM eventos", "SQLite no pudo"),
    (NO, "vacía", "", "no devuelve filas"),
]
for bien, motivo, sql, dice in variantes:
    if bien is NO and sql in (REGLA, JOIN):
        falla(f"la variante «{motivo}» no cambió nada")
    regla.write_text(sql, encoding="utf-8")
    check("regla", bien, dice, motivo)
regla.write_text(REGLA, encoding="utf-8")

print("== parte 3: los tres actores")
for archivo in [p.replace("solucion-practica", "practica") for p in IDIOMAS]:
    orden = re.search(r'python3 -c "\n(.*?)\n   "', (CLASE / archivo).read_text(encoding="utf-8"), re.S).group(1)
    orden = "\n".join(r[3:] for r in orden.splitlines())
    publicado(correr(sys.executable, "-c", orden)[1], "copias (0, 0)")

print("== parte 4: al revés")
sin_repite = "".join(r for r in REGLA.splitlines(True) if "repite" not in r)
(TRABAJO / "sin-repite.sql").write_text(sin_repite, encoding="utf-8")
codigo, salida = correr(sys.executable, "-m", "unittest", carpeta=TRABAJO, REGLA="sin-repite.sql")
if "['E1', 'E2'] != ['E1']" not in salida or "failures=1" not in salida:
    falla(salida)
publicado(check("rotas", True, "cuatro versiones rotas", "la solución"), "== rotas")
for version, nombre in ((1, "antes del sudo"), (2, "actor vacío"), (3, "otro equipo"), (4, "justo en el borde")):
    con_casos("\n".join(r for r in renglones if not r.startswith(nombre + ",")) + "\n")
    salida = check("rotas", False, f"version-{version} pasa todas", f"sin «{nombre}»")
    if salida.count("FALTA  ") != 1:
        falla(f"sin «{nombre}» se tenía que escapar una sola\n{salida}")
con_casos(CASOS.replace("libros,éxito,no", "libros,éxito,sí"))
check("rotas", False, "Corregí primero la prueba", "un caso equivocado")
con_casos(CASOS)
prueba.write_text(ORIGINAL, encoding="utf-8")
check("rotas", False, "falta test_repetida", "sin test_repetida")
prueba.write_text(ORIGINAL.replace(MARCA, "    def test_mal(self):\n        nada()\n"), encoding="utf-8")
check("rotas", False, "NameError", "una prueba con un error de Python")
prueba.write_text(ORIGINAL.replace(MARCA, "  def test_mal(self):\n"), encoding="utf-8")
check("rotas", False, "IndentationError", "una prueba mal sangrada")
prueba.write_text(ORIGINAL.replace(MARCA, REPETIDA), encoding="utf-8")
check("todo", True, "cuatro versiones rotas", "todo junto")

print("== parte 5: el día")
publicado(correr(sys.executable, "correr.py")[1], "3 avisos")
salida = correr(sys.executable, "correr.py", "senales")[1]
if not re.search(r"^base +servidor +13:00 14:00 15:00$", salida, re.M):
    falla(salida)
salida = correr(sys.executable, "correr.py", "ver")[1]
if salida.count("exportar") != 10 or "señal" in salida:
    falla(salida)


def base(filas):
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE eventos (id, hora, equipo, actor, accion, objeto, resultado, repite)")
    for f in filas:
        f = dict(dict.fromkeys(("equipo", "actor", "objeto", "repite")), resultado="éxito", **f)
        f["hora"] = f"2026-11-12T{f['hora']}Z"
        con.execute("INSERT INTO eventos VALUES (:id, :hora, :equipo, :actor, :accion, :objeto, :resultado, :repite)", f)
    return con


def ids(sql, filas):
    return [f[0] for f in base(filas).execute(sql)]


print("== el error plantado")
for archivo in [p.replace("solucion-practica", "error") for p in IDIOMAS]:
    sql = el_bloque(archivo, "sql", "recetas")
    tabla = re.findall(r"^\| (P\d) \| (\S+) \| (\S+) \| (\S+) \| (\S+) \| (\S+) \|$", (CLASE / archivo).read_text(encoding="utf-8"), re.M)
    if len(tabla) != 6:
        falla(f"{archivo}: hay {len(tabla)} pruebas")
    permiso = dict(id="C", hora="10:00:00", equipo="cocina", accion="cambiar permiso")

    def borrado(**cambios):
        return dict(dict(id="B", hora="10:04:00", equipo="cocina", actor="vera", accion="borrar", objeto="recetas"), **cambios)

    def pasan(sql):
        return [n for n, h, e, a, o, si in tabla
                if bool(ids(sql, [permiso, borrado(hora=h.zfill(8), equipo=e, actor=a, objeto=o)])) != (si in ("Sí", "Yes"))]

    sin_equipo = sql.replace("    AND p.equipo = b.equipo\n", "")
    resultados = [
        ids(sql, [permiso, borrado(hora="10:05:00")]) == ["B"],
        ids(sql, [permiso, borrado(hora="10:00:00")]) == [],
        ids(sql, [permiso, borrado(actor=None)]) == ["B"],
        ids(sql, [permiso, borrado(), borrado(id="B2", repite="B")]) == ["B"],
        ids(sql, [permiso, dict(permiso, id="C2", hora="10:02:00"), borrado()]) == ["B", "B"],
        sin_equipo != sql and pasan(sin_equipo) == ["P3"],
        pasan(sql.replace("300", "120")) == ["P1"],
        pasan(sql.replace("300", "600")) != [],
    ]
    if pasan(sql) or [n for n, r in enumerate(resultados, 1) if not r] != [3, 5, 8]:
        falla(f"{archivo}: fallan {pasan(sql)} y las equivocadas son {resultados}")
    arreglo = sql.replace("b.actor NOT IN ('limpieza', 'copias')", "(b.actor IS NULL OR b.actor NOT IN ('limpieza', 'copias'))")
    if ids(arreglo, [permiso, borrado(actor=None)]) != ["B"] or pasan(arreglo):
        falla(f"{archivo}: el arreglo de la 3 no anda")

print("== parte 7: los barriletes")
for archivo in [p.replace("solucion-practica", "practica") for p in IDIOMAS]:
    sql = el_bloque(archivo, "sql", "planos")
    filas = []
    for renglon in el_bloque(archivo, "text", "I1 ").splitlines()[1:]:
        i, hora, actor, accion, objeto, resultado = renglon.split()
        filas.append(dict(id=i, hora=hora, actor=None if actor == "-" else actor, accion=accion, objeto=objeto))
        if resultado != "éxito":
            filas[-1]["accion"] += " que falló"
    arreglada = sql.replace("i.actor = b.actor", "(i.actor = b.actor OR b.actor IS NULL)")
    carla = dict(id="X", hora="10:02:00", actor="carla", accion="borrar", objeto="planos")
    if (ids(sql, filas), ids(arreglada, filas + [carla]), ids(sql.replace("i.actor = b.actor", "i.actor IS b.actor"), filas)) \
            != (["B1", "B4"], ["B1", "B2", "B4"], ["B1", "B4"]):
        falla(f"{archivo}: los barriletes dan otra cosa")
print("Todo bien.")
