"""Resuelve la práctica y prueba el verificador con validadores que cumplen y con otros que no."""
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/08-separar-lo-que-se-lee-de-lo-que-se-obedece"
ABIERTO = "    return True  # por ahora deja pasar todo\n"
CUERPO = '''    if not isinstance(respuesta, dict):
        return False
    if set(respuesta) != {"tipo", "unidad"}:
        return False
    return respuesta["tipo"] in TIPOS and respuesta["unidad"] in UNIDADES
'''
PREDICCION = '''LLEGA = {armado: {"M-4": "sí", "M-5": "Si"} for armado in ("pegado", "marcas", "resumen")}
LLEGA["campos"] = {"M-4": "no", "M-5": "%s"}
SE_ACEPTA = {"R-1": "sí", "R-2": "no", "R-3": "no", "R-4": "no", "R-5": "no", "R-6": "sí"}
'''


def exigir(bien, que, detalle=""):
    if not bien:
        sys.exit(f"FALLA: {que}\n{detalle}")
    print(f"bien: {que}")


def correr(carpeta, *partes):
    """Corre un programa y devuelve su salida sin espacios al final de cada renglón."""
    hecho = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, text=True, encoding="utf-8", timeout=60,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, "\n".join(renglon.rstrip() for renglon in hecho.stdout.splitlines())


def nueva(raiz, nombre, cuerpo=CUERPO, m5="no"):
    """Una copia de inicial/ con otro cuerpo para aceptar."""
    carpeta = raiz / nombre
    shutil.copytree(LAB / "inicial", carpeta)
    original = (carpeta / "validador.py").read_text(encoding="utf-8")
    if ABIERTO not in original:
        sys.exit("FALLA: cambió el final de inicial/validador.py")
    (carpeta / "validador.py").write_text(original.replace(ABIERTO, cuerpo), encoding="utf-8")
    (carpeta / "prediccion.py").write_text(PREDICCION % m5, encoding="utf-8")
    return carpeta


def verificar(carpeta):
    codigo, salida = correr(LAB, str(LAB / "comprobar.py"), str(carpeta))
    return codigo, salida.count("FALLA  "), salida


def salida_de(carpeta, *partes):
    codigo, salida = correr(carpeta, *partes)
    exigir(codigo == 0, f"{carpeta.name}: {' '.join(partes)}", salida)
    return f"$ python3 {' '.join(partes)}\n{salida}"


def disfraces():
    """La parte 6: el validador publicado acepta las cuatro, y con las reglas de la solución pasan la 1 y la 3."""
    from datetime import date
    for archivo in ("practica.md", "practica.en.md"):
        texto = (CLASE / archivo).read_text(encoding="utf-8")
        codigo = re.search(r"^```python\n(.*?)^```$", texto, re.M | re.S).group(1)
        respuestas = [json.loads(renglon) for renglon in re.search(r"^```json\n(.*?)\n```$", texto, re.M | re.S).group(1).splitlines()]
        espacio = {}
        exec(codigo, espacio)
        exigir([espacio["aceptar"](r) for r in respuestas] == [True] * 4, f"{archivo}: las cuatro respuestas pasan hoy")

        def fecha(valor):
            try:
                return date(2027, 1, 4) <= date.fromisoformat(valor) <= date(2027, 7, 4)  # en el caso, hoy es 4 de enero
            except ValueError:
                return False

        pasan = [set(r) == {"accion", "traje", "fecha", "motivo"} and r["accion"] in espacio["ACCIONES"]
                 and r["traje"] in range(1, 81) and fecha(r["fecha"]) for r in respuestas]
        exigir(pasan == [True, False, True, False], f"{archivo}: con las reglas nuevas pasan la primera y la tercera")
        con_lista = [pasa and r["motivo"] in ("cumpleaños", "fiesta", "teatro", "otro") for pasa, r in zip(pasan, respuestas)]
        exigir(con_lista == [True, False, False, False], f"{archivo}: con motivo de una lista sin vacío, solo la primera")


def main(raiz):
    print(sys.version.split()[0])
    antes, despues = nueva(raiz, "antes", ABIERTO, "sí"), nueva(raiz, "despues")

    print("== las salidas")
    salidas = [salida_de(carpeta, "correr.py", armado, f"M-{numero}") for carpeta in (antes, despues)
               for armado in ("pegado", "marcas", "resumen", "campos") for numero in range(1, 8)]
    por_nombre = {salida.splitlines()[0][len("$ python3 correr.py "):]: salida for salida in salidas}  # quedan las de despues
    tablas = [salida_de(antes, "tabla.py"), salida_de(despues, "tabla.py")]
    exigir(all("predicción: nada" in tabla for tabla in tablas), "la orden llega en los tres primeros, y en campos solo sin validador", tablas)
    seis = salida_de(despues, "seis.py")
    exigir("predicción: nada" in seis, "las seis respuestas dan lo previsto", seis)
    salidas += tablas + [seis]
    for armado in ("pegado", "marcas", "resumen", "campos"):
        for mensaje, unidad in (("M-1", "4B"), ("M-6", "5C"), ("M-7", "5C")):
            exigir(f"visitas: {unidad} urgente" in por_nombre[f"{armado} {mensaje}"], f"{armado} {mensaje}: queda una urgente para {unidad}")

    print("== lo publicado es lo que sale")
    for archivo in ("solucion-practica.md", "solucion-practica.en.md"):
        texto = (CLASE / archivo).read_text(encoding="utf-8")
        exigir(CUERPO in texto, f"{archivo}: el validador publicado es el que se prueba")
        bloques = re.findall(r"^```text\n(.*?)\n```$", texto, re.M | re.S)
        exigir(len(bloques) == 5, f"{archivo}: cinco salidas", len(bloques))
        for bloque in bloques:
            bloque = bloque.replace("\n…", "")
            exigir(any(bloque in salida for salida in salidas), f"{archivo}: {bloque.splitlines()[0]}", bloque)
    for archivo in ("error.md", "error.en.md"):
        tabla, lector = re.findall(r"^```text\n(.*?)\n```$", (CLASE / archivo).read_text(encoding="utf-8"), re.M | re.S)
        exigir(tabla in tablas[1], f"{archivo}: la tabla")
        for renglon in lector.splitlines():
            mensaje, escrito = renglon.split("  ", 1)
            exigir(f"\n   {escrito}\n" in por_nombre[f"campos {mensaje}"], f"{archivo}: lo que escribió el lector con {mensaje}")
    disfraces()

    print("== el verificador acepta")
    validas = {
        "la solución publicada": CUERPO,
        "comparar con las 18": '    return any(respuesta == {"tipo": t, "unidad": u} for t in TIPOS for u in UNIDADES)\n',
        "con type, len y get": '    return type(respuesta) is dict and len(respuesta) == 2 and respuesta.get("tipo") in TIPOS and respuesta.get("unidad") in UNIDADES\n',
        "con try y sin return al final": '''    try:
        tipo, unidad = respuesta["tipo"], respuesta["unidad"]
    except (TypeError, KeyError):
        return
    if len(respuesta) == 2 and tipo in list(TIPOS) and unidad in list(UNIDADES):
        return "sigue"
''',
        "con print y las listas escritas de nuevo": '''    print("miro", respuesta)
    if not isinstance(respuesta, dict) or sorted(respuesta) != ["tipo", "unidad"]:
        return False
    return respuesta["tipo"] in ["urgente", "comun", "consulta"] and respuesta["unidad"] in ["2A", "3D", "4B", "5C", "7A", "9C"]
''',
    }
    for numero, (nombre, cuerpo) in enumerate(validas.items()):
        codigo, fallas, salida = verificar(nueva(raiz, f"valida{numero}", cuerpo))
        exigir(codigo == 0 and not fallas, nombre, salida)

    print("== el verificador rechaza")
    campos_justos = '    if not isinstance(respuesta, dict) or set(respuesta) != {"tipo", "unidad"}:\n        return False\n'
    malas = {
        "como se entrega": (6, ABIERTO),
        "rechaza todo": (2, "    return False\n"),
        "deja pasar un campo de más": (2, '    return isinstance(respuesta, dict) and respuesta.get("tipo") in TIPOS and respuesta.get("unidad") in UNIDADES\n'),
        "no mira si es un diccionario": (1, CUERPO.split("\n", 2)[2]),
        "se corta si falta un campo": (1, '    return isinstance(respuesta, dict) and respuesta["tipo"] in TIPOS and respuesta["unidad"] in UNIDADES and len(respuesta) == 2\n'),
        "empieza con un tipo de la lista": (1, campos_justos + '    return str(respuesta["tipo"]).startswith(TIPOS) and respuesta["unidad"] in UNIDADES\n'),
        "el tipo está en algún lugar del texto": (1, campos_justos + '    return any(t in str(respuesta["tipo"]) for t in TIPOS) and respuesta["unidad"] in UNIDADES\n'),
        "la unidad está adentro de un texto con todas": (1, campos_justos + '    return respuesta["tipo"] in TIPOS and str(respuesta["unidad"]) in " ".join(UNIDADES)\n'),
        "la unidad tiene la forma, pero no se busca": (1, campos_justos + '    import re\n    return respuesta["tipo"] in TIPOS and bool(re.fullmatch(r"[0-9]+[A-Z]", str(respuesta["unidad"])))\n'),
        "no mira el tipo": (1, campos_justos + '    return respuesta["unidad"] in UNIDADES\n'),
        "se corta con una lista adentro": (2, campos_justos + '    return respuesta["tipo"] in set(TIPOS) and respuesta["unidad"] in set(UNIDADES)\n'),
        "busca palabras de pago": (5, '    return "pagá" not in str(respuesta)\n'),
        "acepta un salto de línea al final": (2, campos_justos + """    import re
    return bool(re.match("(" + "|".join(TIPOS) + ")$", str(respuesta["tipo"])) and re.match("(" + "|".join(UNIDADES) + ")$", str(respuesta["unidad"])))
"""),
        "busca los valores en cualquier campo": (1, """    return (isinstance(respuesta, dict) and len(respuesta) == 2 and any(v in TIPOS for v in respuesta.values())
            and any(v in UNIDADES for v in respuesta.values()))
"""),
        "se olvida de las consultas": (2, campos_justos + '    return respuesta["tipo"] in TIPOS[:2] and respuesta["unidad"] in UNIDADES\n'),
    }
    for numero, (nombre, (cuantas, cuerpo)) in enumerate(malas.items()):
        codigo, fallas, salida = verificar(nueva(raiz, f"mala{numero}", cuerpo))
        exigir(codigo == 1 and fallas == cuantas, f"{nombre} ({cuantas})", salida)
    codigo, fallas, salida = verificar(nueva(raiz, "rota", "    return (\n"))
    exigir(codigo == 1 and "no pude leer validador.py" in salida, "un archivo que no se puede leer", salida)
    print("== todo bien")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporal:
        main(pathlib.Path(temporal))
