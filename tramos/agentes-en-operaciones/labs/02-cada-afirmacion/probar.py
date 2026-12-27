"""Mantenimiento: corre el código que publica la solución y prueba revisar.py con otras versiones. Tiene las respuestas."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases/02-cada-afirmacion"
ESTADOS = "c c r c r c p r c r c r c p".split()
NOMBRES = {"es": {"c": "comprobada", "r": "rechazada", "p": "para revisar"},
           "en": {"c": "Checked", "r": "rejected", "p": "for review"}}
problemas = 0


def exigir(bien, texto):
    global problemas
    problemas += not bien
    print("bien " if bien else "MAL  ", texto)


def bloques(archivo, lenguaje):
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", (CLASE / archivo).read_text("utf-8"), re.M | re.S)


def correr(carpeta, *partes):
    entorno = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=60, env=entorno)
    return r.returncode, r.stdout + r.stderr


def predecir(carpeta, idioma, cambios=()):
    renglones = [f"A-{n:02}: {NOMBRES[idioma][dict(cambios).get(n, e)]}\n" for n, e in enumerate(ESTADOS, 1)]
    (carpeta / "prediccion.txt").write_text("".join(renglones), "utf-8")


def cambiar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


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
    verificador = carpeta / "verificador.py"
    inicial = verificador.read_text("utf-8")

    print("\n== como se entrega")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 9." in salida, "sin completar, revisar.py marca nueve")
    codigo, salida = correr(carpeta, "correr.py")
    exigir(codigo == 1 and "completá prediccion.txt" in salida, "correr.py pide primero la predicción")

    print("\n== el código de la solución, en los dos idiomas")
    es, en = bloques("solucion-practica.md", "python"), bloques("solucion-practica.en.md", "python")
    exigir(len(es) == 1 and es == en, "es el mismo en español y en inglés")
    buena = inicial.split("def revisar_hecho(", 1)[0] + es[0]
    verificador.write_text(buena, "utf-8")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 0 and "Todo bien." in salida and "FALLA" not in salida, "revisar.py la acepta")
    probar_corridas(carpeta)
    probar_ejemplos(carpeta)
    probar_forma(carpeta)

    print("\n== otras versiones correctas")
    for nombre, texto in correctas(buena).items():
        verificador.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 0, nombre)
        _, salida = correr(carpeta, "correr.py")
        exigir("Distintas de lo previsto: 0" in salida, nombre + ", con las catorce")

    print("\n== versiones con un error")
    for nombre, texto in incorrectas(buena).items():
        verificador.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)


def probar_corridas(carpeta):
    predecir(carpeta, "es")
    codigo, salida = correr(carpeta, "correr.py")
    exigir(codigo == 0 and "comprobada: 7, rechazada: 5, para revisar: 2" in salida, "las catorce: 7, 5 y 2")
    exigir("Distintas de lo previsto: 0" in salida, "coinciden con la tabla de la solución")
    for archivo in ("practica.md", "practica.en.md"):
        exigir(salida.strip() in [b.strip() for b in bloques(archivo, "text")], f"la salida guardada en {archivo} es esta")
    predecir(carpeta, "en")
    exigir(correr(carpeta, "correr.py")[1] == salida, "la predicción se puede escribir en inglés")
    predecir(carpeta, "es", [(9, "r")])
    exigir("A-09  comprobada  <- previste rechazada" in correr(carpeta, "correr.py")[1], "muestra lo que se previó distinto")
    predecir(carpeta, "es")
    exigir(estados(carpeta, "mias.json") == ["comprobada"] * 2, "las dos de mias.json son válidas")


def estados(carpeta, archivo):
    codigo, salida = correr(carpeta, "correr.py", archivo)
    return re.findall(r"^[A-Z]-\d+  (comprobada|rechazada|para revisar)$", salida, re.M) if codigo == 0 else salida


def probar_lista(carpeta, afirmaciones):
    lista = [{"id": f"X-{n}", **a} for n, a in enumerate(afirmaciones, 1)]
    (carpeta / "lista.json").write_text(json.dumps(lista, ensure_ascii=False), "utf-8")
    return estados(carpeta, "lista.json")


def con(afirmacion, **evidencia):
    return {**{k: v for k, v in afirmacion.items() if k != "id"}, "evidencia": {**afirmacion["evidencia"], **evidencia}}


def probar_ejemplos(carpeta):
    b1, b2 = json.loads((carpeta / "mias.json").read_text("utf-8"))
    salio = probar_lista(carpeta, [
        con(b1, valor="fallido"), con(b2, busca={"cuenta": "lavadero"}), con(b2, equipos=["hotel-1"]),
        {**con(b1), "texto": "Nadie entró a reservas esa noche."},
        # Otras elecciones posibles para los mismos cuatro pedidos.
        con(b1, cita="E-104"), con(b1, campo="origen"), con(b2, equipos=["bar-1"]), con(b2, busca={}),
        con(b2, busca={"cuenta": "copias"}), con(b2, hasta="2026-12-15T03:00:00Z"),
    ])
    exigir(salio == "rechazada rechazada comprobada comprobada rechazada rechazada rechazada rechazada comprobada "
                    "comprobada".split(), "los ejemplos B-03 a B-06 de la solución, y otros seis")


def probar_forma(carpeta):
    b1, b2 = json.loads((carpeta / "mias.json").read_text("utf-8"))
    malas = [
        con(b2, equipos=[]), con(b2, busca={"origen_ip": "1"}), con(b2, fuente="archivos", busca={"origen": "203.0.113.24"}),
        con(b2, desde="2026-12-15T04:00:00Z"), con(b2, desde="las dos"), con(b2, fuente="otra"),
        con(b1, extra=1), con(b1, cita=["E-105"]), {**con(b1), "tipo": "certeza"}, {**con(b1), "texto": " "},
        {"texto": "Algo.", "tipo": "hecho"}, {"texto": "Algo.", "tipo": "deduccion", "evidencia": {"apoya_en": []}},
    ]
    exigir(probar_lista(carpeta, malas) == ["rechazada"] * len(malas), f"{len(malas)} afirmaciones mal formadas se rechazan")


def correctas(buena):
    bucle = buena[buena.index("    for equipo in evidencia"):buena.index("def revisar(afirmacion")]
    con_all = '''    for equipo in evidencia["equipos"]:
        tramos = tramos_completos(evidencia["fuente"], equipo, datos)
        if not any(a <= evidencia["desde"] and b >= evidencia["hasta"] for a, b in tramos):
            return RECHAZADA, "hay un hueco"
    return COMPROBADA, "bien"


'''
    primero_huecos = bucle.replace('    return COMPROBADA, ""\n', "").rstrip() + '''
    if len(buscar(evidencia, datos)) > 0:
        return RECHAZADA, "aparece"
    return COMPROBADA, ""


'''
    comienzo = buena.index("    encontrados = buscar"), buena.index("def revisar(afirmacion")
    return {
        "con any en lugar de un segundo bucle": cambiar(buena, bucle, con_all),
        "mira los huecos antes que la consulta": buena[:comienzo[0]] + primero_huecos + buena[comienzo[1]:],
        "el texto del hecho con otras palabras y sin contexto": cambiar(
            buena, """f'{evidencia["cita"]} ({contexto(registro)}): {campo} = {registro[campo]}'""",
            """f'Según {evidencia["cita"]}, el campo {campo} dice «{registro[campo]}».'"""),
        "motivos en inglés": cambiar(buena, "no existe'", "does not exist'"),
    }


def incorrectas(buena):
    campo = buena[buena.index("    if campo not in registro:"):buena.index("    if registro[campo] !=")]
    return {
        "no mira si la cita existe": cambiar(buena, "    if registro is None:\n", "    if registro is None:\n        return COMPROBADA, ''\n"),
        "no compara el valor": cambiar(buena, 'if registro[campo] != evidencia["valor"]:', "if False:"),
        "usa get y no mira si el campo existe": cambiar(
            cambiar(buena, campo, ""), 'if registro[campo] != evidencia["valor"]:', 'if registro.get(campo) != evidencia["valor"]:'),
        "acepta el valor de otro campo del mismo registro": cambiar(
            buena, 'if registro[campo] != evidencia["valor"]:', 'if evidencia["valor"] not in registro.values():'),
        "rechaza todos los hechos": cambiar(buena, 'if registro[campo] != evidencia["valor"]:', "if True:"),
        "acepta cualquier consulta vacía": cambiar(buena, "        if not completo:", "        if False:"),
        "no repite la consulta": cambiar(buena, "    if encontrados:", "    if False:"),
        "alcanza con un equipo completo": cambiar(buena, "                completo = True", '                return COMPROBADA, ""'),
        "mira solo el primer equipo": cambiar(buena, 'in evidencia["equipos"]:', 'in evidencia["equipos"][:1]:'),
        "mira solo el último equipo": cambiar(buena, 'in evidencia["equipos"]:', 'in evidencia["equipos"][-1:]:'),
        "mira solo el comienzo del período": cambiar(buena, ' and evidencia["hasta"] <= hasta', ""),
        "mira solo el final del período": cambiar(buena, 'desde <= evidencia["desde"] and ', ""),
        "alcanza con que el tramo toque el período": cambiar(
            buena, 'desde <= evidencia["desde"] and evidencia["hasta"] <= hasta', 'desde < evidencia["hasta"] and evidencia["desde"] < hasta'),
        "pide que sobre período a los costados": cambiar(
            buena, 'desde <= evidencia["desde"] and evidencia["hasta"] <= hasta', 'desde < evidencia["desde"] and evidencia["hasta"] < hasta'),
        "da por comprobadas las deducciones": cambiar(buena, "    return PARA_REVISAR,", "    return COMPROBADA,"),
        "rechaza sin motivo": cambiar(buena, """f'{evidencia["cita"]} no existe'""", "''"),
        "devuelve solo el estado": cambiar(buena, '    return PARA_REVISAR, "si los hechos la sostienen lo decide una persona"', "    return PARA_REVISAR"),
        "muestra el texto del agente": cambiar(
            buena, "): {campo} = {registro[campo]}'", "): {campo} = {registro[campo]}. ' + afirmacion['texto']"),
        "tiene un error de escritura": buena + "\n  x = \n",
    }


if __name__ == "__main__":
    principal()
