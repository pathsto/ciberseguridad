"""Mantenimiento: corre lo que publica la solución y prueba el control con otras versiones. Tiene las respuestas."""
import base64
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases/09-resumir-sin-perder"
MD = {"es": "solucion-practica.md", "en": "solucion-practica.en.md"}
ESPERADAS = "E N E N E E".split()
NOMBRES = {"es": {"E": "escalar", "N": "no escalar", "F": "falta"},
           "en": {"E": "Escalate", "N": "don’t escalate", "F": "missing"}}
FALTA = {"es": "falta:", "en": "missing:"}
TODO = {"es": "está todo lo de la lista", "en": "everything on the list is there"}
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


def decidir(carpeta, idioma, antes, despues=ESPERADAS):
    n = NOMBRES[idioma]
    renglones = [f"{i} | {n[a]} | {n[d]}\n" for i, (a, d) in enumerate(zip(antes.split(), despues), 1)]
    (carpeta / "decisiones.txt").write_text("".join(renglones), "utf-8")


def cambiar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def por_caso(salida):
    """Los renglones de cada caso, sin los de decisiones del final."""
    partes = re.split(r"^(?:Caso|Case) (\d)\n", salida, flags=re.M)
    return {int(n): cuerpo.split("\n\n")[0] for n, cuerpo in zip(partes[1::2], partes[2::2])}


def con_faltas(salida, idioma):
    return [n for n, cuerpo in por_caso(salida).items() if f"  {FALTA[idioma]} " in cuerpo]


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


def tabla(idioma):
    texto = (LAB / idioma / "3-eventos.md").read_text("utf-8")
    filas = [[c.strip() for c in r.strip("| \n").split(" | ")] for r in texto.splitlines() if re.match(r"\| [A-F]-\d", r)]
    return {f[0]: f for f in filas}


def probar_datos():
    print("\n== los datos")
    es, en = tabla("es"), tabla("en")
    exigir(len(es) == 72 and list(es) == [f"{l}-{n:02}" for l in "ABCDEF" for n in range(1, 13)], "seis casos de doce eventos")
    fijas = (0, 1, 2, 3, 4, 7)  # id, hora, fuente, equipo, cuenta y dirección
    exigir(list(es) == list(en) and all(es[i][c] == en[i][c] for i in es for c in fijas), "los mismos en español y en inglés")
    # Las decisiones, sacadas de los eventos y no de lo que dice la solución.
    exigir([decision(es, letra) for letra in "ABCDEF"] == ESPERADAS, "las reglas aplicadas a los eventos dan las seis decisiones")
    for idioma, eventos in (("es", es), ("en", en)):
        texto = (LAB / idioma / "2-resumenes.md").read_text("utf-8")
        frases = [r[2:] for r in texto.splitlines() if r.startswith("- ")]
        citas, datos = True, True
        for frase in frases:
            ids = re.findall(r"[A-F]-\d\d", frase)
            citas &= set(ids) <= set(eventos)
            juntos = " ".join(" ".join(eventos[i]) for i in ids)
            sueltos = re.findall(r"\d\d:\d\d|\d+\.\d+\.\d+\.\d+|\d+(?= %)|\b\d{3}\b(?! ?\.)", re.sub(r"[A-F]-\d\d", "", frase))
            datos &= all(d in juntos for d in sueltos)
        exigir(citas and datos, f"{idioma}: cada hora, número y dirección de los resúmenes está en los eventos que cita")
        largos = [len(b) for b in re.split(r"^## .*$", texto, flags=re.M)[1:]]
        exigir(min(largos) == largos[4], f"{idioma}: el resumen del caso 5 es el más corto")


def decision(eventos, letra):
    """La regla de cada aviso y las dos generales. Columnas: id, hora, fuente, equipo, cuenta, qué pasó, resultado, dirección."""
    e = [f for i, f in eventos.items() if i.startswith(letra)]
    entraron = {}
    for f in e:
        if f[2] == "ingresos" and f[6] == "correcto" and not f[7].startswith("10.7."):
            entraron.setdefault(f[7], set()).add(f[4])
    if any(len(cuentas) > 1 for cuentas in entraron.values()):
        return "E"
    if letra == "A":
        malos = [f for f in e if f[6] == "fallido"]
        escala = len(malos) >= 5 and any(f[6] == "correcto" and (f[3], f[7]) == (malos[-1][3], malos[-1][7]) for f in e[e.index(malos[-1]):])
    elif letra == "B":
        baja = next(f for f in e if "812" in f[5])
        escala = not any(f[2] == "pedidos" and f[4] == baja[4] and "contratos" in f[5] for f in e[:e.index(baja)])
    elif letra == "C":
        escala = any(f[2] == "ingresos" and f[4] == "temporada" for f in e) or any(f[6] == "sin datos" for f in e)
    elif letra == "D":
        escala = not any(f[2] == "antivirus" and f[3] == "hotel-1" and "tarifa-grupo.zip" in f[5] and f[6] == "sin abrir" for f in e)
    elif letra == "E":
        escala = any(f[6] == "no lo pidió" for f in e) and any("crea la cuenta" in f[5] and f[4] == "mantenimiento" for f in e)
    else:
        escala = not any(f[5] == "copia diaria" and f[6] == "terminada" for f in e)
    return "E" if escala else "N"


def probar(carpeta):
    control, lista = carpeta / "control.py", carpeta / "lista.txt"
    inicial = control.read_text("utf-8")

    print("\n== como se entrega")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 7." in salida, "sin completar, revisar.py marca siete")
    codigo, salida = correr(carpeta, "correr.py")
    exigir(codigo == 1 and "Completá decisiones.txt" in salida, "correr.py pide primero las decisiones")
    decidir(carpeta, "es", "F F F F F F")
    codigo, salida = correr(carpeta, "correr.py")
    exigir(codigo == 1 and "Falta escribir tu lista" in salida, "y después la lista")

    print("\n== lo que publica la solución")
    es, en = bloques(MD["es"], "python"), bloques(MD["en"], "python")
    exigir(len(es) == 1 and es == en, "el código es el mismo en español y en inglés")
    buena = inicial.split("def esta_hecho(", 1)[0] + es[0] + "\n"
    control.write_text(buena, "utf-8")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 0 and "Todo bien." in salida and "FALLA" not in salida, "revisar.py lo acepta")
    codigo, salida = correr(carpeta, "revisar.py", "en")
    exigir(codigo == 0 and "All good." in salida and "FAIL" not in salida, "también en inglés")
    for idioma in ("es", "en"):
        probar_idioma(carpeta, idioma)

    print("\n== otras listas válidas")
    probar_listas(carpeta)

    print("\n== otras versiones correctas del control")
    lista.write_text(bloques(MD["es"], "text")[0], "utf-8")
    decidir(carpeta, "es", "F F N N E N")
    referencia = correr(carpeta, "correr.py")[1]
    for nombre, texto in correctas(inicial).items():
        control.write_text(texto, "utf-8")
        exigir(correr(carpeta, "revisar.py")[0] == 0 and correr(carpeta, "correr.py")[1] == referencia, nombre)

    print("\n== versiones con un error")
    for nombre, texto in incorrectas(buena).items():
        control.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)


def probar_idioma(carpeta, idioma):
    lista, fin = carpeta / "lista.txt", {"es": "decidiste lo mismo", "en": "decided the same"}[idioma]
    texto_lista, texto_salida, texto_mio = bloques(MD[idioma], "text")
    decidir(carpeta, idioma, "F F N N E N")
    codigo, salida = correr(carpeta, "correr.py", idioma, "referencia")
    exigir(codigo == 0 and texto_lista in salida and salida.strip().endswith(texto_salida) and fin in salida,
           f"{idioma}: la lista y la salida de referencia publicadas son estas")
    crudo = base64.b64decode((LAB / idioma / "referencia.b64").read_text("ascii")).decode("utf-8")
    exigir(crudo.partition("\n\n")[2].strip() == texto_lista, f"{idioma}: la lista guardada es la publicada")
    lista.write_text(texto_lista, "utf-8")
    codigo, salida = correr(carpeta, "correr.py", idioma)
    exigir(codigo == 0 and con_faltas(salida, idioma) == [1, 2, 3, 6], f"{idioma}: faltan cosas en el 1, el 2, el 3 y el 6")
    cuenta = {"es": "igual 2, cambió 2, no alcanzaba 2", "en": "same 2, changed 2, wasn't enough 2"}[idioma]
    exigir(cuenta in salida, f"{idioma}: la cuenta de decisiones de la solución")
    (carpeta / "mio.txt").write_text(texto_mio, "utf-8")
    codigo, salida = correr(carpeta, "correr.py", idioma, "mio.txt")
    exigir(codigo == 0 and salida.count(TODO[idioma]) == 2, f"{idioma}: los dos resúmenes con plantilla tienen todo")
    niega = {"es": "- No se sabe si F-04 y F-10 vienen de la misma dirección, 198.51.100.77.",
             "en": "- It isn’t known whether F-04 and F-10 come from the same address, 198.51.100.77."}[idioma]
    otro = "\n".join(niega if "F-04" in r else r for r in texto_mio.splitlines())
    (carpeta / "mio.txt").write_text(otro, "utf-8")
    exigir(correr(carpeta, "correr.py", idioma, "mio.txt")[1].count(TODO[idioma]) == 2, f"{idioma}: una frase que lo niega también pasa")
    lista.write_text("\n".join("# " + r if "F-04 F-10" in r else r for r in texto_lista.splitlines()), "utf-8")
    exigir(con_faltas(correr(carpeta, "correr.py", idioma)[1], idioma) == [1, 2, 3], f"{idioma}: sin ese renglón, el 6 da completo")
    decidir(carpeta, idioma, "F F N N E N", "E E E N E E".split())
    salida = correr(carpeta, "correr.py", idioma, "referencia")[1]
    exigir(fin not in salida and {"es": "caso 2 (no escalar)", "en": "case 2 (don't escalate)"}[idioma] in salida,
           f"{idioma}: avisa si con los eventos se decidió distinto")


def probar_listas(carpeta):
    lista = carpeta / "lista.txt"
    decidir(carpeta, "es", "N E E N E N")
    # Otra lista, con otros eventos, otros datos, mayúsculas, ausencias y renglones agregados después.
    lista.write_text("""caso 1
Hecho | a-09 | CORRECTO | entró
+relación | A-03, A-09 | eventos | la misma cuenta
caso 2
relacion | B-05 B-01 | contable | la misma cuenta
hecho | - | | ingresos desde afuera
caso 3
hecho | C-07 | sin datos | hueco
caso 4
relacion | D-04 D-05 | | lo bajó y se apartó
caso 5
hecho | E-07 | apoyo | lo usó
hecho | E-12 | completo | datos completos
caso 6
+relacion | F-04 F-10 | 198.51.100.77 | misma dirección
""", "utf-8")
    codigo, salida = correr(carpeta, "correr.py")
    exigir(codigo == 0 and con_faltas(salida, "es") == [1, 2, 3, 5, 6], "otra lista, con otros eventos y mayúsculas")
    exigir("a mano: ingresos desde afuera" in salida and salida.count("no estaba en tu lista de antes") == 2, "ausencias y agregados")
    exigir("igual 2, cambió 3, no alcanzaba 0" not in salida and "igual 3, cambió 3, no alcanzaba 0" in salida, "la cuenta con otras decisiones")
    for nombre, texto, aviso in (
            ("un id sin completar", "caso 1\nhecho | ? | correcto | entró", "revisá estos ids"),
            ("un id de otro caso", "caso 1\nhecho | B-01 | x | entró", "revisá estos ids"),
            ("una relación con un solo id", "caso 1\nrelacion | A-01 | x | y", "revisá estos ids"),
            ("un renglón sin barras", "caso 1\nhecho A-01", "no entiendo estos renglones")):
        lista.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "correr.py")
        exigir(codigo == 1 and aviso in salida, f"avisa: {nombre}")


def correctas(inicial):
    comienzo = inicial.split("def esta_hecho(", 1)[0]
    return {
        "con any y all": comienzo + '''def esta_hecho(id_evento, dato, frases):
    return any(nombra(f, id_evento) and nombra(f, dato) for f in frases)


def esta_relacion(ids, dato, frases):
    return any(all(nombra(f, i) for i in ids) and nombra(f, dato) for f in frases)
''',
        "contando los ids que aparecen": comienzo + '''def esta_hecho(id_evento, dato, frases):
    return esta_relacion([id_evento], dato, frases)


def esta_relacion(ids, dato, frases):
    for frase in frases:
        cuantos = 0
        for i in ids:
            if nombra(frase, i):
                cuantos += 1
        if cuantos == len(ids):
            if nombra(frase, dato):
                return True
    return False
''',
    }


def incorrectas(buena):
    hecho, relacion = buena.index("def esta_hecho("), buena.index("def esta_relacion(")
    en_todo = buena[:relacion] + '''def esta_relacion(ids, dato, frases):
    todo = " ".join(frases)
    return all(nombra(todo, i) for i in ids) and nombra(todo, dato)
'''
    return {
        "busca la relación en todo el resumen": en_todo,
        "busca el hecho en todo el resumen": buena[:hecho] + '''def esta_hecho(id_evento, dato, frases):
    todo = " ".join(frases)
    return nombra(todo, id_evento) and nombra(todo, dato)


''' + buena[relacion:],
        "el hecho no mira el dato": cambiar(buena, "nombra(frase, id_evento) and nombra(frase, dato)", "nombra(frase, id_evento)"),
        "la relación no mira el dato": cambiar(buena, "if juntos and nombra(frase, dato):", "if juntos:"),
        "alcanza con un solo evento": cambiar(buena, "    for frase in frases:\n        juntos = True\n        for id_evento in ids:\n            if not nombra(frase, id_evento):\n                juntos = False",
                                              "    for frase in frases:\n        juntos = False\n        for id_evento in ids:\n            if nombra(frase, id_evento):\n                juntos = True"),
        "mira solo los dos primeros eventos": cambiar(buena, "for id_evento in ids:", "for id_evento in ids[:2]:"),
        "mira solo la primera frase": buena.replace("    for frase in frases:", "    for frase in frases[:1]:"),
        "contesta después de la primera frase": cambiar(buena, "            return True\n    return False\n\n\n", "            return True\n        return False\n\n\n"),
        "siempre dice que está": buena.replace("return False", "return True"),
        "tiene un error de escritura": buena + "\n  x = \n",
    }


if __name__ == "__main__":
    principal()
