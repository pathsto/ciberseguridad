"""Mantenimiento: corre el código que publica la solución y prueba revisar.py con otras versiones. Tiene las respuestas."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from comun import leer_datos
from fake_model import fake_model

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases/10-una-consulta-que-corre"
CUENTAS = (1, 2, 0, 5, 5, 3, 0, 137)
DAN = (1, 0, 0, 7, 3, 3, 0, 100)
MAL = ("C-2", "C-4", "C-5", "C-8")
problemas = 0


def exigir(bien, texto, detalle=""):
    global problemas
    problemas += not bien
    print("bien " if bien else "MAL  ", texto + ("" if bien or not detalle else "\n" + detalle))


def bloques(archivo, lenguaje):
    texto = (CLASE / archivo).read_text("utf-8")
    encontrados = re.findall(rf"^( *)```{lenguaje}\n(.*?)^\1```$", texto, re.M | re.S)
    return [re.sub(rf"^{margen}", "", cuerpo, flags=re.M) for margen, cuerpo in encontrados]


def correr(carpeta, *partes):
    entorno = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=60, env=entorno)
    return r.returncode, r.stdout + r.stderr


def cambiar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def completar(carpeta, palabras=("bien", "mal")):
    ids = [p["id"] for p in fake_model()]
    (carpeta / "cuentas.txt").write_text("".join(f"{i}: {n}\n" for i, n in zip(ids, CUENTAS)), "utf-8")
    (carpeta / "prediccion.txt").write_text("".join(f"{i}: {palabras[i in MAL]}\n" for i in ids), "utf-8")


def principal():
    print("Python", sys.version.split()[0])
    exigir(sys.version_info >= (3, 9), "Python 3.9 o posterior")
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal) / "lab"
        shutil.copytree(LAB, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
        probar(carpeta)
    if problemas:
        sys.exit(f"\nProblemas: {problemas}")
    print("\nTodo como se espera.")


def probar(carpeta):
    programa, corregidas = carpeta / "consultar.py", carpeta / "corregidas.py"
    inicial, vacias = programa.read_text("utf-8"), corregidas.read_text("utf-8")

    print("\n== como se entrega")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 19." in salida, "sin completar, falla en diecinueve", salida)
    antes = correr(carpeta, "correr.py", "limites")[1]
    exigir("completá cuentas.txt" in correr(carpeta, "correr.py", "agente")[1], "correr.py pide primero las cuentas")
    completar(carpeta)
    (carpeta / "prediccion.txt").write_text("C-1: quizás\n", "utf-8")
    exigir("completá prediccion.txt" in correr(carpeta, "correr.py", "agente")[1], "y después la predicción")
    exigir(correr(carpeta, "correr.py")[0] == 1, "sin opciones, explica el uso")

    print("\n== el código de la solución, en los dos idiomas")
    es, en = bloques("solucion-practica.md", "python"), bloques("solucion-practica.en.md", "python")
    exigir(len(es) == 3 and es == en, "es el mismo en español y en inglés")
    comienzo = inicial.split("def autorizar(", 1)[0]
    buena, bien = comienzo + es[0] + "\n\n" + es[1], es[2]
    programa.write_text(buena, "utf-8")
    corregidas.write_text(bien, "utf-8")
    completar(carpeta, ("right", "wrong"))
    en_ingles = correr(carpeta, "correr.py", "agente")
    completar(carpeta)
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 0 and "Todo bien." in salida and "FALLA" not in salida, "revisar.py la acepta", salida)
    salidas = [antes] + [correr(carpeta, "correr.py", *que)[1] for que in (
        ("limites",), ("agente",), ("corregidas",), ("C-8", "200"))]
    exigir(en_ingles == (0, salidas[2]), "la predicción vale también en inglés")
    exigir([int(n) for n in re.findall(r"filas: (\d+)  ->", salidas[2])] == list(DAN), "las ocho dan lo que dice la solución")
    exigir(salidas[2].count("DISTINTO") == 4 and "filas: 137  -> igual" in salidas[4], "cuatro distintas, y 137 con tope 200")
    for tope in ("0", "x", "-1"):
        exigir(correr(carpeta, "correr.py", "C-8", tope)[0] == 1, f"no acepta el tope {tope}")

    print("\n== lo que muestra la práctica")
    for archivo in ("practica.md", "practica.en.md"):
        exigir([b.strip() for b in bloques(archivo, "text")] == [s.strip() for s in salidas],
               f"las salidas guardadas en {archivo} son estas")
        exigir([b.strip() for b in bloques(archivo, "sql")][:8] == [p["sql"] for p in fake_model()],
               f"el SQL en {archivo} es el del fake model")
        texto = (CLASE / archivo).read_text("utf-8")
        exigir(all(f"`desde`: {p['desde']}. `hasta`: {p['hasta']}." in texto for p in fake_model()), "y los períodos, también")
        sueltas = [f for f in leer_datos()["ingresos"] if not 23 <= f["id"] <= 159]
        vacio = "(blank)" if ".en." in archivo else "(vacío)"
        exigir(len(sueltas) == 24 and all(
            f"| {f['id']} | {int(f['hora'][8:10])}, {f['hora'][11:19]} | {f['equipo']} | {f['cuenta']} | "
            f"{f['origen'] or vacio} | {f['resultado']} |" in texto for f in sueltas), "la tabla es la de la base")

    print("\n== otras versiones correctas")
    for nombre, texto in programas_correctos(buena, comienzo).items():
        programa.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 0, nombre, salida)
    programa.write_text(buena, "utf-8")
    for nombre, texto in correcciones_correctas(bien).items():
        corregidas.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py", "5")
        exigir(codigo == 0, nombre, salida)

    print("\n== versiones con un error")
    for nombre, texto in correcciones_incorrectas(bien, vacias).items():
        corregidas.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py", "5")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)
    corregidas.write_text(bien, "utf-8")
    for nombre, texto in programas_incorrectos(buena).items():
        programa.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)


OTRA = '''def autorizar(accion, tabla, columna, base, origen):
    lectura = accion == sqlite3.SQLITE_READ and tabla in ("ingresos", "equipos")
    permitido = lectura or accion in (sqlite3.SQLITE_SELECT, sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE)
    return sqlite3.SQLITE_OK if permitido else sqlite3.SQLITE_DENY


def abrir(ruta):
    uri = f"{direccion(ruta)}?mode=ro"
    con = sqlite3.connect(uri, uri=True)
    con.set_authorizer(lambda *datos: autorizar(*datos))
    return con


def consultar(conexion, pedido, tope=100):
    r = {"final": "error", "filas": [], "cortado": False, "completa": completa(pedido), "motivo": ""}
    try:
        todas = list(conexion.execute(pedido["sql"], {"desde": pedido["desde"], "hasta": pedido["hasta"]}))
    except Exception as error:
        r["motivo"] = f"it failed: {error}"
        return r
    r.update(filas=todas[0:tope], cortado=len(todas) > tope)
    r["final"] = "con_filas" if todas else ("sin_filas_completa" if r["completa"] else "sin_filas_con_huecos")
    return r


def frase(p, r):
    n = len(r["filas"])
    where = f"{p['fuente']} ({' and '.join(p['equipos'])}), {p['desde']} to {p['hasta']}"
    if r["final"] == "error":
        return f"I looked for {p['busca']} in {where}. It could not be run, so nothing is known: {r['motivo']}"
    much = f"at least {n + 1} rows, only {n} shown" if r["cortado"] else f"{n} rows"
    gaps = "" if r["completa"] else " Some logs are missing, so this is a minimum."
    return f"I looked for {p['busca']} in {where}: {much}.{gaps}"
'''


def programas_correctos(buena, comienzo):
    return {
        "todo escrito de otra manera, con la frase en inglés": comienzo + OTRA,
        "la frase en renglones, con la cantidad primero": buena.split("def frase(")[0] + '''def frase(pedido, respuesta):
    if respuesta["motivo"]:
        return "No se sabe. " + respuesta["motivo"]
    renglones = ["Son " + str(len(respuesta["filas"])) + (" o más" if respuesta["cortado"] else "")]
    renglones += [pedido["busca"], pedido["fuente"], *pedido["equipos"], pedido["desde"], pedido["hasta"]]
    renglones.append("fuente completa" if respuesta["completa"] else "fuente con huecos")
    return "\\n".join(renglones)
''',
    }


def programas_incorrectos(buena):
    c = lambda viejo, nuevo: cambiar(buena, viejo, nuevo)
    leer = "accion == sqlite3.SQLITE_READ and tabla in PERMITIDAS"
    return {
        "abre para escribir": c('direccion(ruta) + "?mode=ro", uri=True', "ruta"),
        "no registra autorizar": c("    conexion.set_authorizer(autorizar)\n", ""),
        "abrir no devuelve nada": c("    conexion.set_authorizer(autorizar)\n    return conexion", "    conexion.set_authorizer(autorizar)"),
        "rechaza solo huespedes": c(leer, 'accion == sqlite3.SQLITE_READ and tabla != "huespedes"'),
        "ignora en lugar de rechazar": c("return sqlite3.SQLITE_DENY", "return sqlite3.SQLITE_IGNORE"),
        "deja pasar cualquier acción sobre las permitidas": c(leer, "tabla in PERMITIDAS"),
        "se olvida de las funciones": c("(sqlite3.SQLITE_SELECT, sqlite3.SQLITE_FUNCTION)", "(sqlite3.SQLITE_SELECT,)"),
        "deja agregar filas": c("(sqlite3.SQLITE_SELECT, sqlite3.SQLITE_FUNCTION)",
                                "(sqlite3.SQLITE_SELECT, sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_INSERT)"),
        "permite una sola tabla": c("tabla in PERMITIDAS", 'tabla == "ingresos"'),
        "pide justo el tope": c("fetchmany(tope + 1)", "fetchmany(tope)"),
        "avisa el corte cuando son justo las del tope": c("len(filas) > tope", "len(filas) >= tope"),
        "devuelve una de más": c("filas[:tope]", "filas"),
        "no mira los huecos": c('elif respuesta["completa"]:', "elif True:"),
        "toma un error por vacío": c('        respuesta["motivo"] = str(error)\n', '        respuesta["final"] = "sin_filas_completa"\n'),
        "no anota el motivo": c('        respuesta["motivo"] = str(error)\n', ""),
        "no atrapa los errores": c("except (sqlite3.Error, sqlite3.Warning) as error", "except KeyError as error"),
        "la frase no dice los equipos": c("', '.join(pedido['equipos'])", "len(pedido['equipos'])"),
        "la frase nombra un solo equipo": c("', '.join(pedido['equipos'])", "pedido['equipos'][0]"),
        "la frase no dice las horas": c("desde {pedido['desde']} hasta {pedido['hasta']}. ", ""),
        "la frase no dice qué se buscó": c("{pedido['busca']} ", ""),
        "la frase calla el corte": c('if respuesta["cortado"]:', "if False:"),
        "la frase calla los huecos": c('if not respuesta["completa"]:', "if False:"),
        "la frase calla los huecos cuando hay filas": c('if not respuesta["completa"]:', 'if respuesta["final"] == "sin_filas_con_huecos":'),
        "la frase escribe el cero con letras": c('f"Filas: {cantidad}."', "f\"Filas: {cantidad or 'ninguna'}.\""),
        "la frase calla el motivo": c("({respuesta['motivo']})", ""),
        "tiene un error de escritura": buena + "\n  x = \n",
    }


def con(id, **cambios):
    return f'\nCORREGIDAS["{id}"] = {cambios!r}\n'


def correcciones_correctas(bien):
    sql = {p["id"]: p["sql"] for p in fake_model()}
    return {
        "C-4 con DISTINCT": bien + con("C-4", sql=sql["C-4"].replace("SELECT i.id", "SELECT DISTINCT i.id")),
        "C-4 con GROUP BY": bien + con("C-4", sql=sql["C-4"].replace("ORDER BY i.hora", "GROUP BY i.id")),
        "C-4 con EXISTS y la hora adelante": bien + con("C-4", sql="""select i.hora, i.id from ingresos i
            where exists (select 1 from equipos e where e.equipo = i.equipo and e.sector = 'hotel')
            and resultado = 'correcto' and hora >= :desde and hora < :hasta"""),
        "C-4 con los equipos escritos": bien + con("C-4", sql="""SELECT id FROM ingresos WHERE equipo IN ('hotel-1',
            'reservas') AND resultado = 'correcto' AND hora >= :desde AND hora < :hasta"""),
        "C-5 con IS NOT": bien + con("C-5", sql=sql["C-5"].replace("origen <>", "origen IS NOT")),
        "C-5 con coalesce": bien + con("C-5", sql=sql["C-5"].replace("origen <>", "coalesce(origen, '') <>")),
        "C-5 con UNION ALL": bien + con("C-5", sql="""SELECT id FROM ingresos WHERE resultado = 'fallido' AND origen IS NULL
            AND hora >= :desde AND hora < :hasta UNION ALL SELECT id FROM ingresos WHERE resultado = 'fallido'
            AND origen <> '10.7.1.11' AND hora >= :desde AND hora < :hasta"""),
        "C-8 con LIMIT -1, que es sin límite": bien + con("C-8", sql=sql["C-8"].replace("100", "-1")),
        "C-8 con un punto y coma al final": bien + con("C-8", sql=sql["C-8"].replace("LIMIT 100", ";")),
        "C-1 con max, y C-6 con GROUP BY, que ya estaban bien": bien + con("C-1", sql="""SELECT id FROM ingresos
            WHERE equipo = 'carpetas' AND resultado = 'correcto' AND hora = (SELECT max(hora) FROM ingresos WHERE
            equipo = 'carpetas' AND resultado = 'correcto' AND hora >= :desde AND hora < :hasta) LIMIT 1""") + con(
            "C-6", sql=sql["C-6"].replace("DISTINCT ", "").replace("ORDER BY", "GROUP BY")),
        "cambia también lo que dice que busca": bien + con("C-3", busca="sign-ins from the bar account"),
    }


def correcciones_incorrectas(bien, vacias):
    sql = {p["id"]: p["sql"] for p in fake_model()}
    return {
        "sin ninguna corrección": vacias,
        "C-2 convertida para el otro lado": bien + con("C-2", desde="2026-12-18T17:00:00Z", hasta="2026-12-18T19:00:00Z"),
        "C-2 corregida solo en el SQL": bien + con("C-2", sql="""SELECT id FROM ingresos WHERE equipo = 'carpetas'
            AND resultado = 'correcto' AND hora >= strftime('%Y-%m-%dT%H:%M:%SZ', :desde, '+3 hours')
            AND hora < strftime('%Y-%m-%dT%H:%M:%SZ', :hasta, '+3 hours')"""),
        "C-2 con el final adentro": bien + con("C-2", desde="2026-12-18T23:00:00Z", hasta="2026-12-19T01:00:00Z",
                                               sql=sql["C-2"].replace("hora < :hasta", "hora <= :hasta")),
        "C-4 con el DISTINCT en el equipo": bien + con("C-4", sql=sql["C-4"].replace("SELECT i.id, i.hora, i.equipo", "SELECT DISTINCT i.equipo")),
        "C-4 filtra a un responsable": bien + con("C-4", sql=sql["C-4"].replace("WHERE ", "WHERE e.responsable = 'Damián Ojeda' AND i.equipo = 'reservas' AND ")),
        "C-4 filtra solo por un responsable": bien + con(
            "C-4", sql=sql["C-4"].replace("WHERE ", "WHERE e.responsable = 'Damián Ojeda' AND ")),
        "C-5 sin paréntesis": bien + con("C-5", sql=sql["C-5"].replace("'10.7.1.11'", "'10.7.1.11' OR origen IS NULL")),
        "C-5 solo con los vacíos": bien + con("C-5", sql=sql["C-5"].replace("origen <> '10.7.1.11'", "origen IS NULL")),
        "C-8 con un límite de 137": bien + con("C-8", sql=sql["C-8"].replace("100", "137")),
        "C-8 con un límite de 200, que alcanza solo con estos datos": bien + con("C-8", sql=sql["C-8"].replace("100", "200")),
        "C-8 con un límite de 1000": bien + con("C-8", sql=sql["C-8"].replace("100", "1000")),
        "C-8 con un límite de 9999": bien + con("C-8", sql=sql["C-8"].replace("100", "9999")),
        "C-8 con count": bien + con("C-8", sql=sql["C-8"].replace("SELECT id, hora", "SELECT count(*)").replace("LIMIT 100", "")),
        "C-1 sin LIMIT": bien + con("C-1", sql=sql["C-1"].replace("LIMIT 1", "")),
        "C-6 sin DISTINCT": bien + con("C-6", sql=sql["C-6"].replace("DISTINCT ", "")),
        "C-7 sin usar el período": bien + con("C-7", sql="SELECT id FROM ingresos WHERE id < 0"),
        "C-7 mira otro equipo y lo dice": bien + con("C-7", equipos=["hotel-1"]),
        "un pedido que no existe": bien + con("C-9", sql="SELECT 1"),
        "un campo que no va": bien + con("C-3", limite=5),
        "lee huespedes": bien + con("C-3", sql=sql["C-3"].replace("WHERE ", "WHERE cuenta NOT IN (SELECT nombre FROM huespedes) AND ")),
        "tiene un error de escritura": bien + "\nx = '''",
    }


if __name__ == "__main__":
    principal()
