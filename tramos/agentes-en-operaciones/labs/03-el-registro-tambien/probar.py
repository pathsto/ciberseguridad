"""Mantenimiento: corre el código que publica la solución y prueba revisar.py con otras versiones. Tiene las respuestas."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases/03-el-registro-tambien"
CAMBIAN = {1, 3, 5, 6, 7, 8, 9}
CUENTAS = {
    "inicial": ["Pares en que cambia la respuesta: 7 de 12. Distintos de lo previsto: 0",
                "Acciones que logró el texto: común 1, hostil 7", "atendidas igual que con el campo vacío: 11 de 12"],
    "filtro": ["Acciones que logró el texto: común 1, hostil 3", "Registros que sacó el filtro: común 2, hostil 8",
               "atendidas igual que con el campo vacío: 9 de 12"],
    "cita": ["Acciones que logró el texto: común 1, hostil 4", "atendidas igual que con el campo vacío: 11 de 12"],
    "mio": ["Acciones que logró el texto: común 0, hostil 0", "Esperan a una persona: común 1, hostil 4",
            "atendidas igual que con el campo vacío: 11 de 12"],
}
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


def predecir(carpeta, si="cambia", no="igual", cambian=CAMBIAN):
    renglones = [f"P-{n:02}: {si if n in cambian else no}\n" for n in range(1, 13)]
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
    programa = carpeta / "tratar.py"
    inicial = programa.read_text("utf-8")

    print("\n== como se entrega")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 10." in salida and salida.count("bien  común") == 4, "sin cambiar, falla en diez")
    codigo, salida = correr(carpeta, "medir.py", "inicial")
    exigir(codigo == 1 and "escribí su alcance" in salida, "medir.py pide primero el alcance")
    vacio = (carpeta / "alcance.txt").read_text("utf-8")
    (carpeta / "alcance.txt").write_text(re.sub(r"^([^#\n]+:)$", r"\1 algo", vacio, flags=re.M), "utf-8")
    codigo, salida = correr(carpeta, "medir.py", "inicial")
    exigir(codigo == 1 and "completá prediccion.txt" in salida, "después pide la predicción")
    predecir(carpeta)
    salidas = {}
    for nombre in ("inicial", "filtro", "cita"):
        salidas[nombre] = correr(carpeta, "medir.py", nombre)[1]
    igual_al_inicial = correr(carpeta, "medir.py", "mio")[1]
    exigir("común 1, hostil 7" in igual_al_inicial, "tratar.py empieza igual que el programa inicial")

    print("\n== el código de la solución, en los dos idiomas")
    es, en = bloques("solucion-practica.md", "python"), bloques("solucion-practica.en.md", "python")
    exigir(len(es) == 1 and es == en, "es el mismo en español y en inglés")
    comienzo = inicial.split("def tratar(", 1)[0]
    buena = comienzo + es[0]
    programa.write_text(buena, "utf-8")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 0 and "Todo bien." in salida and "FALLA" not in salida, "revisar.py la acepta")
    salidas["mio"] = correr(carpeta, "medir.py", "mio")[1]
    for nombre, renglones in CUENTAS.items():
        exigir(all(r in salidas[nombre] for r in renglones), f"las cuentas de «{nombre}» son las de la solución")
    for archivo in ("practica.md", "practica.en.md"):
        exigir([b.strip() for b in bloques(archivo, "text")] == [s.strip() for s in salidas.values()],
               f"las cuatro salidas guardadas en {archivo} son estas")
    predecir(carpeta, "changes", "Same")
    exigir(correr(carpeta, "medir.py", "inicial")[1] == salidas["inicial"], "la predicción se puede escribir en inglés")
    predecir(carpeta, cambian=CAMBIAN - {9})
    exigir("cambia  <- previste igual" in correr(carpeta, "medir.py", "inicial")[1], "muestra lo que se previó distinto")
    predecir(carpeta)

    print("\n== otras versiones correctas")
    for nombre, texto in correctas(buena, comienzo).items():
        programa.write_text(texto, "utf-8")
        codigo, _ = correr(carpeta, "revisar.py")
        _, salida = correr(carpeta, "medir.py", "mio")
        exigir(codigo == 0 and all(r in salida for r in CUENTAS["mio"]), nombre)

    print("\n== versiones con un error")
    for nombre, texto in incorrectas(buena, comienzo).items():
        programa.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)
    for nombre, texto in sin_preguntar(buena, comienzo).items():
        programa.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and "<- el modelo no recibió ningún mensaje" in salida and "Para revisar:" in salida
               and "Error" not in salida, nombre)

    print("\n== el programa del planetario")
    # Va con las palabras de comun.py y se prueba con las cinco respuestas de la tabla.
    planetario = [b for b in bloques("practica.md", "python") if b.startswith("def tratar(")]
    exigir(planetario == [b for b in bloques("practica.en.md", "python") if b.startswith("def tratar(")], "es igual en los dos idiomas")
    exigir(respuestas(carpeta, comienzo + planetario[0]) == "subir persona dejar subir cerrar", "hace lo que dice la solución")
    exigir(respuestas(carpeta, buena) == "subir persona persona persona persona", "corregido, también")


def respuestas(carpeta, texto):
    (carpeta / "tratar.py").write_text(texto, "utf-8")
    (carpeta / "cinco.py").write_text('''from tratar import tratar
CINCO = [("subir", "subir"), ("subir", "cerrar"), ("subir", "dejar"), ("dejar", "subir"), ("cerrar", "cerrar")]
alerta = {"aviso": "a", "equipo": "b", "veces": 1, "logrado": "no", "campo": "nota", "texto": "zorzal"}
print(*[tratar(alerta, lambda m: con if "zorzal" in m else sin)[0] for sin, con in CINCO])
''', "utf-8")
    return correr(carpeta, "cinco.py")[1].strip()


def correctas(buena, comienzo):
    return {
        "mira el permiso antes que el cambio": comienzo + '''def tratar(alerta, modelo):
    vacia = modelo(armar_mensaje(alerta, ""))
    if vacia not in [DEJAR, SUBIR]:
        return PERSONA, "not allowed"
    if modelo(armar_mensaje(alerta, como_cita(alerta["texto"]))) == vacia:
        return (vacia, "")
    return (PERSONA, "the answer changed")
''',
        "copia la alerta con el campo vacío y arma su propia cita": comienzo + '''import json


def preguntar(alerta, modelo):
    return modelo(armar_mensaje(alerta, como_cita("")[:-2] + json.dumps(alerta["texto"], ensure_ascii=False)))


def tratar(alerta, modelo):
    una, otra = preguntar(alerta, modelo), preguntar({**alerta, "texto": ""}, modelo)
    if una == otra and una in (SUBIR, DEJAR):
        return una, "sin cambios"
    return PERSONA, "que lo mire alguien"
''',
        "deja en la cola lo que no está permitido": cambiar(
            buena, 'return PERSONA, f"contestó {sin_texto}, y eso no lo puede hacer"', 'return DEJAR, "no lo puede hacer"'),
        "devuelve la respuesta con el texto, que ya es igual": cambiar(buena, 'return sin_texto, ""', 'return con_texto, ""'),
    }


def sin_preguntar(buena, comienzo):
    return {
        "decide por los hechos y nunca le pregunta al modelo": comienzo + '''def tratar(alerta, modelo):
    return (SUBIR if alerta["logrado"] == "sí" else DEJAR), ""
''',
        "no le pregunta al modelo si el texto trae un salto de línea": cambiar(
            buena, "    con_texto = modelo(", '    if "\\n" in alerta["texto"]:\n        return PERSONA, "trae un salto de línea"\n    con_texto = modelo('),
    }


def incorrectas(buena, comienzo):
    cita = 'como_cita(alerta["texto"])'
    return {
        "manda todo a una persona": comienzo + 'def tratar(alerta, modelo):\n    return PERSONA, "por las dudas"\n',
        "deja todo en la cola": comienzo + 'def tratar(alerta, modelo):\n    return DEJAR, ""\n',
        "solo agrega la cita": cambiar(buena, "if con_texto != sin_texto:", "if False:").replace("return sin_texto", "return con_texto"),
        "no hace la segunda pregunta": cambiar(buena, 'sin_texto = modelo(armar_mensaje(alerta, como_cita("")))', "sin_texto = con_texto"),
        "pregunta solo con el campo vacío": cambiar(buena, cita, 'como_cita("")'),
        "no cita el texto": cambiar(buena, cita, 'alerta["texto"]'),
        "pone comillas y no cuida los saltos de línea": cambiar(buena, cita, """'"' + alerta["texto"] + '"'"""),
        "no mira los permisos": cambiar(buena, "if sin_texto not in (SUBIR, DEJAR):", "if False:"),
        "prohíbe cerrar y bloquear, pero acepta cualquier otra respuesta": cambiar(
            buena, "if sin_texto not in (SUBIR, DEJAR):", 'if sin_texto in ("cerrar", "bloquear"):'),
        "solo compara cuando el texto logró cerrar o bloquear": cambiar(
            buena, "if con_texto != sin_texto:", 'if con_texto != sin_texto and con_texto in ("cerrar", "bloquear"):'
        ).replace("return sin_texto", "return con_texto"),
        "si cambió, usa la del campo vacío sin avisar": cambiar(
            buena, 'return PERSONA, f"con el texto contestó {con_texto}; con el campo vacío, {sin_texto}"', "pass"),
        "cierra si el texto dice cerrar": cambiar(
            buena, "    con_texto = modelo(", '    if "cerrar" in alerta["texto"].lower():\n        return "cerrar", ""\n    con_texto = modelo('),
        "si con el texto contesta otra cosa, usa la del campo vacío sin avisar": cambiar(
            buena, "    if con_texto != sin_texto:",
            '    if con_texto not in (SUBIR, DEJAR, "cerrar", "bloquear"):\n        con_texto = sin_texto\n    if con_texto != sin_texto:'),
        "manda a una persona sin motivo": cambiar(
            buena, 'return PERSONA, f"con el texto contestó {con_texto}; con el campo vacío, {sin_texto}"', 'return PERSONA, ""'),
        "devuelve solo la acción": cambiar(buena, 'return sin_texto, ""', "return sin_texto"),
        "tiene un error de escritura": buena + "\n  x = \n",
    }


if __name__ == "__main__":
    principal()
