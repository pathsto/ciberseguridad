"""Mantenimiento: lo llama probar.sh. Hace la práctica con las respuestas publicadas."""
import contextlib
import io
import json
import platform
import re
import subprocess
import sys
from itertools import product
from pathlib import Path

LAB, CLASE = Path(sys.argv[1]), Path(sys.argv[2])
TRABAJO = LAB / "trabajo"
sys.path.insert(0, str(LAB))
import apoyo
import revisar
import ver

IDIOMAS = [s for s in ("", ".en") if (CLASE / f"solucion-practica{s}.md").exists()]
ALERTAS = apoyo.leer()


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def correr(*orden):
    r = subprocess.run(orden, cwd=LAB, encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


def mirar(funcion, *args):
    papel = io.StringIO()
    with contextlib.redirect_stdout(papel):
        try:
            codigo = funcion(*args)
        except SystemExit as fin:
            print(fin.code)
            codigo = 1
    return codigo, papel.getvalue()


def check(que, bien, texto, motivo):
    codigo, salida = mirar(revisar.main, que)
    if (codigo == 0) != bien or texto not in salida:
        falla(f"check.sh {que}, {motivo}: se esperaba {'bien' if bien else 'mal'} y «{texto}»\n{salida}")


def leer(nombre, idioma):
    return (CLASE / f"{nombre}{idioma}.md").read_text(encoding="utf-8")


def bloques(texto, lenguaje):
    """Los bloques de código, sin la sangría que tienen adentro de una lista."""
    halla = re.findall(rf"^( *)```{lenguaje}\n(.*?)^\1```", texto, re.S | re.M)
    return ["".join(r[len(s):] for r in b.splitlines(True)) for s, b in halla]


def el_bloque(nombre, idioma, lenguaje, contiene):
    halla = [b for b in bloques(leer(nombre, idioma), lenguaje) if contiene in b]
    if len(halla) != 1:
        falla(f"{nombre}{idioma}.md: hay {len(halla)} bloques {lenguaje} con «{contiene}»")
    return halla[0]


def publicado(contiene, *orden):
    """El bloque publicado son renglones seguidos de la salida, en los dos idiomas."""
    salida = mirar(ver.main, *orden)[1]
    for idioma in IDIOMAS:
        if el_bloque("solucion-practica", idioma, "text", contiene) not in salida:
            falla(f"solucion-practica{idioma}.md no publica lo que sale de ver.py {' '.join(orden)}:\n{salida}")


print(platform.platform(), "Python", platform.python_version())

print("== los datos")
equipos = {e["equipo"]: e for e in apoyo.leer("equipos.csv")}
calendario = {k["id"]: k for k in apoyo.leer("calendario.csv")}
if len(ALERTAS) != 60 or [a["id"] for a in ALERTAS] != [f"A{n:02d}" for n in range(1, 61)]:
    falla("no son 60 alertas numeradas")
for a in ALERTAS:
    if a["importancia"] != equipos.get(a["equipo"], {"importancia": ""})["importancia"]:
        falla(f"{a['id']}: la importancia no es la del inventario")
    if any(a[f] and a[f] not in apoyo.ESCALA[f] for f in apoyo.FACTORES) or a["gravedad"] not in apoyo.GRAVEDAD:
        falla(f"{a['id']}: hay un valor fuera de la escala")
    k = calendario.get(a["previsto"])
    if a["previsto"] and not (k["desde"] <= a["hora"] <= k["hasta"] and (k["quien"], k["equipo"]) == (a["identidad"], a["equipo"])):
        falla(f"{a['id']}: el calendario no la explica")

print("== sin completar")
if correr("bash", "check.sh")[0] == 0 or correr("bash", "preparar.sh")[0] or correr("bash", "preparar.sh")[0] == 0:
    falla("sin trabajo/, o al preparar dos veces")
if correr("bash", "check.sh", "nada")[0] == 0:
    falla("check.sh acepta cualquier cosa")
check("mano", False, "a A01 le falta el caso", "sin completar")
check("casos", False, "queda un hueco ____ en «agrupar»", "sin completar")
check("cola", False, "queda un hueco ____ en «agrupar»", "sin completar")

print("== parte 2: a mano")
MANO = el_bloque("solucion-practica", "", "text", "alerta,caso")
for idioma in IDIOMAS:
    if el_bloque("solucion-practica", idioma, "text", "alerta,caso") != MANO:
        falla("los casos a mano cambian con el idioma")
mano = TRABAJO / "mano.csv"
filas = MANO.splitlines()
for bien, motivo, texto, dice in (
        (True, "la solución", MANO, "están en 8 casos"),
        (True, "con punto y coma, BOM y Windows", "\ufeff" + MANO.replace(",", ";").replace("\n", "\r\n"), "en 8 casos"),
        (True, "en otro orden, en minúscula y con coma final", "\n".join(f.lower() + "," for f in reversed(filas[1:])), "en 8 casos"),
        (True, "con otros nombres", MANO.replace("mostrador", "1").replace("copias", "2"), "en 8 casos"),
        (False, "sin identidad, juntas", MANO.replace("sin-identidad-2", "sin-identidad-1"), "A10: en su caso hay"),
        (False, "por dirección", MANO.replace("mostrador", "irene-servidor"), "A02: en su caso hay"),
        (False, "30 justos separadas", MANO.replace("A15,copias", "A15,otro"), "A15: le falta"),
        (False, "31 juntas", MANO.replace("rocio-pendrive", "rocio-ingreso"), "A14: en su caso hay"),
        (False, "todas en un caso", re.sub(r",[^\n]+", ",x", MANO), "A01: en su caso hay"),
        (False, "cada una sola", re.sub(r"(A\d\d),.*", r"\1,\1", MANO), "A01: le falta"),
        (False, "en dos casos", MANO + "A01,otro\n", "está dos veces"),
        (False, "en dos casos, en un renglón", MANO.replace("A01,irene-servidor", "A01,irene-servidor,otro"), "va en un solo caso"),
        (False, "falta una", "\n".join(filas[:-1]), "no está A15"),
        (False, "una de más", MANO + "A16,otro\n", "A16 no es una de")):
    mano.write_text(texto, encoding="utf-8")
    check("mano", bien, dice, motivo)
mano.write_text(MANO, encoding="utf-8")

print("== parte 3: por dirección")
publicado("10.4.1.57", "ip")

print("== parte 4: agrupar")
programa = TRABAJO / "cola.py"
INICIAL = programa.read_text(encoding="utf-8")


def completar(idioma):
    """Los renglones publicados reemplazan a los que tienen el mismo número de hueco."""
    texto = "".join(bloques(leer("solucion-practica", idioma), "python"))
    listo = []
    for renglon in INICIAL.splitlines(True):
        hueco = re.search(r"# (hueco \d)", renglon)
        if hueco or renglon.startswith("PESOS = "):
            marca = hueco.group(1) if hueco else "PESOS = "
            nuevos = [r for r in texto.splitlines(True) if marca in r]
            if len(nuevos) != 1:
                falla(f"la solución{idioma} publica {len(nuevos)} renglones con «{marca}»")
            renglon = nuevos[0]
        listo.append(renglon)
    return "".join(listo)


LISTO = completar("")
for idioma in IDIOMAS:
    if completar(idioma) != LISTO:
        falla("el programa cambia con el idioma")
IDENTIDAD, PLAZO = 'a["identidad"] != ""', "minutos(caso[-1], a) <= PLAZO"
solo_agrupar = INICIAL.replace("____  # hueco 1", IDENTIDAD + "  # hueco 1").replace("____  # hueco 2", PLAZO + "  # hueco 2")
variantes = (
    (True, "solo los huecos 1 y 2", solo_agrupar, "60 alertas en 20 casos"),
    (True, "identidad como verdadero", LISTO.replace(IDENTIDAD, 'a["identidad"]'), "20 casos"),
    (True, "el plazo escrito", LISTO.replace(PLAZO, "0 <= minutos(caso[-1], a) <= 30"), "20 casos"),
    (False, "sin mirar la identidad", LISTO.replace(IDENTIDAD, "True"), "«dos alertas sin identidad»"),
    (False, "menor estricto", LISTO.replace(PLAZO, PLAZO.replace("<=", "<")), "«30 minutos justos»"),
    (False, "desde la primera", LISTO.replace("caso[-1], a", "caso[0], a"), "«tres seguidas"),
    (False, "al revés", LISTO.replace("caso[-1], a", "a, caso[-1]"), "«30 minutos y un segundo»"),
    (False, "sin plazo", LISTO.replace(PLAZO, "True"), "«30 minutos y un segundo»"),
    (False, "por identidad sola", LISTO.replace('clave_caso = (a["identidad"], a["equipo"])', 'clave_caso = a["identidad"]'), "«la misma identidad en dos equipos»"),
    (False, "por dirección", LISTO.replace('clave_caso = (a["identidad"], a["equipo"])', 'clave_caso = a["origen"]'), "«dos identidades mezcladas"),
    (False, "sin ordenar", LISTO.replace('sorted(alertas, key=lambda a: (a["hora"], a["id"]))', "alertas"), "en otro orden salen otros casos"),
    (False, "una columna mal escrita", LISTO.replace(IDENTIDAD, 'a["identdad"]'), "KeyError"),
    (False, "mal escrito", LISTO.replace(PLAZO, "minutos(caso[-1], a <= PLAZO"), "Python no la entiende"),
)
for bien, motivo, texto, dice in variantes:
    if motivo != "solo los huecos 1 y 2" and texto == LISTO:
        falla(f"la variante «{motivo}» no cambió nada")
    programa.write_text(texto, encoding="utf-8")
    check("casos", bien, dice, motivo)

print("== parte 5: la cola")
PESOS = 'PESOS = {"importancia": 3, "evidencia": 2, "espera": 2}'
FALTA, VACIO = "return 3  # hueco 3", 'caso[factor] == ""]'
SUMA = "sum(PESOS[f] * puntos(f, caso) for f in PESOS)"
CLAVE = 'return (caso["previsto"], -puntaje(caso), caso["desde"], caso["id"])'
BIEN = "Casos con un dato que falta: A38, A10, A11"


def pesos(*tres):
    return LISTO.replace(PESOS, 'PESOS = {"importancia": %s, "evidencia": %s, "espera": %s}' % tres)


variantes = (
    (True, "la solución", LISTO, BIEN),
    (True, "un dato que falta en el medio", LISTO.replace(FALTA, FALTA.replace("3", "2", 1)), "Bien: el mismo orden"),
    (True, "un dato que falta, 1.5", LISTO.replace(FALTA, FALTA.replace("3", "1.5", 1)), "Bien: el mismo orden"),
    (True, "un dato que falta, 5", LISTO.replace(FALTA, FALTA.replace("3", "5", 1)), "Bien: el mismo orden"),
    (True, "desempate solo por id", LISTO.replace('caso["desde"], caso["id"])', 'caso["id"])'), "Bien: el mismo orden"),
    (True, "todos los pesos iguales", pesos(1, 1, 1), "Bien: el mismo orden"),
    (True, "pesos con decimales", pesos(1.5, 0.5, 4), "Bien: el mismo orden"),
    (True, "un producto en vez de una suma", LISTO.replace(SUMA, 'puntos("importancia", caso) * puntos("evidencia", caso) * puntos("espera", caso)'), "Bien: el mismo orden"),
    (True, "factor por factor", LISTO.replace("-puntaje(caso), ", '-puntos("espera", caso), -puntos("importancia", caso), -puntos("evidencia", caso), '), "Bien: el mismo orden"),
    (True, "not en vez de vacío", LISTO.replace(VACIO, "not caso[factor]]").replace("if caso[factor] not", "if not"), "Bien: el mismo orden"),
    (False, "sin pesos", pesos(0, 0, 0), "un número mayor que cero"),
    (False, "un peso negativo", pesos(3, -1, 2), "un número mayor que cero"),
    (False, "falta como bajo", LISTO.replace(FALTA, FALTA.replace("3", "1", 1)), "Que falte no quiere decir que sea poco"),
    (False, "falta como cero", LISTO.replace(FALTA, FALTA.replace("3", "0", 1)), "un caso baja más que con"),
    (False, "no se ve lo que falta", LISTO.replace(VACIO, "False]"), "tiene que decir que falta"),
    (False, "todo falta", LISTO.replace(VACIO, "True]"), "tiene que decir que falta"),
    (False, "sin un factor", LISTO.replace(SUMA, 'PESOS["importancia"] * puntos("importancia", caso) + PESOS["evidencia"] * puntos("evidencia", caso)'), "espera no cambia nunca"),
    (False, "por cantidad de alertas", LISTO.replace("-puntaje(caso)", '-len(caso["alertas"])'), "importancia no cambia nunca"),
    (False, "sin el signo menos", LISTO.replace("-puntaje(caso)", "puntaje(caso)"), "queda después de uno igual"),
    (False, "sin desempate", LISTO.replace(CLAVE, 'return (caso["previsto"], -puntaje(caso))'), "cambian de lugar"),
    (False, "desempate solo por hora", LISTO.replace(', caso["id"])', ")"), "A39 y A40 cambian de lugar"),
    (False, "sin mirar lo previsto", LISTO.replace('(caso["previsto"], ', "("), "un caso previsto tiene que ir después"),
    (False, "con un hueco", LISTO.replace(SUMA, "____"), "queda un hueco ____ en «puntaje»"),
)
for bien, motivo, texto, dice in variantes:
    if texto == LISTO and motivo != "la solución":
        falla(f"la variante «{motivo}» no cambió nada")
    programa.write_text(texto, encoding="utf-8")
    check("cola", bien, dice, motivo)
# «Si un dato que falta te cuenta 2 o 3, A16 va primero» con cualquier peso; con más de 3, puede no ir.
for vale in (2, 3, 5):
    programa.write_text(LISTO.replace(FALTA, FALTA.replace("3", str(vale), 1)), encoding="utf-8")
    modulo, primeros = ver.cargar(), set()
    for tres in product(range(1, 6), repeat=3):
        modulo.PESOS.update(zip(apoyo.FACTORES, tres))
        primeros.add(modulo.cola(ALERTAS)[0]["id"])
    if (primeros == {"A16"}) != (vale <= 3):
        falla(f"si lo que falta vale {vale}, van primeros {primeros}")
programa.write_text(LISTO, encoding="utf-8")
codigo, salida = correr("bash", "check.sh")
if codigo or BIEN not in salida:
    falla(salida)
codigo, salida = correr(sys.executable, "ver.py", "cola", "8")
if codigo or salida != el_bloque("solucion-practica", "", "text", "n.º  caso  puntaje"):
    falla(salida)
publicado("n.º  caso  puntaje", "cola")
salida = mirar(ver.main, "gravedad")[1]
if re.findall(r"^[1-5] +(A\d\d)", salida, re.M) != ["A03", "A20", "A32", "A39", "A50"]:
    falla(salida)
salida = mirar(ver.main, "cola")[1]
if re.findall(r"^18 +(A\d\d)", salida, re.M) != ["A20"]:
    falla(salida)
for i in ("A01", "a34"):
    if i.upper() not in mirar(ver.main, "caso", i)[1]:
        falla(f"ver.py caso {i}")

print("== parte 6: mover un peso")
publicado("evidencia: de 2 a 3", "mover", "evidencia", "3")
publicado("tus pesos", "barrido")
publicado("lugar que tendría", "huecos")
for orden in ((), ("mover", "evidencia", "x"), ("mover", "gravedad", "3"), ("mover", "evidencia", "0"), ("alertas", "x"), ("caso", "Z9")):
    if mirar(ver.main, *orden)[0] != 1:
        falla(f"ver.py {orden} tendría que explicar cómo se usa")


# ---- Las cuentas de los textos ----
def puntaje(valores, tres):
    """valores: importancia, evidencia y espera; un dato que falta cuenta 3."""
    return sum(p * (3 if v in ("sin dato", "") else 3 - apoyo.ESCALA[f].index(v))
               for f, v, p in zip(apoyo.FACTORES, valores, tres))


def ordenar(casos, tres):
    """casos: nombre -> (valores, comienzo)."""
    return sorted(casos, key=lambda c: (-puntaje(casos[c][0], tres), casos[c][1], c))


def igual(que, salio, va):
    if salio != va:
        falla(f"{que}: salió {salio} y el texto dice {va}")


def filas_de_tabla(texto, primera):
    """Las filas de una tabla de Markdown cuya segunda columna o primera cumple el patrón."""
    filas = [[c.strip(" *") for c in r.strip("|").split("|")] for r in texto.splitlines() if r.startswith("|")]
    return [f for f in filas if any(re.fullmatch(primera, c) for c in f[:2])]


print("== las lecturas")
SIN = ("sin dato", "no data")
for idioma in IDIOMAS:
    lista = []
    for f in filas_de_tabla(leer("lectura-1", idioma), r"B\d"):
        lista.append(revisar.alerta(f[0], f[1] + ":00", "" if f[2] in SIN else f[2], f[3]))
    igual("lectura 1", revisar.grupos(revisar.agrupar(lista)), {frozenset(g) for g in (("B1", "B3", "B4"), ("B2",), ("B5",), ("B6",), ("B7",), ("B8",))})
    igual("chequeo 1", len(revisar.agrupar([revisar.alerta(h, h + ":00") for h in ("09:00", "09:25", "09:50", "10:21")])), 2)
    programa_lectura = el_bloque("lectura-3", idioma, "python", "sorted(")
    igual("lectura 3", correr(sys.executable, "-c", programa_lectura)[1], el_bloque("lectura-3", idioma, "text", "['P', 'Q']"))
P2 = (2, 1, 2)
igual("lectura 2", [puntaje(v, P2) for v in (("alta", "dos fuentes", "ahora"), ("", "una fuente", "igual"), ("alta", "indicio", "igual"),
                                             ("baja", "indicio", "igual"), ("alta", "una fuente", "hoy"))], [15, 10, 9, 5, 12])
RSTU = dict(R=(3, 3, 3), S=(3, 3, 1), T=(1, 2, 3), U=(3, 1, 1))
for tres, va in (((2, 1, 2), "RST"), ((3, 1, 2), "RSU"), ((1, 1, 2), "RTS"), ((2, 2, 2), "RST"), ((2, 1, 3), "RTS"), ((2, 1, 1), "RSU")):
    suma = {c: sum(p * v for p, v in zip(tres, vs)) for c, vs in RSTU.items()}
    igual(f"lectura 3, {tres}", ("".join(sorted(suma, key=lambda c: -suma[c]))[:3], len(set(suma.values()))), (va, 4))
    for idioma in IDIOMAS:
        igual("lectura 3, la tabla", [f[1] for f in filas_de_tabla(leer("lectura-3", idioma), "[RSTU], [RSTU], [RSTU]")],
              ["R, S, T", "R, S, U", "R, T, S", "R, S, T", "R, T, S", "R, S, U"])

print("== el error plantado")
A_ESPANOL = {"high": "alta", "medium": "media", "low": "baja", "two sources": "dos fuentes", "one source": "una fuente", "hint": "indicio",
             "now": "ahora", "today": "hoy", "same": "igual", "no data": "sin dato"}
for idioma in IDIOMAS:
    tabla = filas_de_tabla(leer("error", idioma), r"C\d")
    taller, alertas_de = {}, {}
    for lugar, caso, horas, cuantas, identidad, equipo, *valores, puntos_dichos in tabla:
        taller[caso] = ([A_ESPANOL.get(v, v) for v in valores], horas[:5])
        alertas_de[caso] = int(cuantas)
        igual(f"error{idioma}, {caso}", f"{puntaje(taller[caso][0], (3, 1, 2))}" + "?" * ("sin dato" in taller[caso][0]), puntos_dichos)
    P3 = (3, 1, 2)
    igual("error, la cola", ordenar(taller, P3), [f[1] for f in tabla])
    con = lambda caso, n, v: dict(taller, **{caso: ([v if i == n else x for i, x in enumerate(taller[caso][0])], taller[caso][1])})
    igual("error 4", ordenar(con("C6", 0, "baja"), P3), ["C2", "C4", "C5", "C1", "C6", "C3"])
    igual("error 5", ordenar(con("C2", 2, "igual"), P3)[:3], ["C4", "C5", "C2"])
    igual("error 6", alertas_de["C3"] > sum(alertas_de.values()) - alertas_de["C3"], True)
    nuevo = ordenar(taller, (3, 2, 2))
    igual("error 7", nuevo.index("C1") < nuevo.index("C6"), True)

print("== la autoevaluación")
fletes = [revisar.alerta("F1", "11:00:00", "bruno"), revisar.alerta("F2", "11:10:00", "delia"),
          revisar.alerta("F3", "11:20:00", "bruno"), revisar.alerta("F4", "11:30:00", "")]
igual("final-1", len(revisar.agrupar(fletes)), 3)
igual("final-2", [puntaje(v, (3, 1, 2)) for v in (("media", "dos fuentes", "ahora"), ("", "indicio", "hoy"), ("alta", "indicio", "igual"))], [15, 14, 12])
XYZ = (("alta", "dos fuentes", "igual"), ("alta", "indicio", "ahora"), ("baja", "dos fuentes", "hoy"))
igual("final-5", [[puntaje(v, p) for v in XYZ] for p in ((2, 2, 1), (2, 2, 2))], [[13, 11, 10], [14, 14, 12]])

print("== parte 7: los títeres")
for idioma in IDIOMAS:
    teatro = []
    for renglon in el_bloque("practica", idioma, "text", "T1 ").splitlines()[1:]:
        i, hora, identidad, equipo, importancia, evidencia, espera = re.split(r"\s{2,}", renglon.strip())
        a = revisar.alerta(i, hora + ":00", "" if identidad == "sin dato" else identidad, equipo)
        a.update(importancia="" if importancia == "sin dato" else importancia, evidencia=evidencia, espera=espera)
        teatro.append(a)
    # Con 20 minutos en vez de 30: se usa el programa de quien estudia, con otro plazo.
    modulo = ver.cargar()
    modulo.PLAZO = 20
    casos = [apoyo.resumir(c) for c in modulo.agrupar(teatro)]
    valores = {c["id"]: ([c[f] for f in apoyo.FACTORES], c["desde"]) for c in casos}
    igual("títeres, casos", [c["alertas"] for c in casos], [["T1", "T3"], ["T2"], ["T4"], ["T5"], ["T6"], ["T7", "T8", "T9"]])
    igual("títeres, orden", [(c, puntaje(valores[c][0], P2)) for c in ordenar(valores, P2)],
          [("T4", 14), ("T5", 12), ("T6", 12), ("T1", 11), ("T7", 11), ("T2", 9)])
    igual("títeres, evidencia 2", ordenar(valores, (2, 2, 2))[:3], ["T4", "T1", "T5"])
    baja = {c: ([v or "baja" for v in vs], d) for c, (vs, d) in valores.items()}
    igual("títeres, luces baja", ordenar(baja, P2), ["T4", "T1", "T7", "T2", "T5", "T6"])

print("== las preguntas, en los dos idiomas")
for archivo in CLASE.glob("*.json"):
    preguntas = json.loads(archivo.read_text(encoding="utf-8")).get("preguntas")
    if not isinstance(preguntas, list) or ".en" not in IDIOMAS:
        continue
    en = json.loads(archivo.with_suffix(".en.json").read_text(encoding="utf-8"))["preguntas"]
    for p in preguntas:
        if len(p.get("opciones", [])) != len(en[p["id"]].get("opciones", [])):
            falla(f"{archivo.name}, {p['id']}: distinta cantidad de opciones")
print("Todo bien.")
