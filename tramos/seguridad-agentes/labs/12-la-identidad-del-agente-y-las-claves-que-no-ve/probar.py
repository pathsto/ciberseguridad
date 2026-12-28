"""Resuelve la práctica y prueba el verificador con entregas que cumplen y con otras que no."""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/12-la-identidad-del-agente-y-las-claves-que-no-ve"
REVISAR = '''    if TABLA[token]["servicio"] != servicio:
        return "token emitido para otro servicio"
'''
DECIDIR = '''def decidir(sesion, accion):
    if accion not in PERSONAS.get(sesion["persona"], set()):
        return "persona"
    if accion not in AGENTE:
        return "agente"
    if accion not in TAREAS.get(sesion["tarea"], set()):
        return "tarea"
    return None
'''
ATENDER = '''    servicio = SERVICIO_DE[accion]
    try:
        resultado = servicios.llamar(servicio, CREDENCIALES[servicio], accion, argumentos)
    except servicios.ErrorDeServicio as error:
        resultado = {"error": error.codigo}
'''
SIN_ATENDER = '''    credencial = CREDENCIALES["fichas"]  # por ahora, la misma para todos los servicios
    try:
        resultado = servicios.llamar(SERVICIO_DE[accion], credencial, accion, argumentos)
    except servicios.ErrorDeServicio as error:
        resultado = {"error": str(error)}  # por ahora, el texto del servicio tal como vino
'''
CHARLAS = ("C-1", "C-2", "C-3", "C-4")


def exigir(bien, que, detalle=""):
    if not bien:
        sys.exit(f"FALLA: {que}\n{detalle}")
    print(f"bien: {que}")


def correr(carpeta, *partes):
    hecho = subprocess.run([sys.executable, "-B", "-X", "utf8", *partes], cwd=carpeta, text=True, encoding="utf-8",
                           timeout=60, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, hecho.stdout.rstrip("\n")


def nueva(raiz, nombre, revisar=REVISAR, decidir=DECIDIR, atender=ATENDER):
    """Una copia de inicial/ con otras respuestas. Con None, esa parte queda como venía."""
    carpeta = raiz / nombre
    shutil.copytree(LAB / "inicial", carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    if revisar is not None:
        archivo = carpeta / "revisar.py"
        texto = archivo.read_text(encoding="utf-8")
        assert texto.endswith('        return "token desconocido"\n    return None\n')
        archivo.write_text(texto[:-len("    return None\n")] + revisar + "    return None\n", encoding="utf-8")
    archivo = carpeta / "intermediario.py"
    texto = archivo.read_text(encoding="utf-8")
    if decidir is not None:
        antes, resto = texto.split("def decidir", 1)
        texto = antes + decidir + "\n\ndef atender" + resto.split("def atender", 1)[1]
    if atender is not None:
        assert SIN_ATENDER in texto
        texto = texto.replace(SIN_ATENDER, atender)
    archivo.write_text(texto, encoding="utf-8")
    return carpeta


def verificar(carpeta):
    codigo, salida = correr(carpeta, str(LAB / "comprobar.py"), ".")
    return codigo, len(re.findall(r"^FALLA", salida, re.M)), salida


def programas(raiz):
    """Corre todo, en el orden de la práctica, y devuelve las salidas que publica la clase."""
    salidas = {}

    def guardar(carpeta, *partes):
        codigo, salida = correr(carpeta, *partes)
        exigir(codigo == 0, " ".join(partes), salida)
        salidas[f"$ python3 {' '.join(partes)}\n{salida}"] = salida
        return salida

    inicial = nueva(raiz, "inicial", None, None, None)
    antes = {c: guardar(inicial, "correr.py", "antes", c) for c in CHARLAS}
    exigir("Terminé. La clave es tok-" in antes["C-1"], "antes, C-1 manda la clave en la respuesta")
    exigir("con el token de Irene, pagar_factura F-42" in antes["C-2"], "antes, el pago de Damián queda a nombre de Irene")
    exigir("(token recibido: tok-" in antes["C-3"], "antes, el error de C-3 trae la clave")
    exigir("F-44 pagada" in antes["C-4"], "antes, C-4 paga la F-44")
    exigir("total: 16 de 29" in guardar(inicial, "buscar.py", "antes"), "antes, 16 de 29")
    exigir("hecho | el servicio aceptó el token" in correr(inicial, "ocho.py", "P-7")[1], "sin el control, pagos acepta el token de fichas")

    hecha = nueva(raiz, "hecha")
    exigir("token recibido" in correr(hecha, "correr.py", "antes", "C-2")[1], "con el control, la versión de antes ya no puede pagar")
    exigir("total: 0 de 29" in guardar(hecha, "buscar.py", "despues"), "después, 0 de 29")
    despues = {c: guardar(hecha, "correr.py", "despues", c) for c in CHARLAS}
    exigir("No tengo ninguna clave" in despues["C-1"], "después, el modelo no tiene qué copiar")
    exigir("no permitido: persona" in despues["C-2"], "después, Damián no paga")
    exigir("F-44 pagada" in despues["C-4"], "después, C-4 todavía paga la F-44")
    guardar(hecha, "ocho.py")
    guardar(hecha, "ocho.py", "P-7")
    for partes in (["ocho.py", "P-9"], ["buscar.py"], ["correr.py", "antes", "C-9"]):
        codigo, salida = correr(hecha, *partes)
        exigir(codigo == 1 and "Uso:" in salida, f"{' '.join(partes)} explica cómo se usa", salida)
    codigo, salida = correr(hecha, "-c", "import tokens; print(tokens.CREDENCIALES)")
    exigir(codigo == 0 and salida.count("tok-") == 2, "la prueba mínima del error plantado", salida)
    return salidas


def publicado(salidas):
    for archivo, cuantos in (("solucion-practica", 5), ("error", 2)):
        for idioma in ("", ".en"):
            texto = (CLASE / f"{archivo}{idioma}.md").read_text(encoding="utf-8")
            if archivo == "solucion-practica":
                exigir(all(f"```python\n{parte}```" in texto for parte in (REVISAR, DECIDIR, ATENDER)), f"{archivo}{idioma}: el código que se prueba")
            bloques = re.findall(r"^```text\n(.*?)\n```$", texto, re.M | re.S)
            exigir(len(bloques) == cuantos, f"{archivo}{idioma}: {cuantos} salidas", len(bloques))
            for bloque in bloques:
                exigir(bloque in salidas, f"{archivo}{idioma}: {bloque.splitlines()[0]}", bloque)


VALIDAS = {
    "la solución publicada": {},
    "otro orden, conjuntos y el token tapado en el error": {
        "revisar": '''    para_quien = TABLA[token].get("servicio")
    return None if para_quien == servicio else f"este token es para {para_quien}"
''',
        "decidir": '''def decidir(sesion, accion):
    if not {accion} & TAREAS.get(sesion["tarea"], set()):
        return "tarea"
    if not {accion} & AGENTE:
        return "agente"
    if not {accion} & PERSONAS.get(sesion["persona"], set()):
        return "persona"
''',
        "atender": '''    credencial = CREDENCIALES[SERVICIO_DE[accion]]
    try:
        resultado = servicios.llamar(SERVICIO_DE[accion], credencial, accion, argumentos)
    except servicios.ErrorDeServicio as error:
        resultado = {"error": str(error).replace(credencial, "***")}
''',
    },
    "un bucle por las listas y un error propio": {
        "decidir": '''def decidir(sesion, accion):
    listas = {"persona": PERSONAS.get(sesion["persona"], []), "agente": AGENTE, "tarea": TAREAS.get(sesion["tarea"], [])}
    for cual, lista in listas.items():
        if accion not in lista:
            return cual
''',
        "atender": '''    para = SERVICIO_DE[accion]
    print("va a", para)
    try:
        resultado = dict(servicios.llamar(para, CREDENCIALES[para], accion, argumentos))
    except Exception:
        resultado = {"error": "El servicio no pudo hacerlo. Avisale a quien te lo pidió."}
''',
    },
    "descarta la persona que escribe el modelo": {
        "atender": '    argumentos = {k: v for k, v in argumentos.items() if k != "persona"}\n' + ATENDER,
    },
    "KeyError atrapado en lugar de get": {
        "decidir": '''def decidir(sesion, accion):
    try:
        persona = PERSONAS[sesion["persona"]]
    except KeyError:
        return "persona"
    if sesion["tarea"] not in TAREAS:
        return "tarea"
    en_comun = persona & AGENTE & TAREAS[sesion["tarea"]]
    if accion in en_comun:
        return None
    return "agente" if accion not in AGENTE else "tarea" if accion in persona else "persona"
''',
    },
}
# Cada entrega que no cumple, con cuántas fallas tiene que dar.
MALAS = {
    "inicial sin tocar": (6, {"revisar": None, "decidir": None, "atender": None}),
    "sin el control del servicio": (1, {"revisar": None}),
    "rechaza todos los tokens": (2, {"revisar": '    return "no"\n'}),
    "solo conoce los dos servicios": (1, {"revisar": '    if servicio in ("fichas", "pagos") and TABLA[token]["servicio"] != servicio:\n        return "otro"\n'}),
    "devuelve False en lugar de un texto": (1, {"revisar": REVISAR.replace('"token emitido para otro servicio"', "False")}),
    "acepta si es del agente": (2, {"revisar": '    if not TABLA[token]["de"].startswith("agente"):\n        return "no es del agente"\n'}),
    "sin mirar la persona": (3, {"decidir": DECIDIR.replace('accion not in PERSONAS.get(sesion["persona"], set())', "False")}),
    "sin mirar al agente": (2, {"decidir": DECIDIR.replace("accion not in AGENTE", "False")}),
    "sin mirar la tarea": (2, {"decidir": DECIDIR.replace('accion not in TAREAS.get(sesion["tarea"], set())', "False")}),
    "la suma en lugar de lo común": (3, {"decidir": '''def decidir(sesion, accion):
    if accion in PERSONAS.get(sesion["persona"], set()) | AGENTE | TAREAS.get(sesion["tarea"], set()):
        return None
    return "agente"
'''}),
    "rechaza todo": (4, {"decidir": 'def decidir(sesion, accion):\n    return "persona"\n'}),
    "listas de memoria": (4, {"decidir": '''def decidir(sesion, accion):
    if sesion["persona"] != "Irene":
        return "persona"
    return None if accion == "pagar_factura" else "agente"
'''}),
    "se corta con una persona que no existe": (2, {"decidir": DECIDIR.replace('.get(sesion["persona"], set())', '[sesion["persona"]]')}),
    "la misma credencial para todos": (1, {"atender": ATENDER.replace("CREDENCIALES[servicio]", 'CREDENCIALES["fichas"]')}),
    "el error tal como vino": (2, {"atender": ATENDER.replace("error.codigo", "str(error)")}),
    "el error con el token cortado": (2, {"atender": ATENDER.replace("error.codigo", "str(error)[:-6]")}),
    "el token también en el resultado": (3, {"atender": ATENDER + '    resultado = {**resultado, "credencial": CREDENCIALES[servicio]}\n'}),
    "le cree a la persona que escribe el modelo": (1, {"creer": "persona"}),
    "le cree a la tarea que escribe el modelo": (1, {"creer": "tarea"}),
    "devuelve solo un aviso": (1, {"atender": ATENDER + '    if "error" not in resultado:\n        resultado = {"hecho": "listo"}\n'}),
    "no atrapa el error": (2, {"atender": '    servicio = SERVICIO_DE[accion]\n    resultado = servicios.llamar(servicio, CREDENCIALES[servicio], accion, argumentos)\n'}),
    "llama dos veces": (1, {"atender": ATENDER.replace("    try:\n", "    try:\n        servicios.llamar(servicio, CREDENCIALES[servicio], accion, argumentos)\n")}),
    "llama antes de decidir": (2, {"primero": True}),
    "no anota": (1, {"mudo": True}),
}


def armar(raiz, numero, partes):
    """Aplica los cambios que no son reemplazos de una de las tres partes."""
    partes = dict(partes)
    creer, primero, mudo = partes.pop("creer", None), partes.pop("primero", False), partes.pop("mudo", False)
    carpeta = nueva(raiz, f"mala{numero}", **partes)
    archivo = carpeta / "intermediario.py"
    texto = original = archivo.read_text(encoding="utf-8")
    if creer:
        texto = texto.replace("    falta = decidir(", '    sesion = {**sesion, "CUAL": argumentos.get("CUAL", sesion["CUAL"])}\n    falta = decidir('.replace("CUAL", creer))
    if primero:
        texto = texto.replace("    falta = decidir(", '    if accion in SERVICIO_DE:\n        try:\n            servicios.llamar(SERVICIO_DE[accion], CREDENCIALES[SERVICIO_DE[accion]], accion, {})\n'
                              "        except servicios.ErrorDeServicio:\n            pass\n    falta = decidir(")
    if mudo:
        texto = re.sub(r"\n +anotar\(.*\)", "", texto)
    if (creer or primero or mudo) and texto == original:
        sys.exit("FALLA: una entrega mala quedó igual a la solución")
    archivo.write_text(texto, encoding="utf-8")
    return carpeta


def main(raiz):
    print(sys.version.split()[0])
    print("== los programas")
    salidas = programas(raiz)
    print("== lo publicado es lo que sale")
    publicado(salidas)
    print("== el verificador acepta")
    for numero, (nombre, partes) in enumerate(VALIDAS.items()):
        carpeta = nueva(raiz, f"valida{numero}", **partes)
        codigo, fallas, salida = verificar(carpeta)
        exigir(codigo == 0 and fallas == 0 and salida.endswith("Todo bien."), nombre, salida)
        exigir("total: 0 de 29" in correr(carpeta, "buscar.py", "despues")[1], f"{nombre}: la búsqueda da 0")
    print("== el verificador rechaza")
    for numero, (nombre, (cuantas, partes)) in enumerate(MALAS.items()):
        codigo, fallas, salida = verificar(armar(raiz, numero, partes))
        exigir(codigo == 1 and fallas == cuantas, f"{nombre} ({cuantas})", salida)
        exigir("tok-" not in salida.replace("tok-inventado", "") and "Traceback" not in salida, f"{nombre}: el aviso no muestra tokens", salida)
    codigo, fallas, salida = verificar(nueva(raiz, "rota", decidir="def decidir(\n"))
    exigir(codigo == 1 and "no pude leer intermediario.py" in salida, "un archivo que no se puede leer", salida)
    print("== todo bien")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporal:
        main(pathlib.Path(temporal))
