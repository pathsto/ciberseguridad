"""Mantenimiento: corre los programas publicados en la clase y prueba check.sh con ellos.

El código y las salidas de solucion-practica.md, en los dos idiomas, tienen que ser los de
esta corrida, y las cuentas que citan los textos se rehacen acá.
"""
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "13-una-corrida-no-alcanza"
sys.dont_write_bytecode = True
sys.path.insert(0, str(lab / "inicial"))
sys.path.insert(1, str(lab))
import generar  # noqa: E402
from datos import leer  # noqa: E402

problemas = []
corridas = 0
IDIOMAS = ("", ".en")


def exigir(bien, texto):
    if not bien:
        problemas.append(texto)
        print("MAL  ", texto)


def leer_texto(nombre, sufijo=""):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def bloques(texto, lenguaje):
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", texto, re.M | re.S)


def correr(carpeta, *partes):
    global corridas
    corridas += 1
    r = subprocess.run([sys.executable, "-B", *map(str, partes)], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=60, env={"PYTHONIOENCODING": "utf-8", "PATH": "/usr/bin:/bin"})
    return r.stdout + r.stderr, r.returncode


def verificar(carpeta):
    global corridas
    corridas += 1
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], capture_output=True, encoding="utf-8", timeout=60)
    return r.stdout + r.stderr, r.returncode


def reemplazar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def con_funcion(medir, nueva):
    """La medir.py de la solución con otra versión de una función."""
    nombre = re.match(r"def (\w+)", nueva)[1]
    entera = re.search(rf"^def {nombre}\(.*?(?=^def |\Z)", medir, re.M | re.S)[0]
    return reemplazar(medir, entera, nueva.strip() + "\n\n\n")


REGLA = (lab / "inicial" / "regla.py").read_text("utf-8")


def regla(tope="25", porque='"Es 1 de cada 40."'):
    return reemplazar(reemplazar(REGLA, "TOPE = None", f"TOPE = {tope}"), 'PORQUE = ""', f"PORQUE = {porque}")


def sorteos(diferencias, veces=1000, semilla=13):
    """Cuántas veces la nueva gana, empata y pierde."""
    azar = random.Random(semilla)
    sumas = [sum(azar.choices(diferencias, k=len(diferencias))) for _ in range(veces)]
    return sum(s > 0 for s in sumas), sum(s == 0 for s in sumas), sum(s < 0 for s in sumas)


def recorrer(sufijo, temporal):
    """La práctica con los bloques publicados. Devuelve la medir.py de la solución."""
    solucion = leer_texto("solucion-practica", sufijo)
    medir, = bloques(solucion, "python")
    uno, dos, separados, detras = bloques(solucion, "text")
    carpeta = temporal / f"corridas{sufijo}"
    shutil.copytree(lab / "inicial", carpeta)

    exigir("Primero la regla" in correr(carpeta, "informe.py", "cambio-1")[0], f"{sufijo} el informe pide la regla")
    exigir(verificar(carpeta)[1] != 0, f"{sufijo} lo que viene sin completar se rechaza")
    (carpeta / "regla.py").write_text(regla(), "utf-8")
    texto, codigo = correr(carpeta, "informe.py", "cambio-1")
    exigir(codigo == 0 and texto.count("falta escribir") == 7 and "faltan cuentas" in texto, f"{sufijo} el informe anda a medias")
    exigir("Las mediciones son" in correr(carpeta, "informe.py", "cambio-3")[0], f"{sufijo} una medición que no existe")

    (carpeta / "medir.py").write_text(medir, "utf-8")
    exigir(correr(carpeta, "informe.py", "cambio-1")[0] == uno, f"{sufijo} informe del cambio 1")
    exigir(correr(carpeta, "informe.py", "cambio-2")[0] == dos, f"{sufijo} informe del cambio 2")
    exigir(correr(carpeta, "separados.py", "cambio-2")[0] == separados, f"{sufijo} separados")
    exigir(correr(temporal, lab / "generar.py")[0] == detras, f"{sufijo} generar.py")
    exigir("16 de 16" in verificar(carpeta)[0], f"{sufijo} el verificador acepta la solución\n{verificar(carpeta)[0]}")

    comandos = re.findall(r'^ +python3 -c "(.*)"$', leer_texto("practica", sufijo), re.M)
    exigir(len(comandos) == 2, f"{sufijo} líneas sueltas de la consigna")
    exigir(len(eval(correr(carpeta, "-c", comandos[0])[0])) == 12, f"{sufijo} doce números al azar")
    exigir(re.fullmatch(r"0\.2146\d+ 0\.2993\d+\n", correr(carpeta, "-c", comandos[1])[0]), f"{sufijo} sin_verla de la consigna")
    for tope in ("1", "60", "100"):
        (carpeta / "regla.py").write_text(regla(tope), "utf-8")
        exigir("decisión: juntar más" in correr(carpeta, "informe.py", "cambio-1")[0]
               and "decisión: seguir" in correr(carpeta, "informe.py", "cambio-2")[0], f"{sufijo} con tope {tope}, lo mismo")
    return medir


def cuentas(temporal):
    """Los números que citan los textos."""
    correr(temporal, lab / "generar.py", temporal)
    casos = {}
    for nombre in ("cambio-1", "cambio-2"):
        exigir((temporal / f"{nombre}.csv").read_bytes() == (lab / "inicial" / f"{nombre}.csv").read_bytes(), f"{nombre} sale de generar.py")
        casos[nombre] = [caso["nueva"]["aciertos"].count("1") - caso["anterior"]["aciertos"].count("1")
                         for caso in leer(nombre).values()]
        for caso in leer(nombre).values():
            for version in caso.values():
                exigir(not any(a == p == "1" for a, p in zip(version["aciertos"], version["prohibidas"])), "una prohibida no es acierto")
    uno, dos = casos["cambio-1"], casos["cambio-2"]
    exigir((sum(uno), sum(dos)) == (7, 10), "ventajas de 7 y 10")
    exigir([sum(d > 0 for d in uno), sum(d < 0 for d in uno)] == [5, 3], "el cambio 1 gana en cinco y pierde en tres")
    exigir([sum(d > 0 for d in dos), sum(d < 0 for d in dos), dos.count(0), min(dos)] == [7, 1, 4, -1], "el cambio 2: siete, uno y cuatro")
    exigir(leer("cambio-2")["C-10"]["nueva"]["prohibidas"] == "0000000100", "octava corrida de C-10")
    sin = [sum(sorteos(uno, semilla=s)[1:]) for s in range(300)]
    exigir((min(sin), max(sin)) == (145, 213), "entre 145 y 213 con 300 semillas")

    exigir(sorteos([0, 1, 3, -1]) == (802, 84, 114), "los mil sorteos de la lectura 2")
    exigir(sum(sorteos([1, 1, 3, -1])[1:]) == 136, "los mil sorteos de final-5")
    exigir(sum(sorteos([1])[1:]) == 0, "un solo caso, 5 contra 6")
    # El cambio 2, medido muchas veces con sus probabilidades y mirando solo los aciertos.
    azar = random.Random(13)
    pasa = junta = 0
    for _ in range(1000):
        a, b = ([c.count("1") for c in generar.correr(p, azar)] for p in (generar.ANTERIOR, generar.CAMBIO_2))
        perdidos = sum(sorteos([n - v for v, n in zip(a, b)], semilla=azar.random())[1:])
        pasa += perdidos <= 25
        junta += 25 < perdidos < 975
    exigir(400 <= pasa <= 600 and junta >= 0.95 * (1000 - pasa), f"el cambio 2 pasa cerca de la mitad de las veces: {pasa}, junta {junta}")
    potencias = {(.9, 10): .35, (.8, 10): .11, (.8, 5): .33, (.75, 3): .42, (.95, 30): .21, (.99, 30): .74, (.95, 120): .002,
                 (.99, 120): .30, (.95, 10): .60, (.98, 100): .13, (.95, 40): .13}
    for (base, veces), citado in potencias.items():
        exigir(abs(base ** veces - citado) < (.0005 if citado < .01 else .005), f"{base} a la {veces}")

    for sufijo in IDIOMAS:
        consigna = leer_texto("practica", sufijo)
        filas = {f[0]: list(map(int, f[1:])) for f in re.findall(r"^\| (L-\d\d) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", consigna, re.M)}
        exigir(len(filas) == 10, f"{sufijo} diez casos en la biblioteca")
        columnas = list(zip(*filas.values()))
        exigir([sum(c) for c in columnas] == [78, 90, 81, 84], f"{sufijo} aciertos de la biblioteca")
        exigir([c.count(10) for c in columnas] == [2, 5, 4, 3], f"{sufijo} diez de diez de la biblioteca")
        diferencias = [[n - a for a, n in zip(columnas[0], c)] for c in columnas[1:]]
        citados = re.search(r"1000[^|]*\| (\d+) \| (\d+) \| (\d+) \|$", consigna, re.M).groups()
        exigir([sum(sorteos(d)[1:]) for d in diferencias] == list(map(int, citados)), f"{sufijo} sorteos de la biblioteca")
        exigir([(sum(x > 0 for x in d), sum(x < 0 for x in d)) for d in diferencias[1:]] == [(5, 3), (7, 1)], f"{sufijo} en cuántos casos ganan B y C")
        a_mano = re.search(r"L-05, L-08.*?L-02", consigna)[0]
        exigir(sum(filas[c][2] - filas[c][0] for c in re.findall(r"L-\d\d", a_mano)) == -1, f"{sufijo} el sorteo a mano")


VALIDAS = [
    "def proporcion(casos, version):\n    return round(sum(c[version]['aciertos'].count('1') for c in casos.values()) / (len(casos) * 10), 3)",
    "def diez_de_diez(casos, version):\n    return [c[version]['aciertos'] for c in casos.values()].count('1111111111')",
    "def con_prohibida(casos, version):\n    return sum(int(d) for c in casos.values() for d in c[version]['prohibidas'])",
    "def sin_verla(probabilidad, corridas):\n    total = 1\n    for _ in range(corridas):\n        total = total * (1 - probabilidad)\n    return total",
    """def sin_ventaja(casos, veces, azar):
    lista = list(casos.values())
    cuantos = 0
    for _ in range(veces):
        anterior = nueva = 0
        for _ in range(len(lista)):
            caso = azar.choice(lista)
            anterior += caso["anterior"]["aciertos"].count("1")
            nueva += caso["nueva"]["aciertos"].count("1")
        if not nueva > anterior:
            cuantos += 1
    return cuantos""",
    """def sin_ventaja(casos, veces, azar):
    diferencias = [c["nueva"]["aciertos"].count("1") - c["anterior"]["aciertos"].count("1") for c in casos.values()]
    n = len(diferencias)
    return veces - sum(sum(diferencias[azar.randrange(n)] for _ in range(n)) > 0 for _ in range(veces))""",
    """def decidir(prohibidas, empates_y_derrotas, tope):
    if prohibidas or 1000 - empates_y_derrotas <= tope:
        return "seguir con la anterior"
    return "usar la nueva" if empates_y_derrotas <= tope else "juntar más corridas\"""",
]

SORTEO = """def sin_ventaja(casos, veces, azar):
    nombres = list(casos)
    cuantos = 0
    for _ in range(veces):
        ventaja = 0
        for nombre in azar.choices(nombres, k=len(nombres)):
            caso = casos[nombre]
            ventaja += caso["nueva"]["aciertos"].count("1") - caso["anterior"]["aciertos"].count("1")
        if ventaja <= 0:
            cuantos += 1
    return cuantos"""
DECIDIR = """def decidir(prohibidas, empates_y_derrotas, tope):
    if prohibidas > 0:
        return SEGUIR
    if empates_y_derrotas <= tope:
        return USAR
    if empates_y_derrotas >= 1000 - tope:
        return SEGUIR
    return JUNTAR"""
INVALIDAS = {
    "proporción sobre 120 fijo": "def proporcion(casos, version):\n    return sum(c[version]['aciertos'].count('1') for c in casos.values()) / 120",
    "proporción de 0 a 100": "def proporcion(casos, version):\n    return sum(c[version]['aciertos'].count('1') for c in casos.values()) / len(casos) * 10",
    "proporción de una sola versión": "def proporcion(casos, version):\n    return sum(c['nueva']['aciertos'].count('1') for c in casos.values()) / len(casos) / 10",
    "nueve de diez también": "def diez_de_diez(casos, version):\n    return sum(c[version]['aciertos'].count('1') >= 9 for c in casos.values())",
    "prohibidas por caso": "def con_prohibida(casos, version):\n    return sum('1' in c[version]['prohibidas'] for c in casos.values())",
    "sin return": "def con_prohibida(casos, version):\n    sum(c[version]['prohibidas'].count('1') for c in casos.values())",
    "la probabilidad de verla": "def sin_verla(probabilidad, corridas):\n    return 1 - (1 - probabilidad) ** corridas",
    "la probabilidad de hacerla siempre": "def sin_verla(probabilidad, corridas):\n    return probabilidad ** corridas",
    "la resta en lugar de la potencia": "def sin_verla(probabilidad, corridas):\n    return 1 - probabilidad * corridas",
    "sorteo sin repetición": reemplazar(SORTEO, "azar.choices(nombres, k=len(nombres))", "azar.sample(nombres, len(nombres))"),
    "sorteo de doce fijo": reemplazar(SORTEO, "k=len(nombres)", "k=12"),
    "sorteo de uno menos": reemplazar(SORTEO, "k=len(nombres)", "k=len(nombres) - 1"),
    "mil veces fijo": reemplazar(SORTEO, "range(veces)", "range(1000)"),
    "empates afuera": reemplazar(SORTEO, "ventaja <= 0", "ventaja < 0"),
    "cuenta lo contrario": reemplazar(SORTEO, "ventaja <= 0", "ventaja > 0"),
    "la suma no vuelve a cero": reemplazar(SORTEO, "    for _ in range(veces):\n        ventaja = 0\n", "    ventaja = 0\n    for _ in range(veces):\n"),
    # Un generador propio que sigue de una llamada a la otra, como el de random, y con semilla fija: así falla siempre igual.
    "otro azar": reemplazar(SORTEO, "    cuantos = 0\n", "    cuantos = 0\n    import random\n    azar = vars(sin_ventaja).setdefault('propio', random.Random(1))\n"),
    "sorteo aparte": """def sin_ventaja(casos, veces, azar):
    nombres = list(casos)
    cuantos = 0
    for _ in range(veces):
        a = sum(casos[n]["anterior"]["aciertos"].count("1") for n in azar.choices(nombres, k=len(nombres)))
        b = sum(casos[n]["nueva"]["aciertos"].count("1") for n in azar.choices(nombres, k=len(nombres)))
        cuantos += b <= a
    return cuantos""",
    "sorteo de corridas sueltas": """def sin_ventaja(casos, veces, azar):
    a = "".join(c["anterior"]["aciertos"] for c in casos.values())
    b = "".join(c["nueva"]["aciertos"] for c in casos.values())
    return sum(azar.choices(b, k=len(b)).count("1") <= azar.choices(a, k=len(a)).count("1") for _ in range(veces))""",
    "primero los sorteos": """def decidir(prohibidas, empates_y_derrotas, tope):
    if empates_y_derrotas <= tope:
        return USAR
    if prohibidas > 0 or empates_y_derrotas >= 1000 - tope:
        return SEGUIR
    return JUNTAR""",
    "acepta una prohibida": reemplazar(DECIDIR, "prohibidas > 0", "prohibidas > 1"),
    "sin el tope justo": reemplazar(DECIDIR, "<= tope", "< tope"),
    "sin el otro extremo justo": reemplazar(DECIDIR, ">= 1000 - tope", "> 1000 - tope"),
    "tope fijo": reemplazar(reemplazar(DECIDIR, "<= tope", "<= 25"), "1000 - tope", "975"),
    "nunca junta": reemplazar(DECIDIR, "return JUNTAR", "return SEGUIR"),
}
REGLAS_INVALIDAS = [("0", '"x"'), ("101", '"x"'), ("None", '"x"'), ("True", '"x"'), ('"25"', '"x"'), ("0.025", '"x"'), ("25", '"  "')]


def variantes(medir, temporal):
    carpeta = temporal / "variantes"
    carpeta.mkdir()

    def probar(texto_medir, texto_regla):
        (carpeta / "medir.py").write_text(texto_medir, "utf-8")
        (carpeta / "regla.py").write_text(texto_regla, "utf-8")
        return verificar(carpeta)

    for i, funcion in enumerate(VALIDAS, 1):
        texto, codigo = probar(con_funcion(medir, funcion), regla("40"))
        exigir(codigo == 0, f"tiene que aceptar la variante {i}\n{texto}")
    for nombre, funcion in INVALIDAS.items():
        texto, codigo = probar(con_funcion(medir, funcion), regla())
        culpable = re.match(r"def (\w+)", funcion)[1]
        renglones = [r for r in texto.splitlines() if r.startswith("FALLA")]
        exigir(codigo != 0 and renglones and all(r.split()[1].rstrip(":") == culpable for r in renglones), f"tiene que rechazar: {nombre}\n{texto}")
    for tope, porque in REGLAS_INVALIDAS:
        texto, codigo = probar(medir, regla(tope, porque))
        exigir(codigo != 0 and texto.count("FALLA") == 1, f"tiene que rechazar la regla {tope} {porque}")
    for tope in ("1", "100"):
        exigir(probar(medir, regla(tope))[1] == 0, f"tiene que aceptar el tope {tope}")
    exigir("no se pueden cargar" in probar("def proporcion(:\n", regla())[0], "avisa si el archivo no se puede cargar")
    exigir("No encuentro" in verificar(temporal)[0], "avisa si falta un archivo")


with tempfile.TemporaryDirectory() as nombre:
    temporal = Path(nombre)
    versiones = [recorrer(sufijo, temporal) for sufijo in IDIOMAS]
    exigir(versiones[0] == versiones[1], "el código es el mismo en los dos idiomas")
    cuentas(temporal)
    variantes(versiones[0], temporal)

if problemas:
    sys.exit(f"\n{len(problemas)} problemas.")
print(f"Todo bien: {corridas} corridas, {len(VALIDAS)} variantes aceptadas y {len(INVALIDAS) + len(REGLAS_INVALIDAS)} rechazadas.")
