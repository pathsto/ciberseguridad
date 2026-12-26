"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador.

Lee los textos de clases/02-elegir-que-defender. Tiene respuestas de esta etapa: no lo uses como
referencia si estás haciendo el proyecto.
"""
import csv
import re
import shutil
import subprocess
import sys
from itertools import combinations
from pathlib import Path

LAB = Path(__file__).resolve().parent
ETAPA_1 = LAB.parent / "01-conocer-la-organizacion"
CLASE = LAB.parent.parent / "clases" / "02-elegir-que-defender"
CLASE_1 = LAB.parent.parent / "clases" / "01-conocer-la-organizacion"
TMP = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(ETAPA_1)]
import preparar  # noqa: E402

problemas = []


def pedir(condicion, texto, detalle=""):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)
        print(detalle)


def correr(*args):
    hecho = subprocess.run([str(a) for a in args], cwd=TMP, text=True, encoding="utf-8",
                           timeout=60, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, hecho.stdout


def bloques(nombre, tipo, sufijo="", clase=CLASE):
    texto = (clase / f"{nombre}{sufijo}.md").read_text("utf-8")
    hallados = re.findall(rf"^( *)```{tipo}\n(.*?)^ *```$", texto, re.M | re.S)
    return [re.sub(rf"^{margen}", "", t, flags=re.M) for margen, t in hallados]


# --- 1. La ficha y sus planes ---

with open(LAB / "medidas.csv", encoding="utf-8", newline="") as archivo:
    MEDIDAS = {f["medida"]: (f["grupo"], int(f["horas"])) for f in csv.DictReader(archivo)}
LIMITES = MEDIDAS["limites-agente"][1]
DEFENSAS = {m: v for m, v in MEDIDAS.items() if m != "limites-agente"}
pedir(len(DEFENSAS) == 12 and len({g for g, _ in DEFENSAS.values()}) == 5,
      "hay doce medidas de cinco grupos, y los límites del agente aparte")
for sufijo in ("", ".en"):
    ficha = (LAB / f"ficha{sufijo}.md").read_text("utf-8")
    pedir([(m, int(h)) for m, h in re.findall(r"^\| `([\w-]+)` \| [^|]+ \| (\d+) \|", ficha, re.M)]
          == [(m, h) for m, (_, h) in DEFENSAS.items()]
          and re.search(rf"`limites-agente`, \*\*{LIMITES} ", ficha),
          f"ficha{sufijo}.md dice los costos de medidas.csv")


def entra(elegidas, horas):
    return (sum(DEFENSAS[m][1] for m in elegidas) + LIMITES <= horas and len(elegidas) >= 6
            and len({DEFENSAS[m][0] for m in elegidas}) >= 4)


def planes(horas):
    return [c for n in range(6, 13) for c in combinations(DEFENSAS, n) if entra(c, horas)]


posibles = planes(40)
sin_red = [p for p in posibles if "reglas-de-red" not in p]
print(f"      {len(posibles)} planes entran en 40 horas; {len(sin_red)} no usan la red")
pedir(len(sin_red) > 1, "hay más de un plan sin la red")
for sufijo in ("", ".en"):
    texto = (CLASE / f"solucion-practica{sufijo}.md").read_text("utf-8")
    pedir(f" {len(posibles)} " in texto and f" {len(sin_red)} " in texto,
          f"solucion-practica{sufijo}.md dice cuántos planes entran")
# La parte 8: con 32 horas, ningún plan cubre todos los escenarios altos de la referencia.
ALTOS = {"copia-completa", "prestamo-del-grupo", "carpeta-del-equipo", "secreto-nuevo",
         "busqueda-segura", "texto-escapado", "copia-privada"}
pedir(planes(32) and not any(ALTOS <= set(p) for p in planes(32)),
      "con 32 horas hay planes, y todos dejan abierto algún escenario alto")

# --- 2. La entrega de referencia ---

copia = preparar.armar(27, TMP / "percha")


def entregas(nombre, sufijo=""):
    """Las dos etapas, armadas con los bloques de las soluciones."""
    raiz = TMP / nombre
    idioma = "en" if sufijo else "es"
    shutil.copytree(ETAPA_1 / "plantillas" / idioma, raiz / "etapa-1")
    inventario, flechas, accesos = bloques("solucion-practica", "csv", sufijo, CLASE_1)
    for archivo, texto in (("inventario.csv", inventario), ("flechas.csv", flechas),
                           ("accesos.csv", accesos), ("pruebas.txt", "salidas\n")):
        (raiz / "etapa-1" / archivo).write_text(texto, "utf-8")
    shutil.copytree(LAB / "plantillas" / idioma, raiz / "etapa-2")
    tablas = bloques("solucion-practica", "csv", sufijo)
    for archivo, texto in zip(("escenarios.csv", "plan.csv", "decisiones.csv"), tablas, strict=True):
        (raiz / "etapa-2" / archivo).write_text(texto, "utf-8")
    (raiz / "etapa-2/plan.md").write_text(bloques("solucion-practica", "md", sufijo)[0], "utf-8")
    return raiz


def verificar(raiz):
    return correr("sh", LAB / "check.sh", copia, raiz / "etapa-1", raiz / "etapa-2")


def mostrar(titulo, salida, sufijo):
    if not sufijo:
        print(f"\n--- {titulo}\n{salida}", end="", flush=True)
    pedir(salida in bloques("solucion-practica", "text", sufijo),
          f"solucion-practica{sufijo}.md trae la salida de «{titulo}»", salida)


for nombre in ("practica", "solucion-practica"):
    pedir(bloques(nombre, "sh") == [b.replace("plantillas/en", "plantillas/es").replace(
        "ficha.en.md", "ficha.md") for b in bloques(nombre, "sh", ".en")],
        f"{nombre}: los mismos comandos en ES y EN")
publicados = "\n".join(bloques("practica", "sh"))
huella = {a: a.read_bytes() for a in copia.rglob("*") if a.is_file()}
for sufijo in ("", ".en"):
    raiz = entregas("buena" + sufijo, sufijo)
    for comando in bloques("solucion-practica", "sh", sufijo):
        partes = comando.split()
        assert partes[1].endswith("/ordenar.py"), comando
        codigo, salida = correr(sys.executable, "-B", LAB / "ordenar.py", raiz / partes[2], *partes[3:])
        mostrar(" ".join(["ordenar.py", *partes[2:]]), salida, sufijo)
    codigo, salida = verificar(raiz)
    pedir(codigo == 0, f"acepta la entrega de referencia{sufijo}", salida)
    mostrar("check.sh", salida, sufijo)
pedir(huella == {a: a.read_bytes() for a in copia.rglob("*") if a.is_file()},
      "el verificador no cambia la copia")
pedir("ordenar.py etapa-2\n" in publicados and "check.sh percha etapa-1 etapa-2" in publicados,
      "la práctica trae los comandos que se prueban acá")
pedir(correr("bash", "-n", "-c", publicados)[0] == 0, "los comandos de la práctica se leen bien")

# --- 3. Otras entregas buenas ---

vez = 0


def con(*cambios):
    """La entrega de referencia con cambios (archivo, patrón, reemplazo)."""
    global vez
    vez += 1
    raiz = entregas(f"caso-{vez}")
    for archivo, patron, nuevo in cambios:
        ruta = raiz / "etapa-2" / archivo
        texto = ruta.read_text("utf-8")
        cambiado = re.sub(patron, nuevo, texto, flags=re.M | re.S)
        assert cambiado != texto, (archivo, patron)
        ruta.write_text(cambiado, "utf-8")
    return raiz


def acepta(que, *cambios, aviso=None):
    codigo, salida = verificar(con(*cambios))
    pedir(codigo == 0 and (("AVISO" not in salida) if aviso is None else
                           bool(re.search(rf"^AVISO .*{aviso}", salida, re.M))), f"acepta {que}", salida)


def rechaza(que, motivo, *cambios):
    codigo, salida = verificar(con(*cambios))
    pedir(codigo == 1 and bool(re.search(rf"^FALLA .*{motivo}", salida, re.M)), f"rechaza {que}", salida)


def plan(*medidas):
    """Un plan.csv y sus decisiones con otras medidas de la ficha."""
    filas = "".join(f"{m},{MEDIDAS[m][0]},{MEDIDAS[m][1]},E1,Hoy falla\n" for m in medidas)
    return [("plan.csv", r"\A.*\Z", "medida,grupo,horas,responde,prueba\n" + filas),
            ("decisiones.csv", r"^(E\d+),hacer,[^,\n]*,[^,\n]*,", r"\1,aceptar,Olga,31 de marzo,")]


for sufijo in ("", ".en"):
    texto = (CLASE / f"solucion-practica{sufijo}.md").read_text("utf-8")
    otros = [re.findall(r"`([\w-]+)`", r) + ["limites-agente"] for r in
             re.findall(r"^\| ([^|]*`copia-privada`[^|]*) \| \d+ \|", texto, re.M)]
    horas = [int(h) for h in re.findall(r"^\| [^|]*`copia-privada`[^|]* \| (\d+) \|", texto, re.M)]
    pedir(len(otros) == 2 and [sum(MEDIDAS[m][1] for m in o) for o in otros] == horas,
          f"solucion-practica{sufijo}.md: las horas de los otros dos planes")
acepta("el plan que guarda las claves con hash", *plan(*otros[0]))
acepta("el plan con la red, y avisa que pide una máquina virtual", *plan(*otros[1]),
       aviso="máquina virtual")
acepta("ocho horas menos, con seis defensas", *plan(
    "limites-agente", "prestamo-del-grupo", "carpeta-del-equipo", "secreto-nuevo", "copia-privada",
    "texto-escapado", "aceptar-prestamos"))
acepta("una medida propia justificada", ("plan.csv", r"^aceptar-prestamos.*?\n",
       "guardia-de-mensajes,organización,3,E3,Hoy nadie reemplaza a Nadia\n"),
       ("decisiones.csv", r"^E3,aceptar", "E3,hacer"),
       ("decisiones.csv", r"^E6,hacer,-,-", "E6,postergar,Olga,enero"), aviso="cinco grupos")
acepta("seis escenarios justos", ("escenarios.csv", r"^E(7|8|9|10),.*?\n", ""),
       ("decisiones.csv", r"^E(7|8|9|10),.*?\n", ""), ("plan.csv", r",E[789],", ",E5,"))
acepta("un escenario con dos condiciones", ("escenarios.csv", r"^E1,texto-ajeno", "E1,texto-ajeno y personas"),
       ("escenarios.csv", r",personas,", ",-,"))
acepta("una medida que responde a dos escenarios", ("plan.csv", r",E1,", ",E1 y E3,"))
acepta("rutas con la carpeta adelante", ("escenarios.csv", "accesos.csv:", "etapa-1/accesos.csv:"),
       ("escenarios.csv", "ficha.md:", "percha/ficha.md:"))
acepta("fracciones y puntos", ("escenarios.csv", '"0,1","0,5"', "1/10,0.5"))
acepta("un plan en el que todo alto se posterga con fecha",
       ("decisiones.csv", r"^E2,hacer,-,-", "E2,postergar,Olga,31 de enero"))
acepta("un alto mal puesto, y avisa", ("escenarios.csv", r"(^E1,.*?),alto$", r"\1,medio"), aviso="40 horas")
acepta("una norma sin enlace, y avisa", ("plan.md", r"https://\S+", "(no la encontré)"), aviso="enlace")
rara = entregas("planilla")
for archivo in ("escenarios.csv", "plan.csv", "decisiones.csv"):
    filas = list(csv.reader((rara / "etapa-2" / archivo).read_text("utf-8").splitlines()))
    with open(rara / "etapa-2" / archivo, "w", encoding="utf-8-sig", newline="") as salida_:
        csv.writer(salida_, delimiter=";").writerows([[*f[::-1], ""] for f in filas])
codigo, salida = verificar(rara)
pedir(codigo == 0, "acepta punto y coma, BOM y columnas en otro orden", salida)
codigo, salida = correr(sys.executable, "-B", LAB / "ordenar.py", rara / "etapa-2")
pedir(codigo == 0 and salida == bloques("solucion-practica", "text")[0], "ordenar.py también", salida)

# --- 4. Entregas que no cumplen ---

rechaza("41 horas", "suma 41 horas", ("plan.csv", r"^aceptar-prestamos.*?\n",
        "guardia,organización,4,E3,Hoy nadie\n"), ("plan.md", "guardia-de-mensajes", "guardia"))
rechaza("un plan sin los límites del agente", "falta limites-agente", ("plan.csv", r"^limites.*?\n", ""))
rechaza("cinco defensas", "tiene 5 defensas", *plan(
    "limites-agente", "prestamo-del-grupo", "secreto-nuevo", "copia-completa", "busqueda-segura",
    "copia-privada"))
rechaza("seis defensas de tres grupos", "de 3 grupos", *plan(
    "limites-agente", "prestamo-del-grupo", "carpeta-del-equipo", "aceptar-prestamos",
    "busqueda-segura", "texto-escapado", "copia-completa"))
rechaza("un costo cambiado", "la ficha dice 5", ("plan.csv", "cifrado,5", "cifrado,3"))
rechaza("un grupo cambiado", "es del grupo", ("plan.csv", "copia-privada,base y copias", "copia-privada,red"))
rechaza("una medida repetida", "repetida", ("plan.csv", r"^(copia-privada.*?\n)", r"\1\1"))
rechaza("una medida propia sin justificar", "no está en la ficha",
        ("plan.csv", r"^aceptar-prestamos.*?\n", "candado,organización,2,E3,Hoy falta\n"))
rechaza("una defensa que no responde a nada", "no hay un escenario «e99»", ("plan.csv", ",E9,", ",E99,"))
rechaza("una defensa sin prueba", "falta prueba", ("plan.csv", r"(,E9,)[^\n]*", r"\1"))
rechaza("cinco escenarios", "tiene 5", ("escenarios.csv", r"^E(6|7|8|9|10),.*?\n", ""),
        ("decisiones.csv", r"^E(6|7|8|9|10),.*?\n", ""), ("plan.csv", r",E[6789],", ",E5,"))
for condicion, celda in (("texto ajeno", "texto-ajeno"), ("error", "error"), ("proveedor", "proveedor"),
                         ("personas", "personas")):
    rechaza(f"escenarios sin «{condicion}»", f"«{condicion}»", ("escenarios.csv", rf",{celda},", ",-,"))
rechaza("un rango al revés", "el mínimo no pasa", ("escenarios.csv", ",2,6,1,6,", ",6,2,1,6,"))
# En la parte 4 se ordena antes de completar el nivel: la última celda está vacía o no está.
for que, motivo, *cambios in (
        ("dos números", "más celdas", ('"0,1","0,5"', "0,1,0,5")),
        ("un número, con el nivel vacío", "más celdas", ('"0,1","0,5"', "0,1,1"), (r",(alto|medio)$", ",")),
        ("un número, sin la celda del nivel", "hay un número", ('"0,1","0,5"', "0,1,1"), (r",(alto|medio)$", ""))):
    raiz = con(*(("escenarios.csv", *c) for c in cambios))
    codigo, salida = correr(sys.executable, "-B", LAB / "ordenar.py", raiz / "etapa-2")
    pedir(codigo == 1 and salida.startswith("E2: ") and motivo in salida,
          f"ordenar.py frena si falta poner comillas: {que}", salida)
raiz = con(("escenarios.csv", r",(alto|medio)$", ","))
codigo, salida = correr(sys.executable, "-B", LAB / "ordenar.py", raiz / "etapa-2")
pedir(codigo == 0 and salida == bloques("solucion-practica", "text")[0],
      "ordenar.py anda con el nivel sin completar", salida)
rechaza("el propio plan como evidencia", "no encuentro",
        ("escenarios.csv", "ficha.md: Los sistemas", "etapa-2/plan.csv: E3"))
acepta("la ficha de esta etapa como evidencia",
       ("escenarios.csv", "ficha.md: Los sistemas", "etapa-2/ficha.md: Lo que contó el equipo"))
rechaza("un rango sin números", "son números", ("escenarios.csv", ",2,6,1,6,", ",pocas,6,1,6,"))
rechaza("un escenario sin supuesto", "falta supuesto", ("escenarios.csv", r"(^E6,.*?,1,6,1,3,)[^,]*", r"\1"))
rechaza("una evidencia que no existe", "no encuentro", ("escenarios.csv", "web/rutas.py", "web/otro.py"))
rechaza("un escenario alto sin decisión", "E10 no tiene decisión", ("decisiones.csv", r"^E10.*?\n", ""))
rechaza("aceptar sin decir quién", "quién lo acepta", ("decisiones.csv", "aceptar,Olga", "aceptar,-"))
rechaza("postergar sin fecha", "hasta cuándo", ("decisiones.csv", "Olga,15 de enero de 2027", "Olga,"))
rechaza("decir hacer sin una medida", "ninguna medida", ("decisiones.csv", "^E3,aceptar", "E3,hacer"))
rechaza("no comparar con no hacer nada", "parte 1",
        ("plan.md", r"^(## 1\.[^\n]*).*?(?=^## 2)", r"\1\n\n"))
rechaza("un supuesto sin cambiar", "parte 2", ("plan.md", r"^(## 2\.[^\n]*).*?(?=^## 3)", r"\1\n\n"))
vacia = entregas("vacia")
shutil.rmtree(vacia / "etapa-2")
shutil.copytree(LAB / "plantillas/es", vacia / "etapa-2")
pedir(verificar(vacia)[0] == 1, "rechaza las plantillas sin completar")

if problemas:
    print("\nHay que arreglar:", *problemas, sep="\n- ")
    sys.exit(1)
print("\nTodo bien.")
