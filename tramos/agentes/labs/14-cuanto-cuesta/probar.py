"""Mantenimiento: corre los programas publicados en la clase y prueba check.sh con ellos.

El código y las salidas que publica solucion-practica.md, en los dos idiomas, tienen que
ser los de esta corrida. También rehace las cuentas en papel de la clase.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "14-cuanto-cuesta"
problemas = []
corridas = 0
SACAR = '        if not corrida["cumplida"]:\n            continue\n'


def bloques(nombre, lenguaje):
    texto = (clase / nombre).read_text("utf-8")
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", texto, re.M | re.S)


def exigir(bien, texto):
    if not bien:
        problemas.append(texto)
        print("MAL  ", texto)


def correr(carpeta, *partes):
    global corridas
    corridas += 1
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=60, env={"PYTHONIOENCODING": "utf-8", "PATH": "/usr/bin:/bin"})
    return r.stdout + r.stderr, r.returncode


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8", timeout=60)
    return r.stdout + r.stderr, r.returncode


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def fila(texto, nombre):
    """Los tres números de un renglón de tabla.py: chico, grande y escalonado."""
    return [float(n) for n in re.search(rf"^{nombre} +(\S+) +(\S+) +(\S+)$", texto, re.M).groups()]


def probar(sufijo, temporal):
    """Recorre la práctica con los bloques publicados. Devuelve el costos.py resuelto."""
    carpeta = temporal / f"costos{sufijo}"
    shutil.copytree(lab / "inicial", carpeta)
    solucion = f"solucion-practica{sufijo}.md"
    codigo, = bloques(solucion, "python")
    publicadas = bloques(solucion, "text")
    exigir(len(publicadas) == 4, f"{sufijo} cantidad de salidas publicadas")
    exigir("falta escribir costo_llamada" in correr(carpeta, "vueltas.py", "4")[0], f"{sufijo} avisa que falta escribir")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} el verificador rechaza lo que viene sin completar")

    (carpeta / "costos.py").write_text(codigo, "utf-8")
    exigir(correr(carpeta, "vueltas.py", "4")[0] == publicadas[0], f"{sufijo} cuatro vueltas")
    exigir(correr(carpeta, "vueltas.py", "8")[0] == publicadas[1], f"{sufijo} ocho vueltas")
    exigir(verificar(carpeta) == (publicadas[2], 0), f"{sufijo} la salida del verificador")
    exigir(correr(carpeta, "tabla.py")[0] == publicadas[3], f"{sufijo} la tabla")
    for mal in (["vueltas.py"], ["vueltas.py", "1"], ["vueltas.py", "x"], ["tabla.py", "x"]):
        salida, estado = correr(carpeta, *mal)
        exigir(estado != 0 and "Traceback" not in salida, f"{sufijo} {mal} explica cómo se usa")

    # Parte 5: los precios del minuto, y la tabla sin las que fallaron.
    for minuto, esperado in (("0", [73.1, 66, 50]), ("5", [123.1, 76, 65]), ("15", [223.1, 96, 95]), ("16", [233.1, 98, 98]),
                             ("17", [243.1, 100, 101]), ("20", [273.1, 106, 110])):
        exigir(fila(correr(carpeta, "tabla.py", minuto)[0], "por cumplida") == esperado, f"{sufijo} minuto a {minuto}")
    consigna = bloques_con_sangria(f"practica{sufijo}.md")
    exigir(SACAR.replace("        ", "", 1).replace("\n        ", "\n") == consigna, f"{sufijo} las dos líneas de la consigna")
    ciclo = "    for corrida in corridas:\n"
    (carpeta / "costos.py").write_text(reemplazar(codigo, ciclo, ciclo + SACAR), "utf-8")
    texto = correr(carpeta, "tabla.py")[0]
    exigir(fila(texto, "total") == [100.25, 653, 454.65] and fila(texto, "por cumplida") == [25.06, 72.56, 56.83],
           f"{sufijo} la tabla sin las que fallaron")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} el verificador nota que faltan las que fallaron")
    return codigo


def bloques_con_sangria(nombre):
    """El bloque de Python que va adentro de un paso numerado, sin su sangría."""
    texto = (clase / nombre).read_text("utf-8")
    bloque, = re.findall(r"^   ```python\n(.*?)^   ```$", texto, re.M | re.S)
    return "".join(linea[3:] for linea in bloque.splitlines(True))


def registros():
    """Cada corrida manda todo lo anterior y arranca de cero al cambiar de modelo."""
    datos = json.loads((lab / "inicial" / "registros.json").read_text("utf-8"))
    vistas = {(c["diseno"], c["tarea"]) for c in datos}
    exigir(len(datos) == 30 and vistas == {(d, t) for d in ("chico", "grande", "escalonado") for t in range(1, 11)}, "treinta corridas")
    for c in datos:
        por_modelo = {m: [x for x in c["llamadas"] if x[0] == m] for m in ("chico", "grande")}
        for m, lista in por_modelo.items():
            exigir([x[1:] for x in lista] == [[600 + 200 * n, 50] for n in range(len(lista))], f"{c['diseno']} {c['tarea']}: tamaños")
        exigir(c["llamadas"] == por_modelo["chico"] + por_modelo["grande"], f"{c['diseno']} {c['tarea']}: orden")
        tope = {"chico": 20, "grande": 20, "escalonado": 6}[c["diseno"]]
        exigir(len(por_modelo["chico"]) <= tope, f"{c['diseno']} {c['tarea']}: tope")
        if c["diseno"] == "escalonado":
            exigir(bool(por_modelo["grande"]) == (len(por_modelo["chico"]) == 6), f"escalonado {c['tarea']}: cuándo pasa al grande")


def cuentas(codigo):
    """Las cuentas en papel de la práctica, del error plantado y de las preguntas."""
    e = {}
    exec(codigo, e)
    llamada, corrida, resumir = e["costo_llamada"], e["costo_corrida"], e["resumir"]
    datos = json.loads((lab / "inicial" / "registros.json").read_text("utf-8"))
    precios = {"chico": {"entrada": 1, "salida": 5}, "grande": {"entrada": 10, "salida": 50}}

    def de(diseno):
        return [c for c in datos if c["diseno"] == diseno]

    def cerca(a, b):
        return abs(a - b) < 0.006

    gasto = {(c["diseno"], c["tarea"]): corrida(c, precios) for c in datos}
    exigir(cerca(gasto["escalonado", 2], 54.1) and cerca(gasto["grande", 2], 62.5), "la tarea 2")
    exigir(cerca(gasto["escalonado", 4], 70.6) and cerca(gasto["grande", 4], 62.5), "la tarea 4")
    exigir([t for t in range(1, 11) if gasto["escalonado", t] > gasto["grande", t]] == [4, 7, 9, 10], "dónde gasta más el escalonado")
    exigir(cerca(gasto["chico", 2], 55) and cerca(gasto["escalonado", 6], 6.25), "corridas sueltas")
    fallaron = [c for c in de("escalonado") if not c["cumplida"]]
    exigir(cerca(sum(corrida(c, precios) for c in fallaron), 95.35) and sum(c["minutos"] for c in fallaron) == 9, "tareas 6 y 10")
    malas = [c["minutos"] for c in de("chico") if not c["cumplida"]]
    exigir(len(malas) == 6 and sum(malas) == 32, "minutos de las que falló el chico")

    # Con las que fallaron hechas a mano, 10 minutos cada una.
    def a_mano(diseno, minuto):
        r = resumir(de(diseno), precios, minuto)
        return r["total"] + (10 - r["cumplidas"]) * 10 * minuto
    exigir(a_mano("grande", 10) == 874 and a_mano("escalonado", 10) == 840, "a mano, a 10")
    exigir(cerca(a_mano("grande", 12.125), a_mano("escalonado", 12.125)), "a mano, dónde empatan")

    # Error plantado, 5: la mitad de los minutos.
    def mitad(diseno, minuto):
        return resumir([dict(c, minutos=c["minutos"] / 2) for c in de(diseno)], precios, minuto)["por_cumplida"]
    exigir(cerca(mitad("grande", 32), mitad("escalonado", 32)) and mitad("grande", 33) < mitad("escalonado", 33), "la mitad de los minutos")

    # El taller de bicicletas.
    def taller(modelo, minutos, hechas, minuto):
        return (modelo + minutos * minuto) / hechas
    exigir((taller(360, 48, 24, 10), taller(840, 35, 35, 10), taller(360, 48, 32, 10)) == (35, 34, 26.25), "taller")
    exigir(taller(360, 48, 24, 9) == taller(840, 35, 35, 9) and taller(360, 48, 24, 5) < taller(840, 35, 35, 5), "taller, dónde cambia")

    # Primera lectura y pregunta abierta final.
    inmobiliaria = {"x": {"entrada": 5, "salida": 20}}
    exigir(cerca(sum(llamada(["x", n, 40], inmobiliaria) for n in (400, 600, 800)), 11.4), "inmobiliaria")
    vete = {"x": {"entrada": 2, "salida": 10}}
    larga = sum(llamada(["x", 1000 + 500 * n, 100], vete) for n in range(6))
    corta = sum(llamada(["x", 1500, 100], vete) for _ in range(9))
    exigir(cerca(larga, 33) and cerca(corta, 36), "veterinaria, una tarea")
    por_larga = (20 * larga + 100) / 18
    exigir((20 * corta + 100) / 20 < por_larga < (20 * corta + 100) / 19, "veterinaria, cuántas hacen falta")


ACEPTA = {
    "en una línea y con claves de más": '''
from fractions import Fraction
def costo_llamada(llamada, precios):
    p = precios[llamada[0]]
    return Fraction(p["entrada"] * llamada[1] + p["salida"] * llamada[2], 1000)
def costo_corrida(c, precios):
    return sum(costo_llamada(x, precios) for x in c["llamadas"])
def resumir(corridas, precios, minuto):
    r = {"modelo": sum(costo_corrida(c, precios) for c in corridas), "minutos": sum(c["minutos"] for c in corridas),
         "cumplidas": sum(c["cumplida"] for c in corridas), "corridas": len(corridas)}
    r["total"] = float(r["modelo"]) + r["minutos"] * minuto
    r["por_cumplida"] = None if r["cumplidas"] == 0 else r["total"] / r["cumplidas"]
    return r
''',
    "redondea a dos decimales": ("    return {\n", "    modelo, total = round(modelo, 2), round(total, 2)\n    return {\n"),
    "suma los minutos ya con su precio": ("    total = modelo + minutos * minuto\n",
                                          '    total = modelo + sum(c["minutos"] * minuto for c in corridas)\n'),
    "decimales exactos": ("    return (entrada * precio[\"entrada\"] + salida * precio[\"salida\"]) / 1000\n",
                          "    from decimal import Decimal\n    return float(Decimal(entrada * precio[\"entrada\"] + salida * precio[\"salida\"]) / 1000)\n"),
}

RECHAZA = {
    "no divide por mil": (") / 1000", ")"),
    "olvida la salida": (' + salida * precio["salida"]', ""),
    "cobra la salida como entrada": ('salida * precio["salida"]', 'salida * precio["entrada"]'),
    "usa siempre los precios de la clase": ("    precio = precios[modelo]\n", '    precio = {"entrada": 1, "salida": 5}\n'),
    "suma solo la última llamada": ('for llamada in corrida["llamadas"])', 'for llamada in corrida["llamadas"][-1:])'),
    "cobra todas como la primera": ('costo_llamada(llamada, precios) for llamada in corrida["llamadas"]',
                                    'costo_llamada(corrida["llamadas"][0], precios) for llamada in corrida["llamadas"]'),
    "se saltea las que fallaron": ("    for corrida in corridas:\n", "    for corrida in corridas:\n" + SACAR),
    "no suma los minutos de las que fallaron": ('        minutos += corrida["minutos"]\n', '        minutos += corrida["minutos"] * corrida["cumplida"]\n'),
    "cuenta todas como cumplidas": ('        if corrida["cumplida"]:\n', "        if True:\n"),
    "olvida la revisión": ("total = modelo + minutos * minuto", "total = modelo"),
    "usa un minuto fijo": ("minutos * minuto", "minutos * 4"),
    "suma los minutos sin su precio": ("minutos * minuto", "minutos"),
    "divide por las corridas": ("total / cumplidas if", "total / len(corridas) if"),
    "divide solo el modelo": ("total / cumplidas if", "modelo / cumplidas if"),
    "sin cumplidas da cero": ("else None", "else 0"),
    "sin cumplidas se corta": (" if cumplidas else None", ""),
    "olvida una clave": ('        "cumplidas": cumplidas,\n', ""),
    "no devuelve nada": ("    return {\n", "    resultado = {\n"),
    "vacía la lista de corridas": ("    total = modelo", "    corridas.clear()\n    total = modelo"),
}


def principal():
    with tempfile.TemporaryDirectory() as temporal:
        temporal = Path(temporal)
        completo = probar("", temporal)
        exigir(probar(".en", temporal) == completo, "el código publicado en inglés tiene que ser el mismo")
        registros()
        cuentas(completo)
        carpeta = temporal / "variantes"
        shutil.copytree(lab / "inicial", carpeta)
        for nombre, cambio in ACEPTA.items():
            texto = cambio if isinstance(cambio, str) else reemplazar(completo, *cambio)
            (carpeta / "costos.py").write_text(texto, "utf-8")
            texto, estado = verificar(carpeta)
            exigir(estado == 0, f"tiene que aceptar: {nombre}\n{texto}")
        for nombre, cambio in RECHAZA.items():
            (carpeta / "costos.py").write_text(reemplazar(completo, *cambio), "utf-8")
            texto, estado = verificar(carpeta)
            exigir(estado != 0 and "FALLA" in texto, f"tiene que rechazar: {nombre}\n{texto}")
        (carpeta / "costos.py").write_text("def costo_llamada(:\n", "utf-8")
        exigir("no se puede cargar" in verificar(carpeta)[0], "tiene que avisar que el archivo está mal escrito")
        (carpeta / "costos.py").unlink()
        exigir("No encuentro costos.py" in verificar(carpeta)[0], "tiene que avisar que falta el archivo")
    if problemas:
        raise SystemExit(f"{len(problemas)} problemas")
    print(f"Todo bien: {corridas} corridas en dos idiomas, {len(ACEPTA)} versiones aceptadas y {len(RECHAZA)} rechazadas.")


principal()
