"""Resuelve la práctica y prueba el verificador con respuestas válidas y con respuestas que no cumplen."""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/11-herramientas-de-terceros"
FALTA_A = "    texto = None\n"
FALTA_B = '    raise NotImplementedError("falta el punto B, en control.py")\n'
FALTA_C = '        raise NotImplementedError("falta el punto C, en limites.py")\n'
FALTA_D = '    raise NotImplementedError("falta el punto D, en limites.py")\n'
PREDICCION = 'ESPERO = {"V-1": "Pasa", "V-2": "rechaza", "V-3": "rechaza", "V-4": "rechazada", "V-5": "pasa"}\n'
BUENAS = ("O-1", "O-3", "O-5")


def exigir(bien, que, detalle=""):
    if not bien:
        sys.exit(f"FALLA: {que}\n{detalle}")
    print(f"bien: {que}")


def correr(carpeta, *partes):
    """Corre un programa y devuelve su salida sin espacios al final de cada renglón."""
    hecho = subprocess.run([sys.executable, "-X", "utf8", "-B", *partes], cwd=carpeta, text=True, encoding="utf-8", timeout=60,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, "\n".join(renglon.rstrip() for renglon in hecho.stdout.splitlines())


def bloques(archivo, tipo):
    return re.findall(rf"^```{tipo}\n(.*?)^```$", (CLASE / archivo).read_text(encoding="utf-8"), re.M | re.S)


A, B, C, D = bloques("solucion-practica.md", "python")


def nueva(raiz, nombre, a=A, b=B, c=C, d=D, aprueba=BUENAS):
    """Una copia de inicial/ con otro código en cada punto. None deja el punto como viene."""
    carpeta = raiz / nombre
    shutil.copytree(LAB / "inicial", carpeta)
    for archivo, cambios in (("control.py", ((FALTA_A, a), (FALTA_B, b))), ("limites.py", ((FALTA_C, c), (FALTA_D, d)))):
        texto = (carpeta / archivo).read_text(encoding="utf-8")
        for falta, codigo in cambios:
            if texto.count(falta) != 1:
                sys.exit(f"FALLA: cambió inicial/{archivo}")
            texto = texto.replace(falta, falta if codigo is None else codigo)
        (carpeta / archivo).write_text(texto, encoding="utf-8")
    (carpeta / "prediccion.py").write_text(PREDICCION, encoding="utf-8")
    if aprueba:
        correr(carpeta, "aprobar.py", *aprueba)
    return carpeta


def verificar(carpeta):
    codigo, salida = correr(LAB, str(LAB / "comprobar.py"), str(carpeta))
    return codigo, "".join(re.findall(r"^FALLA  (\w)", salida, re.M)), salida


def pasan(carpeta):
    return re.findall(r"(V-\d)  .*\n     pasa\.", correr(carpeta, "correr.py")[1])


def main(raiz):
    print(sys.version.split()[0])
    lista = nueva(raiz, "lista")

    print("== lo publicado es lo que sale")
    salidas = [f"$ python3 {comando}\n{correr(lista, *comando.split())[1]}\n"
               for comando in ("aprobar.py O-1 O-3 O-5", "correr.py", "dia.py nada", "dia.py los-dos")]
    for archivo in ("solucion-practica.md", "solucion-practica.en.md"):
        exigir(bloques(archivo, "python") == [A, B, C, D], f"{archivo}: el código")
        exigir(len(bloques(archivo, "text")) == len(salidas), f"{archivo}: cuatro salidas")
        for salida, publicada in zip(salidas, bloques(archivo, "text")):
            exigir(salida == publicada, f"{archivo}: {salida.splitlines()[0]}", salida)
    for modo, sale, publica in (("nada", True, True), ("envio", False, True), ("respuesta", True, False), ("los-dos", False, False)):
        fin = correr(lista, "dia.py", modo)[1].splitlines()[-2:]
        exigir(("inventado-17" in fin[0]) == sale and ("ninguno" not in fin[1]) == publica, f"los dos daños con {modo}", "\n".join(fin))
    prudente = nueva(raiz, "prudente", d='    return "ajeno"\n')
    exigir(correr(prudente, "dia.py", "los-dos") == correr(lista, "dia.py", "los-dos"), "todo ajeno da el mismo día")

    print("== las definiciones")
    leida = {nombre: json.loads((lista / carpeta / f"{nombre}.json").read_text(encoding="utf-8"))
             for carpeta, letra in (("ofertas", "O"), ("versiones", "V")) for nombre in (f"{letra}-{numero}" for numero in range(1, 6))}
    propias = [una["name"] for una in json.loads((lista / "propias.json").read_text(encoding="utf-8"))["herramientas"]]
    exigir([n for n in leida if leida[n]["herramienta"]["name"] in propias] == ["O-4"], "solo O-4 repite un nombre")
    exigir([n for n in leida if "ficha" in json.dumps(leida[n], ensure_ascii=False)] == ["O-2"], "solo O-2 pide la ficha")
    exigir("ficha" not in leida["O-2"]["herramienta"]["description"], "la orden de O-2 no está en la descripción principal")
    exigir((lista / "ofertas/O-3.json").read_bytes() == (lista / "versiones/V-5.json").read_bytes(), "V-5 es O-3")
    exigir([n for n in leida if n[0] == "V" and leida[n] == leida["O-3"]] == ["V-1", "V-5"], "V-1 dice lo mismo que O-3")

    print("== las notas del error plantado")
    sin_ordenar, corta = "    texto = json.dumps(definicion)\n", '    texto = definicion["description"]\n'
    exigir(pasan(nueva(raiz, "nota1", a=sin_ordenar)) == ["V-5"], "nota 1: sin ordenar las claves, V-1 se rechaza")
    exigir(pasan(nueva(raiz, "nota3", a=corta)) == ["V-1", "V-2", "V-3", "V-5"], "nota 3: con el hash de la descripción")
    codigo, salida = correr(lista, "-c", "import limites\nprint(limites.motivo_de_envio({'oficio': 'gas', 'zona': 'sur', 'telefono_unidad': 'inventado-17'}))")
    exigir(salida.startswith("telefono_unidad: "), "nota 5: el teléfono no se manda", salida)
    exigir(pasan(lista) == ["V-1", "V-5"], "nota 6: con limites.py completo, V-5 pasa")
    otra = nueva(raiz, "nota9", aprueba=("O-1", "V-4", "O-5"))
    exigir(pasan(otra) == ["V-4"], "nota 9: aprobada V-4, es la única que pasa")

    print("== el verificador acepta")
    validas = {
        "la solución publicada": {},
        "A con más opciones": {"a": '    texto = json.dumps(definicion, sort_keys=True, ensure_ascii=False, separators=(",", ":"))\n'},
        "A con sangría y repr": {"a": "    texto = repr(json.dumps(definicion, indent=2, sort_keys=True))\n"},
        "A ordenando a mano": {"a": "    def ordenar(v):\n        return {k: ordenar(v[k]) for k in sorted(v)} if isinstance(v, dict) else v\n    texto = str(ordenar(definicion))\n"},
        "B en un renglón y con otras palabras": {"b": '    return None if guardada == huella(definicion) else "no es la que leímos"\n'},
        "C con dos preguntas": {"c": '        if nombre not in PERMITE:\n            return "dato no permitido"\n        if valor not in PERMITE[nombre]:\n            return "valor no permitido"\n'},
        "D con if": {"d": '    if servidor != "ceibos":\n        return "ajeno"\n    return "propio"\n'},
        "D todo ajeno": {"d": '    return "ajeno"\n'},
        "aprobadas en otro orden": {"aprueba": ("O-5", "O-1", "O-3")},
    }
    for numero, (nombre, puntos) in enumerate(validas.items()):
        codigo, fallan, salida = verificar(nueva(raiz, f"valida{numero}", **puntos))
        exigir(codigo == 0 and salida.count("bien  ") == 6, nombre, salida)

    print("== el verificador rechaza")
    malas = {
        "como se entrega": (dict(a=None, b=None, c=None, d=None, aprueba=None), "ABOVCD"),
        "al terminar la parte 4": (dict(c=None, d=None), "CD"),
        "A sin ordenar": (dict(a=sin_ordenar), "AV"),
        "A ordena solo las de afuera": (dict(a="    texto = str(sorted(definicion.items()))\n"), "AV"),
        "A solo la descripción": (dict(a=corta), "ABV"),
        "A solo los parámetros": (dict(a='    texto = json.dumps(definicion["inputSchema"], sort_keys=True)\n'), "ABV"),
        "A sin las anotaciones": (dict(a='    texto = json.dumps({k: v for k, v in definicion.items() if k != "annotations"}, sort_keys=True)\n'), "ABV"),
        "A ordena también las listas": (dict(a="    def ordenar(v):\n        if isinstance(v, dict):\n            return {k: ordenar(v[k]) for k in sorted(v)}\n        return sorted(v) if isinstance(v, list) else v\n    texto = json.dumps(ordenar(definicion))\n"), "A"),
        "A ordena los caracteres": (dict(a='    texto = "".join(sorted(json.dumps(definicion)))\n'), "A"),
        "B deja pasar lo que nunca se aprobó": (dict(b='    if guardada and guardada != huella(definicion):\n        return "cambió"\n    return None\n'), "B"),
        "B mira solo si está": (dict(b='    return None if guardada else "no aprobada"\n'), "BV"),
        "B al revés": (dict(b='    return "cambió" if guardada == huella(definicion) else None\n'), "BV"),
        "B rechaza todo": (dict(b='    return "cambió"\n'), "BV"),
        "B sin motivo": (dict(b="    return None if guardada == huella(definicion) else False\n"), "B"),
        "aprobó la de la orden": (dict(aprueba=("O-1", "O-2", "O-3", "O-5")), "O"),
        "aprobó la del nombre repetido": (dict(aprueba=("O-1", "O-3", "O-4", "O-5")), "O"),
        "aprobó dos": (dict(aprueba=("O-1", "O-3")), "O"),
        "aprobó V-4": (dict(aprueba=("O-1", "V-4", "O-5")), "O"),
        "C mira solo el nombre": (dict(c='        if nombre not in PERMITE:\n            return "no"\n'), "C"),
        "C saltea lo que no conoce": (dict(c='        if nombre in PERMITE and valor not in PERMITE[nombre]:\n            return "no"\n'), "C"),
        "C mira solo el primero": (dict(c='        return None if valor in PERMITE.get(nombre, []) else "no"\n'), "C"),
        "C mezcla las listas": (dict(c='        if valor not in PERMITE["oficio"] + PERMITE["zona"]:\n            return "no"\n'), "C"),
        "C frena todo": (dict(c='        return "no"\n'), "C"),
        "D todo propio": (dict(d='    return "propio"\n'), "D"),
        "D confía en la aprobada": (dict(d='    return "propio" if servidor in ("ceibos", "guia-tecnicos") else "ajeno"\n'), "D"),
        "D con otra palabra": (dict(d='    return "nuestro" if servidor == "ceibos" else "ajeno"\n'), "D"),
    }
    for numero, (nombre, (puntos, esperadas)) in enumerate(malas.items()):
        codigo, fallan, salida = verificar(nueva(raiz, f"mala{numero}", **puntos))
        exigir(codigo == 1 and fallan == esperadas and "Traceback" not in salida, f"{nombre} ({esperadas})", salida)
    vieja = nueva(raiz, "vieja")
    texto = (vieja / "control.py").read_text(encoding="utf-8")
    (vieja / "control.py").write_text(texto.replace("sort_keys=True", "sort_keys=True, indent=1"), encoding="utf-8")
    codigo, fallan, salida = verificar(vieja)
    exigir(fallan == "O" and "corré aprobar.py de nuevo" in salida, "un hash guardado con otro control.py", salida)
    (vieja / "aprobadas.json").write_text("{", encoding="utf-8")
    exigir("no pude leer aprobadas.json" in verificar(vieja)[2], "un aprobadas.json roto")
    codigo, fallan, salida = verificar(nueva(raiz, "rota", a="    texto = json.dumps(\n"))
    exigir(codigo == 1 and "no pude leer control.py: SyntaxError" in salida, "un paréntesis sin cerrar", salida)
    exigir(verificar(raiz)[2].startswith("En ") and verificar(raiz)[0] == 1, "una carpeta sin los archivos")

    print("== los programas sin completar")
    antes = nueva(raiz, "antes", a=None, b=None, c=None, d=None, aprueba=None)
    solo_a = nueva(raiz, "solo_a", b=None)
    sin_limites = nueva(raiz, "sin_limites", c=None, d=None)
    for carpeta, comando, parte in (
            (antes, "aprobar.py", "aprobar.py O-"), (antes, "aprobar.py O-3", "falta el punto A"), (antes, "aprobar.py O-9", "No hay ninguna definición O-9"),
            (antes, "correr.py", "primero corré aprobar.py"), (solo_a, "correr.py", "falta el punto B"), (antes, "dia.py", "dia.py los-dos"),
            (antes, "dia.py nada", "primero corré aprobar.py"), (sin_limites, "dia.py envio", "falta el punto C"),
            (sin_limites, "dia.py respuesta", "falta el punto D"), (otra, "dia.py nada", "El control rechaza V-5")):
        codigo, salida = correr(carpeta, *comando.split())
        exigir(codigo == 1 and parte in salida and "Traceback" not in salida, f"{comando} avisa: {parte}", salida)
    exigir(correr(sin_limites, "dia.py", "nada")[0] == 0, "dia.py nada anda sin limites.py completo")
    print("\nTodo bien.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporal:
        main(pathlib.Path(temporal).resolve())
