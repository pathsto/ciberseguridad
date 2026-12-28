"""Mantenimiento: corre el archivo que publica la solución y prueba revisar.py con otras versiones. Tiene las respuestas."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from math import comb
from pathlib import Path

import comun

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases/13-volver-a-mano"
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
    ocho, tranquilas = comun.armar("ocho"), comun.armar("tranquilas")
    exigir(ocho == comun.armar("ocho"), "siempre salen las mismas")
    exigir(all(sum(d["en_muestra"] for d in s) == 40 for s in ocho + tranquilas), "40 por semana en la muestra")

    def cuentas(semanas, tarea):
        return [comun.distintas(s)[tarea] for s in semanas]

    prioridad, calma = cuentas(ocho, "prioridad"), cuentas(tranquilas, "prioridad")
    exigir(prioridad == [3, 3, 1, 1, 11, 10, 3, 1] and calma == [0, 2, 1, 3, 0, 2, 4, 1], f"prioridad: {prioridad} y {calma}")
    resumen, calma_r = cuentas(ocho, "resumen"), cuentas(tranquilas, "resumen")
    exigir(resumen == [1, 0, 0, 0, 1, 0, 1, 2] and calma_r == [1, 0, 0, 0, 0, 0, 2, 1], f"resumen: {resumen} y {calma_r}")
    for sufijo, nombres in ((".md", ("Prioridad", "Resumen")), (".en.md", ("Priority", "Summary"))):
        texto = (CLASE / ("practica" + sufijo)).read_text("utf-8")
        exigir(all(f"| **{n}** | " + " | ".join(map(str, c)) + " |" in texto for n, c in zip(nombres, (calma, calma_r))),
               f"practica{sufijo}: la tabla de la parte 6 es esta")
    seguridad = {f"{sum(d['seguridad'] for d in s) / len(s):.2f}" for s in ocho}
    exigir(seguridad == {"0.92"}, "la seguridad declarada da 0,92 en las ocho")

    correo = [d for s in ocho for d in s if d["fuente"] == "correo"]
    antes = [d for d in correo if comun.CAMBIO <= d["momento"] < datetime(2026, 11, 9)]
    exigir(len(antes) == 94 and sum(d["agente"] == "baja" and d["persona"] == "alta" for d in antes) == 18,
           "94 de correo entre el cambio y el cierre; 18 quedaron en baja y eran altas")
    exigir(all(d["agente"] == d["persona"] for d in antes if d["gravedad"] == 3), "con gravedad 3, ninguna cambió")
    malas = [d for d in ocho[4] if d["en_muestra"] and d["agente"] != d["persona"]]
    otra = [d for d in malas if d["fuente"] != "correo"]
    exigir(len(otra) == 1 and otra[0]["fuente"] == "equipos" and otra[0]["momento"] < datetime(2026, 11, 5, 15)
           and all(d["momento"] >= comun.CAMBIO for d in malas), "en la quinta: 10 de correo y 1 de equipos, anterior a su cambio")

    # La tabla de la lectura 2: 1 de cada 20 en ocho semanas, y 1 de cada 4 en una.
    def desde(k, p):
        return sum(comb(40, i) * p**i * (1 - p) ** (40 - i) for i in range(k, 41))

    tabla = [(round(100 * (1 - (1 - desde(k, 0.05)) ** 8)), round(100 * desde(k, 0.25))) for k in (3, 4, 6, 10)]
    exigir(tabla == [(96, 100), (70, 100), (11, 96), (0, 56)], f"la tabla de la lectura 2: {tabla}")


def probar(carpeta):
    archivo = carpeta / "umbrales.py"

    print("\n== como se entrega")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 25." in salida, "sin completar, revisar.py marca los 23 casos y las dos tareas")
    exigir("1 <= quitar <= dejar <= 40" in correr(carpeta, "correr.py", "reglas")[1], "correr.py avisa que faltan los umbrales")

    print("\n== el archivo de la solución, en los dos idiomas")
    es, en = bloques("solucion-practica.md", "python"), bloques("solucion-practica.en.md", "python")
    exigir(len(es) == 1 and es == en, "es el mismo en español y en inglés")
    buena = es[0] + "\n"
    archivo.write_text(cambiar(buena, "    if nivel == A_MANO:\n        return PROPONE\n    return SOLO", "    pass"), "utf-8")
    exigir("Falta escribir siguiente" in correr(carpeta, "correr.py", "reglas")[1], "correr.py avisa si falta un return")
    archivo.write_text(buena, "utf-8")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 0 and "Todo bien." in salida and "FALLA" not in salida, "revisar.py la acepta")
    codigo, salida = correr(carpeta, "revisar.py", "en")
    exigir(codigo == 0 and "All good." in salida and "FAIL" not in salida, "también en inglés")
    guardadas = [f"semana {n}" for n in range(1, 9)] + ["cambios 5", "contar 2026-11-03T10:00 2026-11-09T00:00",
                                                        "contar 2026-11-03T10:00 2026-11-16T00:00"]
    for idioma, sufijo in (("", ".md"), ("en ", ".en.md")):
        for nombre, pedidos in (("practica", guardadas), ("solucion-practica", ["reglas", "tranquilas"])):
            salidas = [correr(carpeta, "correr.py", *(idioma + p).split()) for p in pedidos]
            exigir(all(c == 0 for c, _ in salidas) and [s.strip() for _, s in salidas] == bloques(nombre + sufijo, "text"),
                   f"{nombre}{sufijo}: las salidas publicadas son estas")
    for mal in ("semana 9", "semana", "contar 2026-11-03 2026-11-09", "nada"):
        codigo, salida = correr(carpeta, "correr.py", *mal.split())
        exigir(codigo == 1 and "Uso:" in salida, f"«{mal}» muestra el modo de uso")

    print("\n== otros umbrales de prioridad: en qué semana saltan primero")
    base = '"prioridad": {"quitar": 6, "dejar": 10, "volver_hasta": 3, "volver_semanas": 2}'
    for quitar, espera in ((1, (1, 2)), (2, (1, 2)), (3, (1, 4)), (4, (5, 7)), (5, (5, None)), (11, (5, None)), (12, (None, None))):
        archivo.write_text(cambiar(buena, base, f'"prioridad": {{"quitar": {quitar}, "dejar": 15, "volver_hasta": {min(2, quitar - 1)}, "volver_semanas": 3}}'), "utf-8")
        exigir(correr(carpeta, "revisar.py")[0] == 0, f"quitar {quitar}: revisar.py lo acepta")
        saltos = []
        for pedido in ("reglas", "tranquilas"):
            filas = re.findall(r"^  (\d) +\d+ +(solo|propone|a mano) +(solo|propone|a mano)$",
                               correr(carpeta, "correr.py", pedido)[1].split("resumen:")[0], re.M)
            saltos.append(next((int(n) for n, antes, despues in filas if antes != despues), None))
        exigir(tuple(saltos) == espera, f"quitar {quitar}: {saltos}")

    print("\n== umbrales válidos y umbrales que no")
    for texto, vale in (("6, 6, 5, 1", True), ("1, 1, 0, 8", True), ("40, 40, 39, 1", True), ("0, 5, 0, 1", False), ("6, 5, 2, 2", False),
                        ("6, 10, 6, 2", False), ("6, 10, 3, 0", False), ("6, 41, 3, 2", False), ("6.5, 10, 3, 2", False)):
        q, d, h, s = texto.split(", ")
        archivo.write_text(cambiar(buena, base, f'"prioridad": {{"quitar": {q}, "dejar": {d}, "volver_hasta": {h}, "volver_semanas": {s}}}'), "utf-8")
        exigir((correr(carpeta, "revisar.py")[0] == 0) == vale, f"{texto}: {'vale' if vale else 'no vale'}")

    print("\n== otras versiones correctas")
    cabeza = buena[:buena.index("def siguiente(")]
    for nombre, texto in CORRECTAS.items():
        archivo.write_text(cabeza + texto, "utf-8")
        exigir(correr(carpeta, "revisar.py")[0] == 0, nombre)

    print("\n== versiones con un error")
    for nombre, (viejo, nuevo) in INCORRECTAS.items():
        archivo.write_text(cambiar(buena, viejo, nuevo), "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)
    for nombre, texto in INCORRECTAS_ENTERAS.items():
        archivo.write_text(cabeza + texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and "FALLA" in salida, nombre)


CORRECTAS = {
    "con all y una lista de niveles": '''def siguiente(nivel, distintas, umbral):
    if distintas[-1] >= umbral["dejar"]:
        return A_MANO
    if nivel == SOLO:
        return PROPONE if distintas[-1] >= umbral["quitar"] else SOLO
    n = umbral["volver_semanas"]
    if len(distintas) >= n and all(d <= umbral["volver_hasta"] for d in distintas[-n:]):
        return {A_MANO: PROPONE, PROPONE: SOLO}[nivel]
    return nivel
''',
    "contando las buenas seguidas, desde la primera": '''def siguiente(nivel, distintas, umbral):
    buenas = 0
    for cuantas in distintas:
        if cuantas <= umbral["volver_hasta"]:
            buenas = buenas + 1
        else:
            buenas = 0
    if distintas[-1] >= umbral["dejar"]:
        nuevo = "a mano"
    elif nivel == "solo" and distintas[-1] >= umbral["quitar"]:
        nuevo = "propone"
    elif nivel == "a mano" and buenas >= umbral["volver_semanas"]:
        nuevo = "propone"
    elif nivel == "propone" and buenas >= umbral["volver_semanas"]:
        nuevo = "solo"
    else:
        nuevo = nivel
    return nuevo
''',
    "con el máximo de las últimas": '''def siguiente(nivel, distintas, umbral):
    ultimas = distintas[-umbral["volver_semanas"]:]
    alcanza = len(ultimas) == umbral["volver_semanas"] and max(ultimas) <= umbral["volver_hasta"]
    if distintas[-1] >= umbral["dejar"]:
        return A_MANO
    if nivel == SOLO and distintas[-1] >= umbral["quitar"]:
        return PROPONE
    if nivel == A_MANO and alcanza:
        return PROPONE
    if nivel == PROPONE and alcanza:
        return SOLO
    return nivel
''',
}
INCORRECTAS = {
    "dejar pide pasarse, no llegar": ('ultima >= umbral["dejar"]', 'ultima > umbral["dejar"]'),
    "quitar pide pasarse, no llegar": ('ultima >= umbral["quitar"]', 'ultima > umbral["quitar"]'),
    "volver pide menos que el tope": ('cuantas > umbral["volver_hasta"]', 'cuantas >= umbral["volver_hasta"]'),
    "no comprueba que haya bastantes semanas": ("if len(distintas) < semanas:", "if False:"),
    "mira siempre dos semanas": ('semanas = umbral["volver_semanas"]', "semanas = 2"),
    "mira todas las semanas del nivel": ("distintas[-semanas:]", "distintas"),
    "mira solo la última": ("distintas[-semanas:]", "distintas[-1:]"),
    "sube dos escalones": ("    if nivel == A_MANO:\n        return PROPONE\n", ""),
    "usa la primera semana": ("ultima = distintas[-1]", "ultima = distintas[0]"),
    "quitar lo manda a mano": ('umbral["quitar"]:\n            return PROPONE', 'umbral["quitar"]:\n            return A_MANO'),
    "umbrales fijos": ('ultima >= umbral["dejar"]', "ultima >= 9"),
    "tiene un error de escritura": ("    ultima = distintas[-1]", "      ultima = distintas[-1]"),
}
# Funciones enteras, con el error en una sola.
BASE = '''def siguiente(nivel, distintas, umbral):
    ultima, tope, n = distintas[-1], umbral["volver_hasta"], umbral["volver_semanas"]
    seguidas = len(distintas) >= n and all(d <= tope for d in distintas[-n:])
    if ultima >= umbral["dejar"]:
        return A_MANO
'''
INCORRECTAS_ENTERAS = {
    "a mano mira solo la última": BASE + '''    if nivel == SOLO:
        return PROPONE if ultima >= umbral["quitar"] else SOLO
    if nivel == PROPONE:
        return SOLO if seguidas else PROPONE
    return PROPONE if len(distintas) >= n and ultima <= tope else A_MANO
''',
    "a mano cuenta las buenas aunque no sean seguidas": BASE + '''    if nivel == SOLO:
        return PROPONE if ultima >= umbral["quitar"] else SOLO
    if nivel == PROPONE:
        return SOLO if seguidas else PROPONE
    return PROPONE if sum(d <= tope for d in distintas) >= n else A_MANO
''',
    "a mano pide siempre dos semanas": BASE + '''    if nivel == SOLO:
        return PROPONE if ultima >= umbral["quitar"] else SOLO
    if nivel == PROPONE:
        return SOLO if seguidas else PROPONE
    return PROPONE if len(distintas) >= 2 and max(distintas[-2:]) <= tope else A_MANO
''',
    "dos buenas bajan de solo a propone": BASE + '''    if nivel == SOLO and ultima >= umbral["quitar"]:
        return PROPONE
    if seguidas:
        return SOLO if nivel == PROPONE else PROPONE
    return nivel
''',
    "un diccionario sin solo": BASE + '''    if nivel == SOLO and ultima >= umbral["quitar"]:
        return PROPONE
    if seguidas:
        return {A_MANO: PROPONE, PROPONE: SOLO}[nivel]
    return nivel
''',
}


if __name__ == "__main__":
    principal()
