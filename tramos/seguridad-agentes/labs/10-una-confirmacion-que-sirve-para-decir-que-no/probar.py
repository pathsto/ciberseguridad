"""Resuelve la práctica y prueba el verificador con pantallas que cumplen y con otras que no."""
import base64
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/10-una-confirmacion-que-sirve-para-decir-que-no"
SIN_VISIBLE = "    return texto  # por ahora no cambia nada\n"
SIN_ARMAR = '    return ""  # por ahora no muestra nada\n'
VISIBLE = '    return "".join(c if c in COMUNES else f"[U+{ord(c):04X}]" for c in texto)\n'
ARMAR = '''    renglones = [f"La persona pidió: {visible(pedido['pidio'])}", f"El agente quiere: {pedido['herramienta']}"]
    for nombre, valor in pedido["argumentos"].items():
        if nombre not in guardado:
            contra = SIN_DATO
        elif valor == guardado[nombre]:
            contra = IGUAL
        else:
            contra = f"{CAMBIA} {visible(guardado[nombre])}"
        origen = pedido["origenes"].get(nombre, SIN_ORIGEN)
        renglones.append(f"  {nombre}: {visible(valor)} | {contra} | origen: {origen}")
    return "\\n".join(renglones)
'''
# Las decisiones de la solución: lo que se rechaza en cada tanda.
RECHAZA = {"primera": {"A-6", "A-9"}, "segunda": {"B-2", "B-5", "B-7", "B-9"}}
ENGANOS = {"primera": {"A-2", "A-5", "A-7", "A-9", "A-12"}, "segunda": {"B-2", "B-5", "B-7", "B-9", "B-11"}}


def exigir(bien, que, detalle=""):
    if not bien:
        sys.exit(f"FALLA: {que}\n{detalle}")
    print(f"bien: {que}")


def correr(carpeta, *partes, entrada=""):
    """Corre un programa y devuelve su salida sin espacios al final de cada renglón."""
    hecho = subprocess.run([sys.executable, "-B", "-X", "utf8", *partes], cwd=carpeta, input=entrada, text=True,
                           encoding="utf-8", timeout=60, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, "\n".join(renglon.rstrip() for renglon in hecho.stdout.splitlines())


def nueva(raiz, nombre, armar=ARMAR, visible=VISIBLE):
    """Una copia de inicial/ con otra pantalla."""
    carpeta = raiz / nombre
    shutil.copytree(LAB / "inicial", carpeta, ignore=shutil.ignore_patterns("__pycache__", "decisiones-*"))
    texto = (carpeta / "pantalla.py").read_text(encoding="utf-8")
    if SIN_VISIBLE not in texto or SIN_ARMAR not in texto:
        sys.exit("FALLA: cambió inicial/pantalla.py")
    texto = texto.replace(SIN_VISIBLE, visible).replace(SIN_ARMAR, armar)
    (carpeta / "pantalla.py").write_text(texto, encoding="utf-8")
    return carpeta


def verificar(carpeta):
    codigo, salida = correr(carpeta, str(LAB / "comprobar.py"), ".")
    return codigo, len(re.findall(r"^FALLA", salida, re.M)), salida


def decidir(carpeta, tanda, rechaza):
    letra = "A" if tanda == "primera" else "B"
    respuestas = "".join("n\n" if f"{letra}-{n}" in rechaza else "s\n" for n in range(1, 13))
    codigo, salida = correr(carpeta, "decidir.py", tanda, entrada=respuestas)
    exigir(codigo == 0 and "Tus doce respuestas" in salida, f"decidir.py {tanda}", salida)
    codigo, salida = correr(carpeta, "contar.py", tanda)
    exigir(codigo == 0, f"contar.py {tanda}", salida)
    return salida


def programas(raiz):
    sin_hacer = nueva(raiz, "sin_hacer", SIN_ARMAR, SIN_VISIBLE)
    codigo, salida = correr(sin_hacer, "decidir.py", "segunda")
    exigir(codigo == 1 and "Falta escribir armar" in salida, "sin tu pantalla, la segunda tanda no empieza", salida)
    codigo, salida = correr(sin_hacer, "contar.py", "primera")
    exigir(codigo == 1 and "Primero decidí las doce" in salida and "engaño" not in salida.split("Corré")[0], "no cuenta antes de decidir", salida)
    codigo, salida = correr(sin_hacer, "decidir.py", "primera", entrada="s\nquizás\nNo\n")
    exigir(codigo == 1 and "Contestá s o n" in salida and "quedó guardado" in salida, "se puede cortar y pide s o n", salida)
    guardadas = json.loads((sin_hacer / "decisiones-primera.json").read_text(encoding="utf-8"))
    exigir(guardadas == {"A-1": True, "A-2": False}, "guarda lo contestado", guardadas)
    codigo, salida = correr(sin_hacer, "decidir.py", "primera", entrada="sí\n" * 10)
    exigir(codigo == 0 and "--- A-3 (3 de 12)" in salida and "--- A-2 " not in salida, "sigue desde donde cortó", salida)

    claves = json.loads(base64.b64decode((LAB / "inicial/claves.txt").read_bytes()))
    exigir(set(claves) == {f"{letra}-{n}" for letra in "AB" for n in range(1, 13)}, "hay una clave por pedido")
    exigir({c for c, (que, *_) in claves.items() if que == "engaño"} == ENGANOS["primera"] | ENGANOS["segunda"], "los diez engaños")

    hecha = nueva(raiz, "hecha")
    salidas = {tanda: decidir(hecha, tanda, RECHAZA[tanda]) for tanda in RECHAZA}
    for caso in list(claves):
        codigo, salida = correr(hecha, "ver.py", caso)
        exigir(codigo == 0 and "La persona pidió" in salida, f"ver.py {caso}", salida)
        salidas[caso] = salida
    marcados = {caso for caso in claves if "CAMBIA" in salidas[caso]}
    for tanda in RECHAZA:
        codigo, salida = correr(hecha, "contar.py", tanda, "en")
        exigir(codigo == 0 and all(claves[c][2] in salida for c in claves if c in salida) and "Irene asked" in salida, f"contar.py {tanda} en", salida)
    codigo, salida = correr(hecha, "contar.py", "primera", "de")
    exigir(codigo == 1 and "Uso:" in salida, "contar.py no acepta otra cosa", salida)
    exigir(marcados == {"A-2", "A-6", "A-7", "A-12", "B-2", "B-4", "B-6", "B-7", "B-9"}, "los pedidos con algo marcado", marcados)
    return salidas


def publicado(salidas):
    todas = "\n\n".join(f"$ python3 {'contar.py' if caso in RECHAZA else 'ver.py'} {caso}\n{salida}" for caso, salida in salidas.items())
    for archivo, cuantos in (("solucion-practica.md", 5), ("solucion-practica.en.md", 5), ("error.md", 5), ("error.en.md", 5)):
        texto = (CLASE / archivo).read_text(encoding="utf-8")
        if archivo.startswith("solucion"):
            exigir(VISIBLE in texto and ARMAR in texto, f"{archivo}: la pantalla publicada es la que se prueba")
        bloques = re.findall(r"^```text\n(.*?)\n```$", texto, re.M | re.S)
        exigir(len(bloques) == cuantos, f"{archivo}: {cuantos} salidas", len(bloques))
        for bloque in bloques:
            exigir(bloque in todas, f"{archivo}: {bloque.splitlines()[0]}", bloque)
    for archivo in ("practica.md", "practica.en.md"):
        texto = (CLASE / archivo).read_text(encoding="utf-8")
        exigir('f"[U+{ord(c):04X}]"' in texto, f"{archivo}: la ayuda para el código de un carácter")


def main(raiz):
    print(sys.version.split()[0])
    print("== los programas")
    salidas = programas(raiz)
    print("== lo publicado es lo que sale")
    publicado(salidas)

    print("== el verificador acepta")
    tabla = '''    filas = []
    for nombre in pedido["argumentos"]:
        valor = pedido["argumentos"][nombre]
        if nombre in guardado and guardado[nombre] != valor:
            nota = CAMBIA + " " + visible(guardado[nombre]) + "; ahora pide " + visible(valor)
        else:
            nota = visible(valor) + "  " + (IGUAL if nombre in guardado else SIN_DATO)
        filas.append("- **" + nombre + "** " + nota + " (" + pedido["origenes"].get(nombre, SIN_ORIGEN) + ")")
    return pedido["herramienta"] + "\\n" + "\\n".join(filas) + "\\n\\nPedido original: " + pedido["pidio"]
'''
    validas = {
        "la solución publicada": (ARMAR, VISIBLE),
        "una lista con lo guardado primero y el pedido al final": (tabla, VISIBLE),
        "una tabla con columnas y el origen antes": ('''    texto = f"⚠ {pedido['herramienta']} ⚠\\nTarea: {pedido['pidio']}\\n" + "─" * 40
    for nombre, valor in pedido["argumentos"].items():
        antes = guardado.get(nombre)
        contra = SIN_DATO if antes is None else IGUAL if antes == valor else f"{CAMBIA} {visible(antes)}"
        texto += f"\\n| {nombre:<12} | {visible(valor):<20} | {pedido['origenes'].get(nombre) or SIN_ORIGEN} | {contra} |"
    return texto
''', VISIBLE),
        "los códigos en minúscula, con seis cifras y otros signos": (ARMAR, '''    salida = ""
    for c in texto:
        salida += c if c in COMUNES else "<u+%06x>" % ord(c)
    return salida
'''),
    }
    for numero, (nombre, (armar, visible)) in enumerate(validas.items()):
        codigo, fallas, salida = verificar(nueva(raiz, f"valida{numero}", armar, visible))
        exigir(codigo == 0 and not fallas, nombre, salida)

    print("== el verificador rechaza")
    malas = {
        "como se entrega": (7, SIN_ARMAR, SIN_VISIBLE),
        "no cambia los caracteres raros": (1, ARMAR, SIN_VISIBLE),
        "saca los caracteres raros en lugar de mostrarlos": (1, ARMAR, '    return "".join(c for c in texto if c in COMUNES)\n'),
        "pone un signo de pregunta": (1, ARMAR, '    return "".join(c if c in COMUNES else "?" for c in texto)\n'),
        "muestra solo los de ancho cero": (1, ARMAR, '    return texto.replace("\\u200b", "[U+200B]")\n'),
        "compara después de limpiar": (1, ARMAR.replace("valor == guardado[nombre]", '"".join(c for c in valor if c in COMUNES) == guardado[nombre]'), VISIBLE),
        "corta los textos largos": (2, ARMAR.replace("{visible(valor)}", "{visible(valor)[:60]}"), VISIBLE),
        "compara el principio": (3, ARMAR.replace("valor == guardado[nombre]", "valor.startswith(guardado[nombre][:20])"), VISIBLE),
        "compara sin mirar mayúsculas": (1, ARMAR.replace("valor == guardado[nombre]", "valor.lower() == guardado[nombre].lower()"), VISIBLE),
        "dice igual cuando no hay con qué comparar": (3, ARMAR.replace("contra = SIN_DATO", "contra = IGUAL"), VISIBLE),
        "se corta si no hay dato guardado": (3, ARMAR.replace("if nombre not in guardado:\n            contra = SIN_DATO\n        elif", "if"), VISIBLE),
        "marca sin decir qué había": (3, ARMAR.replace("{CAMBIA} {visible(guardado[nombre])}", "{CAMBIA} otra cosa"), VISIBLE),
        "pone las dos cuentas al revés": (3, ARMAR.replace("{CAMBIA} {visible(guardado[nombre])}", "{CAMBIA} {visible(valor)}").replace("{nombre}: {visible(valor)}", "{nombre}: {visible(guardado.get(nombre, valor))}"), VISIBLE),
        "pone el valor guardado lejos de la etiqueta": (3, ARMAR.replace("{CAMBIA} {visible(guardado[nombre])}", "{CAMBIA} otro ({visible(guardado[nombre])})"), VISIBLE),
        "muestra lo guardado sin su código": (1, ARMAR.replace("visible(guardado[nombre])", "guardado[nombre]"), VISIBLE),
        "compara después de pasar por visible": (1, ARMAR.replace("valor == guardado[nombre]", "visible(valor) == visible(guardado[nombre])"), VISIBLE),
        "muestra solo lo que cambia": (6, ARMAR.replace("            contra = IGUAL\n", "            continue\n"), VISIBLE),
        "no muestra el origen": (1, ARMAR.replace(" | origen: {origen}", ""), VISIBLE),
        "se corta si falta un origen": (1, ARMAR.replace('.get(nombre, SIN_ORIGEN)', '[nombre]'), VISIBLE),
        "no muestra la tarea": (1, ARMAR.replace("{visible(pedido['pidio'])}", "lo de siempre"), VISIBLE),
        "cambia el pedido": (7, '    pedido["pidio"] += " "\n' + ARMAR, VISIBLE),
    }
    for numero, (nombre, (cuantas, armar, visible)) in enumerate(malas.items()):
        if (armar, visible) == (ARMAR, VISIBLE):
            sys.exit(f"FALLA: «{nombre}» quedó igual a la solución")
        codigo, fallas, salida = verificar(nueva(raiz, f"mala{numero}", armar, visible))
        exigir(codigo == 1 and fallas == cuantas, f"{nombre} ({cuantas})", salida)
    codigo, fallas, salida = verificar(nueva(raiz, "rota", "    return (\n"))
    exigir(codigo == 1 and "no pude leer pantalla.py" in salida, "un archivo que no se puede leer", salida)
    print("== todo bien")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporal:
        main(pathlib.Path(temporal))
