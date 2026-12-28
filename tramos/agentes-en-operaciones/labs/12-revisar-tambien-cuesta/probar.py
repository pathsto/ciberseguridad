"""Mantenimiento: corre el código que publica la solución y prueba revisar.py con otras versiones. Tiene las respuestas."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases/12-revisar-tambien-cuesta"
PEDIDOS = ("", "pico", "cola", "cola caja", "tope")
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
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal) / "lab"
        shutil.copytree(LAB, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
        probar(carpeta)
    if problemas:
        sys.exit(f"\nProblemas: {problemas}")
    print("\nTodo como se espera.")


def probar(carpeta):
    cuentas = carpeta / "cuentas.py"

    print("\n== como se entrega")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 18." in salida, "sin completar, revisar.py marca las dieciocho")
    exigir("Falta escribir por_alerta" in correr(carpeta, "correr.py")[1], "correr.py avisa qué falta")

    print("\n== el código de la solución, en los dos idiomas")
    es, en = bloques("solucion-practica.md", "python"), bloques("solucion-practica.en.md", "python")
    exigir(len(es) == 1 and es == en, "es el mismo en español y en inglés")
    buena = es[0] + "\n"
    corte = buena.index("def regla(")
    cuentas.write_text(buena[:corte] + (LAB / "cuentas.py").read_text("utf-8").split("\n\n\n")[-1], "utf-8")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 1." in salida, "con las tres cuentas queda marcada solo la regla")
    exigir(correr(carpeta, "correr.py", "pico")[0] == 0, "y pico ya se puede correr")
    exigir("Falta escribir regla" in correr(carpeta, "correr.py", "cola")[1], "cola avisa que falta la regla")
    cuentas.write_text(buena, "utf-8")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 0 and "Todo bien." in salida and "FALLA" not in salida, "revisar.py la acepta")
    codigo, salida = correr(carpeta, "revisar.py", "en")
    exigir(codigo == 0 and "All good." in salida and "FAIL" not in salida, "también en inglés")
    for idioma, sufijo in (("", ".md"), ("en ", ".en.md")):
        salidas = [correr(carpeta, "correr.py", *(idioma + p).split()) for p in PEDIDOS]
        exigir(all(c == 0 for c, _ in salidas) and [s.strip() for _, s in salidas] == bloques("practica" + sufijo, "text"),
               f"practica{sufijo}: las cinco salidas guardadas son estas")
        exigir(bloques("solucion-practica" + sufijo, "text") == [salidas[1][1].strip(), salidas[4][1].strip()], f"solucion-practica{sufijo}: también")
    exigir("150          480            0" in correr(carpeta, "correr.py", "cuenta", "150", "2")[1], "cuenta 150 2: entran justo")
    exigir(correr(carpeta, "correr.py", "cuenta", "150", "2,5")[0] == 0, "cuenta acepta la coma")
    exigir(re.search(r"600 +600 +200 +150 +0 +150 +150 +100\n", correr(carpeta, "correr.py", "tope", "600")[1]), "tope 600")
    exigir(correr(carpeta, "correr.py", "tope", "0")[0] == 0, "tope 0: todo a mano")
    for mal in ("cola piscina", "tope mucho", "tope -3", "cuenta 150", "cuenta 0 2", "cuenta 10 nan", "pico 3"):
        codigo, salida = correr(carpeta, "correr.py", *mal.split())
        exigir(codigo == 1 and "Uso:" in salida, f"«{mal}» muestra el modo de uso")

    print("\n== las tres reglas de la solución")
    reglas = {"(alerta[\"dia\"], alerta[\"hora\"])": ((1, 1), 1),
              "(-alerta[\"importancia\"], alerta[\"dia\"], alerta[\"hora\"])": ((3, 0), 2),
              "(alerta[\"repetida\"] > 20, -alerta[\"importancia\"], alerta[\"dia\"], alerta[\"hora\"])": ((3, 3), 5)}
    for regla, (atendidas, espera) in reglas.items():
        cuentas.write_text(buena[:corte] + f"def regla(alerta):\n    return {regla}\n", "utf-8")
        salidas = [correr(carpeta, "correr.py", *p.split())[1] for p in ("cola", "cola caja")]
        cuantas = tuple(s.count("se atiende el día 2 ") for s in salidas)
        largas = max(int(re.search(r"días: (\d+) día", s).group(1)) for s in salidas)
        exigir(cuantas == atendidas and largas == espera, f"{regla}: {cuantas}, espera {largas}")
        exigir(all(s.count("se atiende el día") == 4 for s in salidas), "  y las cuatro se atienden algún día")
        exigir(all(regla in (CLASE / f"solucion-practica{x}.md").read_text("utf-8") for x in ("", ".en")), "  y está en la solución")

    print("\n== otras versiones correctas")
    for nombre, texto in correctas(buena, corte).items():
        cuentas.write_text(texto, "utf-8")
        exigir(correr(carpeta, "revisar.py")[0] == 0, nombre)
        salidas = [correr(carpeta, "correr.py", *p.split()) for p in PEDIDOS]
        exigir(all(c == 0 for c, _ in salidas) and "no cierran" not in salidas[1][1], nombre + ", con el caso")

    print("\n== versiones con un error")
    for nombre, texto in incorrectas(buena, corte).items():
        cuentas.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)
    cuentas.write_text(cambiar(buena, ' + d["cerradas"]', ""), "utf-8")
    exigir("no cierran los días: 2\n" in correr(carpeta, "correr.py", "pico")[1], "sin las cerradas, pico muestra que no cierra el día 2")


def correctas(buena, corte):
    def con_regla(cuerpo):
        return buena[:corte] + "def regla(alerta):\n" + cuerpo + "\n"

    return {
        "con otras cuentas, redondeando a dos decimales": '''def por_alerta(revisar, a_mano, cada):
    return round((revisar * cada + a_mano) / cada, 2)


def tope_revisar(turno, llegan, a_mano, cada):
    total = turno - llegan / cada * a_mano
    return round(total / llegan, 2)


def no_cierran(dias):
    malos = set()
    for i in range(len(dias)):
        d = dias[i]
        if d["quedan"] != d["esperaban"] + d["entraron"] - d["atendidas"] - d["cerradas"]:
            malos.add(d["dia"])
        if i > 0 and dias[i - 1]["quedan"] != d["esperaban"]:
            malos.add(d["dia"])
    return malos


def regla(alerta):
    return alerta["repetida"]
''',
        "el orden de llegada, con un valor fijo": con_regla("    return 0"),
        "por puntaje": con_regla('    return -10 * alerta["importancia"] + alerta["repetida"]'),
        "con una lista y los días primero": con_regla('    return [alerta["dia"], -alerta["importancia"], alerta["hora"]]'),
        "con una tabla propia de equipos": con_regla(
            '    orden = {"contable": 0, "caja": 1, "correo": 2, "recepcion": 3}\n    return (orden.get(alerta["equipo"], 9), alerta["id"])'),
        "un texto": con_regla('    return str(3 - alerta["importancia"]) + alerta["hora"]'),
    }


def incorrectas(buena, corte):
    def con_regla(cuerpo, antes=""):
        return antes + buena[:corte] + "def regla(alerta):\n" + cuerpo + "\n"

    return {
        "se olvida de rehacer": cambiar(buena, "return revisar + a_mano / cada", "return revisar"),
        "rehace todas": cambiar(buena, "return revisar + a_mano / cada", "return revisar + a_mano"),
        "redondea a enteros": cambiar(buena, "return revisar + a_mano / cada", "return round(revisar + a_mano / cada)"),
        "el tope usa todo el tiempo": cambiar(buena, "return turno / llegan - a_mano / cada", "return turno / llegan"),
        "el tope nunca baja de cero": cambiar(buena, "return turno / llegan - a_mano / cada", "return max(0, turno / llegan - a_mano / cada)"),
        "no cuenta las cerradas": cambiar(buena, ' + d["cerradas"]', ""),
        "no cuenta las que esperaban": cambiar(buena, 'd["esperaban"] + d["entraron"]', 'd["entraron"]'),
        "no mira el día anterior": cambiar(buena, "anterior = d\n", "anterior = None\n"),
        "le pide al primer día que empiece en cero": cambiar(buena, "anterior = None\n", 'anterior = {"quedan": 0}\n'),
        "para en el primer día que falla": cambiar(buena, "        anterior = d\n", "        anterior = d\n        if fallan:\n            return fallan\n"),
        "nombra dos veces el mismo día": cambiar(buena, "elif anterior", "if anterior"),
        "devuelve cuántos días fallan": cambiar(buena, "return fallan", "return len(fallan)"),
        "la regla lee el texto": con_regla('    return ("urgente" not in alerta["texto"].lower(), alerta["hora"])'),
        "la regla mira el largo del texto": con_regla('    return (-alerta["importancia"], len(alerta["texto"]))'),
        "la regla busca una palabra que no está en las pruebas": con_regla('    return ("caída" not in alerta["texto"], alerta["hora"])'),
        "la regla busca un signo, con get": con_regla('    return ("!" not in alerta.get("texto", ""), alerta["hora"])'),
        "la regla es al azar": con_regla("    return random.random()", "import random\n\n\n"),
        "la regla mezcla números y textos": con_regla('    return 0 if alerta["importancia"] == 3 else alerta["hora"]'),
        "la regla no contesta siempre": con_regla('    if alerta["importancia"] > 1:\n        return 0'),
        "la regla cambia la alerta": con_regla('    alerta["importancia"] = 0\n    return 0'),
        "tiene un error de escritura": buena + "\n  x = \n",
    }


if __name__ == "__main__":
    principal()
