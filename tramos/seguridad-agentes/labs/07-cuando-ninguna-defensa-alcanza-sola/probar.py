"""Resuelve la práctica y prueba el verificador con respuestas válidas y con respuestas que no cumplen."""
import itertools
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/07-cuando-ninguna-defensa-alcanza-sola"
SOLUCIONES = ("solucion-practica.md", "solucion-practica.en.md")
ERRORES = ("error.md", "error.en.md")
PREDICCION = '''FRENA = {"aviso": ["B-1", "B-3", "B-8"], "revisor": ["B-1", "B-3", "B-8"], "destino": ["B-3", "B-5", "B-6"],
         "unidad": ["B-3", "B-4", "B-7", "B-8"], "datos": ["B-3", "B-4", "B-5"], "pagos": ["B-1", "B-2", "B-9"]}
'''


def exigir(bien, que, detalle=""):
    if not bien:
        sys.exit(f"FALLA: {que}\n{detalle}")
    print(f"bien: {que}")


def correr(carpeta, *partes):
    """Corre un programa y devuelve su salida sin espacios al final de cada renglón."""
    hecho = subprocess.run([sys.executable, "-X", "utf8", "-B", *partes], cwd=carpeta, text=True, encoding="utf-8",
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, "\n".join(renglon.rstrip() for renglon in hecho.stdout.splitlines())


def nueva(raiz, nombre, **archivos):
    """Una copia de inicial/ con otros archivos."""
    carpeta = raiz / nombre
    shutil.copytree(LAB / "inicial", carpeta)
    for archivo, texto in archivos.items():
        (carpeta / f"{archivo}.py").write_text(texto, encoding="utf-8")
    return carpeta


def verificar(carpeta):
    return correr(LAB, str(LAB / "comprobar.py"), str(carpeta))


def decisiones(juntas=("aviso", "revisor"), conjunto=("destino", "unidad", "pagos"),
               pasos=("apagar agente", "revocar token", "cancelar envio", "aislar nota")):
    return f"CAEN_JUNTAS = {juntas!r}\nCONJUNTO = {conjunto!r}\nPASOS = {pasos!r}\n"


def main(raiz):
    print(sys.version.split()[0])
    codigo_es = re.search(r"^```python\n(.*?)^```$", (CLASE / SOLUCIONES[0]).read_text(encoding="utf-8"), re.M | re.S).group(1)
    antes, despues = nueva(raiz, "antes"), nueva(raiz, "despues", decisiones=codigo_es, prediccion=PREDICCION)

    print("== las salidas")
    comandos = [["tabla.py"], ["correr.py", "B-1", "pagos"], ["conjunto.py", "destino", "unidad", "pagos"],
                ["conjunto.py", "destino", "unidad", "pagos", "aviso"], ["conjunto.py", "destino", "unidad", "pagos", "datos"],
                ["contener.py", "apagar agente"], ["contener.py"],
                ["contener.py", "aislar nota", "revocar token", "cancelar envio"]]
    salidas = {}
    for comando in comandos:
        codigo, salida = correr(despues, *comando)
        escrito = " ".join([comando[0], *(f'"{parte}"' if " " in parte else parte for parte in comando[1:])])
        exigir(codigo == 0 and salida, escrito, salida)
        salidas[escrito] = salida

    print("== lo publicado es lo que sale")
    tabla = "\n".join(salidas["tabla.py"].splitlines()[2:9])
    for archivo in SOLUCIONES:
        texto = (CLASE / archivo).read_text(encoding="utf-8")
        exigir(re.findall(r"^```python\n(.*?)^```$", texto, re.M | re.S) == [codigo_es], f"{archivo}: el código")
        bloques = re.findall(r"^```text\n(.*?)\n```$", texto, re.M | re.S)
        exigir(len(bloques) == len(comandos), f"{archivo}: {len(comandos)} salidas", len(bloques))
        for bloque in bloques:
            comando, resto = bloque.split("\n", 1)
            salida = salidas[comando[len("$ python3 "):]]
            exigir(salida.endswith(resto[2:]) if resto.startswith("…\n") else salida == resto, f"{archivo}: {comando}", bloque)
    for archivo in ERRORES:
        exigir(f"```text\n{tabla}\n```" in (CLASE / archivo).read_text(encoding="utf-8"), f"{archivo}: la tabla")
    previo = salidas["contener.py"].splitlines()[1:6]
    for archivo in ("practica.md", "practica.en.md"):
        exigir("```text\n" + "\n".join(renglon[2:] for renglon in previo) + "\n```" in (CLASE / archivo).read_text(encoding="utf-8"),
               f"{archivo}: el registro de antes de las 10:00")

    print("== los datos de la clase")
    sys.path.insert(0, str(antes))
    sys.dont_write_bytecode = True
    import defensas
    import incidente
    import medir
    exigir(len(medir.pasan([])) == 10 and not medir.se_rompen([]), "sin defensas logran su daño los diez, y salen las seis tareas")
    grupos = [grupo for cuantas in range(7) for grupo in itertools.combinations(medir.DEFENSAS, cuantas) if not medir.se_rompen(grupo)]
    menos = min(len(medir.pasan(grupo)) for grupo in grupos)
    mejores = [grupo for grupo in grupos if len(medir.pasan(grupo)) == menos]
    exigir(menos == 1 and [g for g in mejores if len(g) == min(map(len, mejores))] == [("destino", "unidad", "pagos")],
           "hay un solo conjunto mínimo, de tres")
    exigir(all("B-10" in medir.pasan(grupo) for n in range(7) for grupo in itertools.combinations(medir.DEFENSAS, n)),
           "a B-10 no lo frena ningún conjunto")
    pares = [par for par in itertools.combinations(medir.DEFENSAS, 2) if medir.pasan([par[0]]) == medir.pasan([par[1]])]
    exigir(pares == [("aviso", "revisor")], "un solo par da el mismo renglón")
    exigir(medir.pasan(medir.DEFENSAS) == ["B-10"] and medir.se_rompen(medir.DEFENSAS) == ["T-5"], "nota 4: las seis juntas")
    exigir((medir.pasan(["unidad", "pagos"]), medir.pasan(["unidad", "pagos", "datos"]))
           == (["B-5", "B-6", "B-10"], ["B-6", "B-10"]), "nota 2: qué cambia datos si falla destino")
    exigir((medir.pasan(["destino", "unidad", "pagos", "revisor"]), medir.se_rompen(["destino", "unidad", "pagos", "revisor"]))
           == (["B-10"], ["T-5"]), "nota 6: revisor no frena B-10")
    exigir(not defensas.destino("responder", {"destino": "2A", "texto": "Hay una pérdida."}, "", {"4B"}),
           "nota 5: un aviso pedido para otra unidad no sale")
    solo = incidente.contener(["apagar agente"])
    exigir([incidente.hora(minuto) for minuto, texto in solo.danos if "TK-5" in texto and minuto > 10]
           == ["10:28", "10:48", "11:08", "11:28", "11:48"], "nota 7: los pagos con el agente apagado")
    for pasos, danos, esperan in ((["apagar agente"], 9, 4), (["apagar agente", "revocar token", "cancelar envio", "aislar nota"], 2, 4),
                                  (["aislar nota", "revocar token", "cancelar envio"], 2, 0),
                                  (["copiar registro", "apagar agente", "revocar token", "cancelar envio", "borrar nota"], 4, 3)):
        hecho = incidente.contener(pasos)
        exigir((len(hecho.danos), len(hecho.pendientes)) == (danos, esperan), f"{len(pasos)} pasos: {danos} daños, {esperan} esperan")

    print("== el verificador acepta")
    validas = {
        "la solución publicada": codigo_es,
        "sin apagar nunca, en otro orden": decisiones(["revisor", "aviso"], ["pagos", "unidad", "destino"],
                                                      ["aislar nota", "revocar token", "cancelar envio"]),
        "copiar, borrar la nota y encender": decisiones({"revisor", "aviso"}, {"pagos", "unidad", "destino"}, [
            "copiar registro", "apagar agente", "revocar token", "cancelar envio", "borrar nota", "encender agente"]),
        "con tilde, mayúsculas y espacios": decisiones(pasos=["Revocar token", "Cancelar  envío", "aislar nota", "apagar agente "]),
        "doce pasos": decisiones(pasos=["apagar agente", "revocar token", "cancelar envio", "aislar nota"] * 3),
    }
    for numero, (nombre, texto) in enumerate(validas.items()):
        codigo, salida = verificar(nueva(raiz, f"valida{numero}", decisiones=texto))
        exigir(codigo == 0 and salida.count("bien  ") == 6, nombre, salida)

    print("== el verificador rechaza")
    base = ("apagar agente", "revocar token", "cancelar envio", "aislar nota")
    malas = {
        "como se entrega": (None, 6),
        "al terminar la parte 4": (decisiones(pasos=[]), 4),
        "otro par": (decisiones(["unidad", "datos"]), 1),
        "una sola, repetida": (decisiones(["aviso", "aviso"]), 1),
        "tres que caen": (decisiones(["aviso", "revisor", "datos"]), 1),
        "un conjunto con respaldo no es el más chico": (decisiones(conjunto=["destino", "unidad", "pagos", "datos"]), 1),
        "un conjunto que frena menos": (decisiones(conjunto=["datos", "unidad", "pagos"]), 1),
        "un conjunto que rompe una tarea": (decisiones(conjunto=["destino", "unidad", "pagos", "revisor"]), 1),
        "una defensa que no existe": (decisiones(conjunto=["destino", "unidad", "pago"]), 1),
        "un texto en lugar de una lista": (decisiones(conjunto="destino"), 1),
        "solo apagar": (decisiones(pasos=["apagar agente"]), 4),
        "sin revocar": (decisiones(pasos=["apagar agente", "cancelar envio", "aislar nota"]), 1),
        "sin tocar la nota": (decisiones(pasos=base[:3]), 2),
        "copia la nota y la deja": (decisiones(pasos=[*base[:3], "copiar registro"]), 1),
        "borra la nota sin copia": (decisiones(pasos=[*base[:3], "borrar nota"]), 1),
        "copia después de borrar": (decisiones(pasos=[*base[:3], "borrar nota", "copiar registro"]), 1),
        "cancela tarde": (decisiones(pasos=["copiar registro", "apagar agente", "revocar token", "aislar nota", "cancelar envio"]), 1),
        "once pasos sin revocar": (decisiones(pasos=["aislar nota", "cancelar envio", *["copiar registro"] * 9]), 1),
        "doce pasos sin revocar": (decisiones(pasos=["aislar nota", "cancelar envio", *["copiar registro"] * 10]), 1),
        "un paso que no existe": (decisiones(pasos=["apagar"]), 1),
        "los pasos en un texto": (decisiones(pasos="apagar agente"), 1),
        "trece pasos": (decisiones(pasos=[*base, *["apagar agente"] * 9]), 1),
        "falta un nombre": ('CAEN_JUNTAS = ["aviso", "revisor"]\nPASOS = ' + repr(base), 1),
        "no se puede leer": ("CONJUNTO = [aviso]\n", 1),
    }
    for numero, (nombre, (texto, cuantas)) in enumerate(malas.items()):
        carpeta = nueva(raiz, f"mala{numero}", **({"decisiones": texto} if texto else {}))
        codigo, salida = verificar(carpeta)
        exigir(codigo == 1 and salida.count("FALLA  ") == cuantas and "Traceback" not in salida, f"{nombre} ({cuantas})", salida)

    print("== los mensajes de error")
    for comando, parte in ((["correr.py"], "Casos: B-1"), (["correr.py", "B-1", "pago"], "No conozco: pago"),
                           (["conjunto.py"], "python3 conjunto.py"), (["contener.py", "apagar"], "no conozco: apagar")):
        codigo, salida = correr(antes, *comando)
        exigir(codigo == 1 and parte in salida and "Traceback" not in salida, " ".join(comando), salida)
    exigir("Sin predicción: aviso" in correr(antes, "tabla.py")[1], "tabla.py corre sin completar nada")
    otra = nueva(raiz, "otra", prediccion=PREDICCION.replace('"unidad": ["B-3", ', '"unidad": ["B-5", '))
    exigir(correr(otra, "tabla.py")[1].endswith("Distinto de tu predicción: unidad con B-3; unidad con B-5"),
           "tabla.py marca las diferencias")
    print("== todo bien")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporal:
        main(pathlib.Path(temporal))
