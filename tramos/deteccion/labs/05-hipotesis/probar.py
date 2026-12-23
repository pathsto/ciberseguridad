"""Para quien mantiene la clase: resuelve la práctica, prueba otras formas de resolverla y rechaza las equivocadas."""
import contextlib
import io
import os
import re
import sqlite3
import subprocess
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

import armar
import revisar

CLASE = Path(sys.argv[1])
MUESTRA = 1  # la ronda que publica la clase
SEMANA = dict(desde="2026-11-16T00:00:00Z", hasta="2026-11-23T00:00:00Z")
TEXTOS = dict(apoyaria="a", si_no="b", habitual="c", no_demuestra="d")
CINCO = "archivos, bibliobus, catalogo, puesto-1, puesto-2"

SQL1 = """SELECT e.id, e.hora, e.accion, e.objeto, e.repite
FROM eventos AS e
LEFT JOIN tareas AS t
  ON e.objeto LIKE t.objetos AND e.hora >= t.desde AND e.hora < t.hasta
WHERE e.fuente = 'base' AND e.equipo = 'catalogo'
  AND e.actor = 'asistente-catalogo'
  AND e.hora >= '2026-11-16T00:00:00Z' AND e.hora < '2026-11-23T00:00:00Z'
  AND t.tarea IS NULL
ORDER BY e.hora;"""
SQL2 = """SELECT id, hora, equipo, accion, resultado
FROM eventos
WHERE fuente = 'ingresos' AND accion = 'ingreso' AND actor = 'pasante'
  AND hora >= '2026-11-16T15:00:00Z' AND hora < '2026-11-23T00:00:00Z'
ORDER BY hora;"""
SQL3 = """SELECT fuente, accion, COUNT(*) AS cuantas
FROM eventos
GROUP BY fuente, accion
ORDER BY fuente, accion;"""
SQL4 = """SELECT e.id, e.hora, e.objeto
FROM eventos AS e
LEFT JOIN destinos AS d ON d.destino = e.objeto
WHERE e.fuente = 'flujos' AND e.accion = 'conexión'
  AND e.hora >= '2026-11-23T00:00:00Z' AND e.hora < '2026-11-30T00:00:00Z'
  AND d.destino IS NULL
ORDER BY e.hora;"""
CITAS = "base.log:80, base.log:82, base.log:83 y base.log:101"
H1 = dict(actor="asistente-catalogo", accion="crear, cambiar o borrar", fuente="base", equipos="catalogo", **SEMANA, **TEXTOS,
          resultado="aparece", senales="168 de 168", huecos="ninguno", encontrado=CITAS, sql=SQL1)
H2 = dict(actor="pasante", accion="ingreso", fuente="ingresos", equipos=CINCO, desde="2026-11-16T15:00:00Z",
          hasta=SEMANA["hasta"], **TEXTOS, resultado="no aparece", senales="765 de 765", huecos="ninguno", encontrado="nada", sql=SQL2)
H3 = dict(actor="mostrador", accion="leer", fuente="base", equipos="catalogo", **SEMANA, **TEXTOS, resultado="no se puede ver",
          senales="168 de 168", huecos="ninguno", encontrado="nada", haria_falta="e", sql=SQL3)
FICHAS = {"h1": H1, "h2": H2, "h3": H3}


def falla(que):
    sys.exit(f"FALLA: {que}")


def correr(*orden, carpeta="trabajo"):
    r = subprocess.run(orden, capture_output=True, text=True, env={**os.environ, "TRABAJO": carpeta})
    return r.returncode, r.stdout + r.stderr


def escribir(nombre, ficha, carpeta="trabajo"):
    """Completa la plantilla como lo haría quien estudia."""
    texto = Path("fichas", f"{nombre}.sql").read_text(encoding="utf-8")
    for clave, valor in ficha.items():
        if clave != "sql":
            texto, n = re.subn(rf"(?m)^-- {clave}:.*$", lambda _: f"-- {clave}: {valor}", texto)
            assert n == 1, (nombre, clave)
    Path(carpeta, f"{nombre}.sql").write_text(f"{texto}{ficha.get('sql', '')}\n", encoding="utf-8")


def comprobar(nombre, carpeta):
    """Lo mismo que check.sh, pero en este proceso, para no abrir uno por prueba. Las órdenes se prueban aparte."""
    salida = io.StringIO()
    sys.argv = ["revisar.py", nombre.lstrip("h"), carpeta]
    with contextlib.redirect_stdout(salida):
        try:
            revisar.main()
        except SystemExit as fin:
            return int(fin.code), salida.getvalue()


def acepta(nombre, que, carpeta="trabajo", **cambios):
    base = FICHAS.get(nombre, {})
    escribir(nombre, {**base, **cambios}, carpeta)
    codigo, salida = comprobar(nombre, carpeta)
    if codigo:
        falla(f"no aceptó {nombre}, {que}: {salida}")


def rechaza(nombre, que, aviso, carpeta="trabajo", **cambios):
    base = FICHAS.get(nombre, {})
    escribir(nombre, {**base, **cambios}, carpeta)
    codigo, salida = comprobar(nombre, carpeta)
    if not codigo:
        falla(f"aceptó {nombre}, {que}")
    if aviso not in salida or "Traceback" in salida:
        falla(f"{nombre}, {que}: esperaba «{aviso}» y salió: {salida}")


print("== preparar y guardar lo de antes")
if not correr("bash", "check.sh")[0]:
    falla("revisó sin preparar")
codigo, salida = correr("bash", "preparar.sh", str(MUESTRA))
print(salida, end="")
if codigo or not correr("bash", "preparar.sh", str(MUESTRA))[0]:
    falla("preparar.sh no anda o pisó una carpeta")
if "falta completar: actor" not in correr("bash", "check.sh", "antes")[1]:
    falla("antes aceptó fichas vacías")
VACIOS = dict.fromkeys(["resultado", "senales", "huecos", "encontrado", "no_demuestra", "sql"], "")
for nombre, ficha in FICHAS.items():
    escribir(nombre, {**ficha, **VACIOS, **({"haria_falta": ""} if nombre == "h3" else {})})
rechaza("h1", "sin guardar lo de antes", "falta guardar lo que escribiste")
for nombre, ficha in FICHAS.items():
    escribir(nombre, {**ficha, **VACIOS, **({"haria_falta": ""} if nombre == "h3" else {})})
codigo, salida = correr("bash", "check.sh", "antes")
print(salida, end="")
if codigo or "Guardé una copia" not in salida:
    falla("antes")
if "ya estaba guardado" not in correr("bash", "check.sh", "antes")[1]:
    falla("antes guardó dos veces")

print("== hipótesis 1")
acepta("h1", "la solución")
CON_LISTA = """SELECT id FROM eventos WHERE fuente = 'base' AND actor = 'asistente-catalogo' AND NOT EXISTS
 (SELECT 1 FROM tareas WHERE objeto LIKE objetos AND desde <= hora AND hora < hasta)"""
acepta("h1", "con NOT EXISTS y sin período", sql=CON_LISTA)
acepta("h1", "con las tareas escritas a mano", sql="""SELECT id FROM eventos WHERE fuente='base' AND actor='asistente-catalogo' AND NOT
 (objeto LIKE 'libros/%' AND (hora>='2026-11-16T13:00:00Z' AND hora<'2026-11-16T15:00:00Z' OR hora>='2026-11-18T13:00:00Z' AND hora<'2026-11-18T14:00:00Z')
 OR objeto LIKE 'paradas/%' AND hora>='2026-11-20T14:00:00Z' AND hora<'2026-11-20T16:00:00Z')""")
acepta("h1", "sin las repetidas", sql=SQL1.replace("ORDER BY", "AND e.repite IS NULL\nORDER BY"))
acepta("h1", "con las filas del agente", sql=CON_LISTA.replace("fuente = 'base' AND ", "fuente IN ('base', 'agente') AND "))
acepta("h1", "citando la repetida", encontrado="base.log:80 base.log:82 base.log:83 base.log:85 base.log:101")
acepta("h1", "en inglés y con otra hora final", resultado="appears", hasta="2026-11-22 23:59:59", huecos="none",
       cambios="puse el último segundo")
rechaza("h1", "solo por tabla", "se le escapan filas", sql=SQL1.replace("AND t.tarea IS NULL", "AND e.objeto LIKE 'socios/%'"))
rechaza("h1", "solo por hora", "se le escapan filas", sql=SQL1.replace("e.objeto LIKE t.objetos AND ", ""))
rechaza("h1", "todo lo que no es libros", "no son de la sospecha", sql=SQL1.replace("AND t.tarea IS NULL", "AND e.objeto NOT LIKE 'libros/%'"))
rechaza("h1", "sin filtrar la cuenta", "no son de la sospecha", sql=SQL1.replace("AND e.actor = 'asistente-catalogo'", ""))
rechaza("h1", "solo cambios", "algo que el agente creó", sql=SQL1.replace("AND t.tarea", "AND e.accion <> 'crear' AND t.tarea"))
rechaza("h1", "«hasta» incluido", "justo cuando termina la tarea", sql=SQL1.replace("e.hora < t.hasta", "e.hora <= t.hasta"))
rechaza("h1", "mirando solo el registro del agente", "fuente: ¿cuál", fuente="agente")
rechaza("h1", "una cita de menos", "Faltan 1", encontrado="base.log:80, base.log:82, base.log:83")
rechaza("h1", "una cita de una tarea", "no apoya la sospecha", encontrado=CITAS + ", base.log:142")
rechaza("h1", "una cita inventada", "no existe", encontrado=CITAS + ", base.log:9999")
rechaza("h1", "decir que no aparece", "trajo filas", resultado="no aparece")
rechaza("h1", "sin id", "columna id", sql=SQL1.replace("e.id, ", ""))
rechaza("h1", "una consulta que cambia datos", "no es una consulta", sql="DELETE FROM eventos")
rechaza("h1", "una consulta mal escrita", "SQLite no pudo", sql="SELEC id FROM eventos")
rechaza("h1", "sin consulta", "falta la consulta", sql="")
rechaza("h1", "cambiar lo de antes sin decirlo", "después de buscar cambiaste apoyaria", apoyaria="otra cosa")
acepta("h1", "cambiar lo de antes y decirlo", apoyaria="otra cosa", cambios="agregué los cambios sin tarea")
acepta("h1", "la solución, otra vez")

print("== hipótesis 2")
acepta("h2", "la solución")
acepta("h2", "sin filtrar la acción", sql=SQL2.replace(" AND accion = 'ingreso'", ""))
rechaza("h2", "un nombre mal escrito", "prueba de control", sql=SQL2.replace("'pasante'", "'pasnate'"))
rechaza("h2", "solo ingresos correctos", "un intento fallido", sql=SQL2.replace("ORDER", "AND resultado = 'éxito'\nORDER"))
rechaza("h2", "un solo equipo", "prueba de control", sql=SQL2.replace("ORDER", "AND equipo = 'puesto-1'\nORDER"))
rechaza("h2", "hasta el domingo a las 00:00", "un ingreso de pasante en puesto-2", sql=SQL2.replace("2026-11-23", "2026-11-22"))
rechaza("h2", "la semana entera", "no son de la sospecha", sql=SQL2.replace("T15:00", "T00:00"))
rechaza("h2", "tres equipos en la ficha", "equipos: revisá", equipos="bibliobus, puesto-1 y puesto-2")
rechaza("h2", "sin período", "desde: falta la fecha", desde="el lunes")
rechaza("h2", "señales de un solo equipo", "esos números no salen", senales="153 de 153")
rechaza("h2", "un hueco de otra fuente", "¿es de otra fuente?", huecos="2026-11-19T03:00:00Z a 2026-11-19T08:00:00Z")
rechaza("h2", "decir que no se puede ver", "la búsqueda contesta", resultado="no se puede ver")
rechaza("h2", "sin límites", "no_demuestra: escribí", no_demuestra="")
acepta("h2", "la solución, otra vez")

print("== hipótesis 3")
acepta("h3", "la solución")
acepta("h3", "sin fuente", fuente="ninguna", senales="", huecos="", cambios="ninguna fuente anota lecturas de una persona")
rechaza("h3", "decir que no aparece", "si alguna anota", resultado="no aparece")
rechaza("h3", "una búsqueda vacía", "Cero filas", sql="SELECT id FROM eventos WHERE accion = 'leer' AND actor = 'mostrador'")
rechaza("h3", "sin decir qué haría falta", "haria_falta", haria_falta="")
acepta("h3", "la solución, otra vez")

print("== rondas")


def resolver(carpeta):
    """Resuelve una ronda leyendo las líneas originales, por otro camino que revisar.py."""
    con = sqlite3.connect(Path(carpeta, "otra.db"))
    lineas = con.execute("SELECT id, original FROM eventos WHERE fuente = 'flujos'").fetchall()
    con.close()
    conocidos = ("198.51.100.7:443", "198.51.100.22:443", "203.0.113.40:443", "192.0.2.15:123")
    raros = [i for i, o in lineas if " conexión " in o and o.split("objeto=")[1] not in conocidos]
    vistas = {o[:13] for _, o in lineas if o.endswith(" señal")}
    horas = [datetime(2026, 11, 23) + timedelta(hours=h) for h in range(168)]
    faltan = [h for h in horas if h.strftime("%Y-%m-%dT%H") not in vistas]
    hueco = "ninguno"
    if faltan:
        fin = faltan[-1] + timedelta(hours=1)
        assert fin - faltan[0] == timedelta(hours=len(faltan))
        hueco = f"{faltan[0]:%Y-%m-%dT%H:%M:%SZ} a {fin:%Y-%m-%dT%H:%M:%SZ}"
    return dict(actor="no se anota", accion="conexión", fuente="flujos", equipos="router", desde="2026-11-23T00:00:00Z", hasta="2026-11-30T00:00:00Z",
                **TEXTOS, resultado="aparece" if raros else "no aparece", senales=f"{168 - len(faltan)} de 168", huecos=hueco,
                encontrado=" ".join(raros) or "nada", sql=SQL4)


def probar_ronda(numero):
    carpeta = "trabajo" if numero == MUESTRA else f"ronda-{numero}"
    if numero != MUESTRA:
        Path(carpeta).mkdir()
        armar.guardar(Path(carpeta, "otra.db"), armar.otra_semana(numero))
    ficha = resolver(carpeta)
    con_hueco = ficha["huecos"] != "ninguno"
    if con_hueco:
        rechaza("otra", f"no decir el hueco de la ronda {numero}", "huecos:", carpeta, **{**ficha, "huecos": "ninguno"})
    if ficha["resultado"] == "no aparece":
        rechaza("otra", f"dar por visto algo en la ronda {numero}", "no trajo ninguna fila", carpeta, **{**ficha, "resultado": "aparece"})
        otra = {**ficha, "resultado": "no se puede ver"}
        if con_hueco:
            acepta("otra", f"la ronda {numero}, dicha por el hueco", carpeta, **otra)
        else:
            rechaza("otra", f"dudar de más en la ronda {numero}", "la búsqueda contesta", carpeta, **otra)
    else:
        rechaza("otra", f"no ver lo raro de la ronda {numero}", "trajo filas", carpeta, **{**ficha, "resultado": "no aparece"})
    acepta("otra", f"la ronda {numero}", carpeta, **ficha)
    return ficha["resultado"], con_hueco


tipos = Counter(map(probar_ronda, range(1, 61)))
for orden in ("1", "2", "3", "otra"):
    codigo, salida = correr("bash", "check.sh", orden)
    if codigo or salida.count("bien ") != 1:
        falla(f"check.sh {orden}: {salida}")
print("60 rondas:", ", ".join(f"{n} con «{r}» y {'un' if h else 'sin'} hueco" for (r, h), n in sorted(tipos.items())))
if len(tipos) != 4:
    falla("las rondas no cubren los cuatro casos")
codigo, salida = correr("bash", "check.sh")
print(salida, end="")
if codigo:
    falla("la práctica completa")

print("== lo que publica la clase es lo que sale")
if CLASE.is_dir():
    comparadas = 0
    for archivo in sorted(CLASE.glob("*.md")):
        texto = archivo.read_text(encoding="utf-8")
        for bloque in re.findall(r"(?ms)^```text\n(.*?)^```", texto):
            for orden, esperado in re.findall(r"(?ms)^\$ (python3 consultar\.py .*?)\n(?=\w[^\n]*  )(.*?\(\d+ filas?\))$", bloque):
                salida = correr("bash", "-c", orden)[1]
                if salida.strip() != esperado.strip():
                    falla(f"{archivo.name}: cambió la salida de {orden}\n{salida}")
                comparadas += 1
    print(f"{comparadas} salidas publicadas coinciden.")
    for lengua in ("", ".en"):
        solucion = (CLASE / f"solucion-practica{lengua}.md").read_text(encoding="utf-8")
        ronda = resolver("trabajo")
        for parte in (SQL1, SQL2, SQL3, SQL4, *ronda["encontrado"].split(), ronda["senales"].split()[0]):
            if parte not in solucion:
                falla(f"a la solución{lengua} le falta: {parte}")
print("Todo bien.")
