"""Mantenimiento: corre el código que publica la solución y prueba revisar.py con otras versiones. Tiene las respuestas."""
import csv
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases/11-dos-que-coinciden"
REVISORES = ("r1", "r2", "r3", "r4", "registros", "regla")
problemas = 0


def exigir(bien, texto):
    global problemas
    problemas += not bien
    print("bien " if bien else "MAL  ", texto)


def bloques(archivo, lenguaje):
    return [b.strip() for b in re.findall(rf"^```{lenguaje}\n(.*?)^```$", (CLASE / archivo).read_text("utf-8"), re.M | re.S)]


def correr(carpeta, *partes):
    entorno = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=60, env=entorno)
    return r.returncode, r.stdout + r.stderr


def cambiar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def principal():
    print("Python", sys.version.split()[0])
    exigir(sys.version_info >= (3, 9), "Python 3.9 o posterior")
    probar_datos()
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal) / "lab"
        shutil.copytree(LAB, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
        probar(carpeta)
    if problemas:
        sys.exit(f"\nProblemas: {problemas}")
    print("\nTodo como se espera.")


def probar_datos():
    print("\n== los datos")
    with open(LAB / "casos.csv", encoding="utf-8", newline="") as archivo:
        casos = list(csv.DictReader(archivo))
    con = [c for c in casos if c["problema"] == "si"]
    sin = [c for c in casos if c["problema"] == "no"]
    exigir(len(con) == len(sin) == 200 and len({c["id"] for c in casos}) == 400, "200 con un problema y 200 sin él, sin repetir")
    exigir(all(c[r] in ("escalar", "cerrar") for c in casos for r in REVISORES), "todas las decisiones están")

    def pasan(*revisores):
        return {c["id"] for c in con if all(c[r] == "cerrar" for r in revisores)}

    def de_mas(*revisores):
        return len({c["id"] for c in sin if any(c[r] == "escalar" for r in revisores)})

    exigir(all(len(pasan(r)) == 20 for r in REVISORES), "cada revisor deja pasar 20")
    exigir(len(pasan("r1", "r2", "r3")) == 14 and de_mas("r1", "r2", "r3") == 24, "los tres: 14 que pasan y 24 de más")
    sumar = {r: (len(pasan("r1", r)), de_mas("r1", r)) for r in ("r4", "registros", "regla")}
    exigir(sumar == {"r4": (15, 19), "registros": (3, 20), "regla": (2, 41)}, f"r1 con cada segunda mirada: {sumar}")
    exigir(all(c["regla"] == ("escalar" if c["reenvio"] == "si" or int(c["fallidos"]) >= 8 else "cerrar") for c in casos),
           "la regla hace lo que dice la práctica")

    def a_la_vista(c):
        return int(c["fallidos"]) >= 5 or c["equipo"] == "nuevo" or c["lugar"] == "otro"

    ciegos = {c["id"] for c in con if not a_la_vista(c)}
    exigir(ciegos == pasan("r1", "r2", "r3"), "los 14 son los problemas sin ninguna señal en el resumen")
    exigir(all(c["reenvio"] == "si" for c in con if c["id"] in ciegos), "y los 14 tienen reenvío")
    exigir(ciegos <= pasan("r4") and not ciegos & pasan("registros"), "r4 los deja pasar; con los registros, ninguno")


def probar(carpeta):
    cuentas = carpeta / "cuentas.py"

    print("\n== como se entrega")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 15." in salida, "sin completar, revisar.py marca las quince")
    exigir("Falta escribir dejan_pasar" in correr(carpeta, "correr.py")[1], "correr.py avisa qué falta")

    print("\n== el código de la solución, en los dos idiomas")
    es, en = bloques("solucion-practica.md", "python"), bloques("solucion-practica.en.md", "python")
    exigir(len(es) == 1 and es == en, "es el mismo en español y en inglés")
    buena = es[0] + "\n"
    cuentas.write_text(buena, "utf-8")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 0 and "Todo bien." in salida and "FALLA" not in salida, "revisar.py la acepta")
    codigo, salida = correr(carpeta, "revisar.py", "en")
    exigir(codigo == 0 and "All good." in salida and "FAIL" not in salida, "también en inglés")
    pedidos = ("", "compartidos", "compartidos registros", "campos", "sumar")
    for idioma, sufijo in (("", ".md"), ("en ", ".en.md")):
        salidas = [correr(carpeta, "correr.py", *(idioma + p).split()) for p in pedidos]
        exigir(all(c == 0 for c, _ in salidas) and [s.strip() for _, s in salidas] == bloques("practica" + sufijo, "text"),
               f"practica{sufijo}: las cinco salidas guardadas son estas")
        exigir(bloques("solucion-practica" + sufijo, "text") == [salidas[-1][1].strip()], f"solucion-practica{sufijo}: también")
    exigir("r1 + registros + regla             1 " in correr(carpeta, "correr.py", "r1", "registros", "regla")[1], "otra combinación")
    exigir(correr(carpeta, "correr.py", "R1")[0] == 0, "un solo revisor, en mayúscula")
    for mal in ("r9", "r1 r1", "compartidos r1", "sumar r1"):
        codigo, salida = correr(carpeta, "correr.py", *mal.split())
        exigir(codigo == 1 and "Uso:" in salida, f"«{mal}» muestra el modo de uso")

    print("\n== otras versiones correctas")
    referencia = [correr(carpeta, "correr.py", *p.split())[1] for p in pedidos]
    for nombre, texto in correctas().items():
        cuentas.write_text(texto, "utf-8")
        exigir(correr(carpeta, "revisar.py")[0] == 0, nombre)
        exigir([correr(carpeta, "correr.py", *p.split())[1] for p in pedidos] == referencia, nombre + ", con los 400 casos")

    print("\n== versiones con un error")
    for nombre, texto in incorrectas(buena).items():
        cuentas.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)
    cuentas.write_text(cambiar(buena, "                    todos = False", "                    todos = True"), "utf-8")
    exigir("No cierra" in correr(carpeta, "correr.py")[1], "correr.py avisa si la cuenta no cierra")


def correctas():
    return {
        "con all y any": '''def dejan_pasar(casos, revisores):
    return [c["id"] for c in casos if c["problema"] == "si" and all(c[r] == "cerrar" for r in revisores)]


def de_mas(casos, revisores):
    return [c["id"] for c in casos if c["problema"] == "no" and any(c[r] == "escalar" for r in revisores)]


def por_separado(casos, revisores):
    n = sum(c["problema"] == "si" for c in casos)
    parte = 1
    for r in revisores:
        parte *= len(dejan_pasar(casos, [r])) / n
    return n * parte
''',
        "con fracciones": '''from fractions import Fraction


def dejan_pasar(casos, revisores):
    return [c["id"] for c in casos if c["problema"] == "si" and all(c[r] == "cerrar" for r in revisores)]


def de_mas(casos, revisores):
    return [c["id"] for c in casos if c["problema"] == "no" and any(c[r] == "escalar" for r in revisores)]


def por_separado(casos, revisores):
    n = sum(c["problema"] == "si" for c in casos)
    esperados = Fraction(n)
    for r in revisores:
        esperados *= Fraction(len(dejan_pasar(casos, [r])), n)
    return esperados
''',
        "con conjuntos": '''def dejan_pasar(casos, revisores):
    quedan = {c["id"] for c in casos if c["problema"] == "si"}
    for r in revisores:
        quedan = quedan & {c["id"] for c in casos if c[r] == "cerrar"}
    return quedan


def de_mas(casos, revisores):
    ids = set()
    for r in revisores:
        for c in casos:
            if c["problema"] == "no" and c[r] == "escalar":
                ids.add(c["id"])
    return ids


def por_separado(casos, revisores):
    n = len([c for c in casos if c["problema"] == "si"])
    producto = 1
    for r in revisores:
        producto = producto * len(dejan_pasar(casos, [r]))
    return producto / n ** (len(revisores) - 1)
''',
        "contando los que cerraron": '''def dejan_pasar(casos, revisores):
    ids = []
    for caso in casos:
        cerraron = 0
        for revisor in revisores:
            if caso[revisor] == "cerrar":
                cerraron += 1
        if caso["problema"] == "si" and cerraron == len(revisores):
            ids.append(caso["id"])
    return ids


def de_mas(casos, revisores):
    ids = []
    for caso in casos:
        for revisor in revisores:
            if caso["problema"] == "no" and caso[revisor] == "escalar" and caso["id"] not in ids:
                ids.append(caso["id"])
    return ids


def por_separado(casos, revisores):
    n = 0
    for caso in casos:
        if caso["problema"] == "si":
            n = n + 1
    resultado = float(n)
    for revisor in revisores:
        resultado = round(resultado * (len(dejan_pasar(casos, [revisor])) / n), 4)
    return resultado
''',
    }


def incorrectas(buena):
    mitad = buena.index("def de_mas(")
    pasan, resto = buena[:mitad], buena[mitad:]
    return {
        "cuenta los que cerró alguno": cambiar(cambiar(pasan, "todos = True", "todos = False"),
                                               'if caso[revisor] == "escalar":\n                    todos = False',
                                               'if caso[revisor] == "cerrar":\n                    todos = True') + resto,
        "mira solo el último revisor": cambiar(pasan, "                    todos = False", "                    todos = False\n                else:\n                    todos = True") + resto,
        "mira solo los dos primeros": cambiar(pasan, "for revisor in revisores:", "for revisor in revisores[:2]:") + resto,
        "no mira si había un problema": cambiar(pasan, 'if caso["problema"] == "si":', "if True:") + resto,
        "de_mas pide que escalen todos": cambiar(cambiar(buena, "alguno = False", "alguno = True"),
                                                 'if caso[revisor] == "escalar":\n                    alguno = True',
                                                 'if caso[revisor] == "cerrar":\n                    alguno = False'),
        "de_mas cuenta también los problemas": cambiar(buena, 'if caso["problema"] == "no":', "if True:"),
        "de_mas repite ids": cambiar(buena, "                    alguno = True\n            if alguno:\n                ids.append(caso[\"id\"])",
                                     "                    ids.append(caso[\"id\"])"),
        "por_separado divide por todos los casos": cambiar(pasan + resto, "        if caso[\"problema\"] == \"si\":\n            problemas += 1", "        problemas += 1"),
        "por_separado redondea": cambiar(buena, "return esperados", "return round(esperados)"),
        "por_separado devuelve lo contado": cambiar(buena, "return esperados", "return len(dejan_pasar(casos, revisores))"),
        "por_separado devuelve la probabilidad": cambiar(buena, "return esperados", "return esperados / problemas"),
        "tiene un error de escritura": buena + "\n  x = \n",
    }


if __name__ == "__main__":
    principal()
