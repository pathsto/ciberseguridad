"""Mantenimiento: lo llama probar.sh. Tiene las respuestas."""
import contextlib
import csv
import io
import platform
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

LAB, CLASE = Path(sys.argv[1]), Path(sys.argv[2])
PARTE, PARTES = int(sys.argv[3]), int(sys.argv[4])
T = LAB / "trabajo"
sys.path.insert(0, str(LAB))
import apoyo
import armar
import reglas
import revisar
import semana

IDIOMAS = ["solucion-practica.md", "solucion-practica.en.md"]


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def correr(*orden):
    r = subprocess.run(orden, cwd=LAB, encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


def adentro(funcion, *argumentos):
    papel = io.StringIO()
    with contextlib.redirect_stdout(papel):
        try:
            codigo = funcion(*argumentos)
        except apoyo.Problema as problema:
            codigo = 1
            print(f"Problema: {problema}")
    return codigo or 0, papel.getvalue()


def check(que, bien, motivo, texto=""):
    codigo, salida = adentro(revisar.main, que)
    if (codigo == 0) != bien or texto not in salida:
        falla(f"check.sh {que}, {motivo}: se esperaba {'bien' if bien else 'mal'} y «{texto}»\n{salida}")


def ver(*argumentos):
    return adentro(semana.main, list(argumentos))[1]


def bloque(archivo, lenguaje, contiene):
    texto = (CLASE / archivo).read_text(encoding="utf-8")
    hallados = [b for b in re.findall(rf"^```{lenguaje}\n(.*?)^```", texto, re.S | re.M) if contiene in b]
    if len(hallados) != 1:
        falla(f"{archivo}: hay {len(hallados)} bloques {lenguaje} con «{contiene}»")
    return hallados[0]


def publicado(salida, contiene):
    """El bloque publicado sale tal cual, en los dos idiomas."""
    for archivo in IDIOMAS:
        if bloque(archivo, "text", contiene).strip() not in salida:
            falla(f"{archivo}: el bloque de «{contiene}» no sale así:\n{salida}")


def escribir(nombre, texto):
    (T / nombre).write_text(texto, encoding="utf-8")


def hoja(nombre, columnas, filas):
    papel = io.StringIO()
    csv.writer(papel, lineterminator="\n").writerows([columnas] + filas)
    escribir(nombre, papel.getvalue())


def preparar(numero):
    if T.exists():
        shutil.rmtree(T)
    s = armar.escribir(numero, T)
    return s, apoyo.la_respuesta()


# --- La semana de la práctica, con lo publicado en la solución

def la_quince():
    codigo, salida = correr("bash", "preparar.sh", "15")
    if codigo or "semana número 15" not in salida or correr("bash", "preparar.sh")[0] == 0:
        falla("preparar.sh no arma la semana, o pisa trabajo/")
    check("todo", False, "sin completar")
    check("forma", False, "sin completar")
    check("regla", False, "sin corregir", "«destino dado de baja»: la ficha pide avisa y sale no")
    publicado(ver("consulta", bloque(IDIOMAS[0], "sql", "HAVING horas")), "168    163")
    publicado(ver("alertas"), "dudoso  2027")
    if "Pasan todos." not in ver("probar") or "Pasan todos." not in correr("python3", "semana.py", "probar")[1]:
        falla("las pruebas publicadas tienen que pasar con la regla rota")
    alrededor = """SELECT id, hora, equipo, accion, actor, objeto, origen FROM eventos WHERE accion <> 'señal'
        AND (actor IN ('tomas', 'tluna') OR origen = '10.4.1.21') AND resultado IS NOT 'fallo'
        AND hora BETWEEN '2027-08-26T15:00' AND '2027-08-26T16:00' ORDER BY hora"""
    publicado(ver("consulta", alrededor), "actualizaciones.example  10.4.1.21")
    vieja = apoyo.leer("reglas/R3.sql")
    for archivo in IDIOMAS:
        escribir("unir.sql", bloque(archivo, "sql", "SELECT e.id, i.identidad"))
        escribir("fuentes.csv", "fuente,equipo,desde,hasta\n" + bloque(archivo, "text", "flujos,puesto-1,"))
        escribir("casos.csv", "lugar,caso,alertas,motivo\n" + bloque(archivo, "text", "1,tomas"))
        escribir("cierres.csv", "caso,salida,permiso,escalar,citas\n" + bloque(archivo, "text", "ninguno,sí" if archivo == IDIOMAS[0] else "none,yes")
                 + bloque(archivo, "text", "P-75,no"))
        escribir("linea.csv", bloque(archivo, "text", "id,hora_corregida"))
        escribir("preguntas.csv", "numero,respuesta,evidencia\n" + bloque(archivo, "text", "3,sí" if archivo == IDIOMAS[0] else "3,yes"))
        check("forma", True, archivo)
        check("todo", True, archivo, "lugar 1 de 4")
        if correr("bash", "check.sh")[0]:
            falla("check.sh no da lo mismo que revisar.py")
        viejas = apoyo.leer("pruebas.csv")
        escribir("pruebas.csv", viejas + bloque(archivo, "text", "destino que ya no era habitual,avisa"))
        publicado("\n".join(r for r in ver("probar").splitlines() if not r.startswith("bien")), "Fallan 1.")
        nuevo = bloque(archivo, "sql", "      WHERE d.destino")
        escribir("reglas/R3.sql", vieja.replace("      WHERE d.destino = f.objeto\n", nuevo))
        check("regla", True, archivo, "ahora también sale flujos.csv:493")
        if "(6 filas)" not in ver("alertas"):
            falla("corregida, son seis alertas")
        escribir("reglas/R3.sql", vieja.replace("      WHERE d.destino = f.objeto\n", nuevo.replace("(d.hasta IS NULL OR f.hora < d.hasta)", "f.hora < d.hasta")))
        check("regla", False, "sin hasta IS NULL", "«destino habitual»")
        escribir("reglas/R3.sql", vieja)
        escribir("pruebas.csv", viejas)
    for dato in ("la cuenta tomas, desde 10.4.1.21", "P-48", "P-75", "conexión flujos.csv:493", "puesto-1, desde 2027-08-26T16:00:00Z hasta 2027-08-26T21"):
        if dato not in ver("respuesta"):
            falla(f"la respuesta de la semana 15 no dice «{dato}»")
    for idioma, dato in (("es", "Preguntas: 1, no se puede saber; 2, no; 3, sí; 4, sí."), ("en", "Questions: 1, cannot be known; 2, no; 3, yes; 4, yes.")):
        if dato not in ver("respuesta", idioma):
            falla(f"la respuesta en {idioma} no termina con «{dato}»")


def el_error():
    """Las nueve afirmaciones del error plantado, sobre la semana 15."""
    _, r = preparar(15)
    con = apoyo.abrir()

    def uno(sql):
        return con.execute(sql).fetchone()
    horas = "SELECT COUNT(*), COUNT(DISTINCT substr(hora, 1, 13)) FROM eventos WHERE accion = 'señal' AND fuente = 'flujos' AND equipo = "
    cierto = [
        uno(horas + "'puesto-1'") == (168, 163),
        uno(horas + "'agentes'") == (168, 168) and r["tarde"]["equipo"] == "agentes" and r["tarde"]["desde"] == "2027-08-26T08:00:00Z",
        uno("SELECT COUNT(*) FROM eventos WHERE accion <> 'señal'") == (362,) and [i for i, q in revisar.identidad(con).items() if not q]
        == [i for i, in con.execute("SELECT id FROM eventos WHERE actor = 'practicante'")] and uno("SELECT COUNT(*) FROM eventos WHERE actor = 'practicante'") == (1,),
        uno("SELECT identidad, equipo, objeto, destino FROM permisos WHERE permiso = 'P-48' AND '2027-08-26T15:17:47Z' BETWEEN desde AND hasta")
        == ("tomas-luna", "archivos", "socios", "encuestas.example"),
        uno("SELECT equipo, actor, origen FROM eventos WHERE id = 'base.csv:113'") == ("catalogo", "tluna", "10.4.1.21"),
        uno("SELECT hora FROM eventos WHERE id = 'ingresos.log:627'") == ("2027-08-26T15:19:46Z",)
        and uno("SELECT hora FROM eventos WHERE id = 'flujos.csv:493'") == ("2027-08-26T15:19:37Z",),
        uno("SELECT original FROM eventos WHERE id = 'flujos.csv:493'")[0].endswith(",3411750"),
        r["hueco"]["desde"] == "2027-08-26T16:00:00Z",
        len(semana.las_alertas(con, reglas.BUENAS)) - len(semana.las_alertas(con, r["reglas"])) == 1]
    if not all(cierto):
        falla(f"el error plantado ya no coincide con la semana 15: {cierto}")


# --- Una semana cualquiera, resuelta desde la respuesta

def resolver(r, unir, ctx, ingles=False):
    h, real, parecida = r["hueco"], r["historias"]["real"], r["historias"]["parecida"]
    hoja("fuentes.csv", ["fuente", "equipo", "desde", "hasta"], [[h["fuente"], h["equipo"], h["desde"], h["hasta"]]])
    escribir("unir.sql", unir)
    por_historia = {}
    for f in semana.las_alertas(ctx["con"], r["reglas"]):
        por_historia.setdefault(ctx["historia"][f[0]], []).append(f[0])
    orden = [c for c in ("parecida", "real", "fallos", "dudosa") if c in por_historia]
    hoja("casos.csv", ["lugar", "caso", "alertas", "motivo"], [[n, c, " ".join(por_historia[c]), "x"] for n, c in enumerate(orden, 1)])
    cierres = [["real", "real problem" if ingles else "problema real", "none" if ingles else "ninguno", "yes" if ingles else "sí",
                f"{real['lectura'][0]} {real['conexión'][0]}"]]
    if "parecida" in por_historia:
        cierres.append(["parecida", "allowed activity" if ingles else "actividad permitida", r["permiso"], "no", parecida["lectura"][0]])
    hoja("cierres.csv", ["caso", "salida", "permiso", "escalar", "citas"], cierres)
    ids = {real["fallo"][0]} if "fallo" in real else set()
    ids |= {real["ingreso"][0], real["lectura"][0], real["lectura"][-1], real["conexión"][0], real["salida"][0]}
    lista, renglones = sorted((revisar.corregida(ctx, i), i) for i in ids), []
    for n, (hora, i) in enumerate(lista):
        orden_ = "primero"
        if n:
            antes, a, b = lista[n - 1], ctx["eventos"][lista[n - 1][1]]["equipo"], ctx["eventos"][i]["equipo"]
            distancia = (apoyo.a_fecha(hora) - apoyo.a_fecha(antes[0])).total_seconds()
            cerca = a != b and distancia <= ctx["relojes"][a][1] + ctx["relojes"][b][1]
            orden_ = ("doubtful" if ingles else "dudoso") if cerca else ("sure" if ingles else "seguro")
        renglones.append([i, hora if ingles else hora[11:19], orden_, ""])
    hoja("linea.csv", ["id", "hora_corregida", "orden", "nota"], renglones)
    dudosos = [f for f in renglones if f[2] in ("dudoso", "doubtful")]
    if not dudosos:
        falla("la línea de tiempo no tiene ningún par dudoso")
    correo = [i for i, e in ctx["eventos"].items() if e["fuente"] == "flujos" and e["origen"] == r["origen"]
              and e["objeto"] == "correo.example" and e["hora"][:13] == h["desde"][:11] + "13"]
    hoja("preguntas.csv", ["numero", "respuesta", "evidencia"],
         [[p["numero"], p["respuesta"], correo[0] if p["clase"] == "aparece" else "lo que miré"] for p in r["preguntas"]])
    return renglones


def cambiado(nombre, funcion, motivo, texto, que="todo"):
    """Cambia un archivo, espera que check.sh lo rechace y lo deja como estaba."""
    antes = apoyo.leer(nombre)
    despues = funcion(antes)
    if antes == despues:
        falla(f"el cambio «{motivo}» no cambió nada")
    escribir(nombre, despues)
    check(que, False, motivo, texto)
    escribir(nombre, antes)


def otras_formas(unir):
    """Respuestas distintas de la solución: las válidas se aceptan y las equivocadas no."""
    variantes = [
        (True, "con subconsulta", "SELECT id, (SELECT identidad FROM identidades i WHERE i.fuente = eventos.fuente AND nombre = COALESCE(actor, origen) "
                                  "AND hora >= desde AND hora < COALESCE(hasta, '9999')) AS identidad FROM eventos WHERE accion != 'señal'"),
        (True, "con columnas de más y señales", unir.replace("i.identidad", "e.hora, i.identidad").replace("WHERE e.accion <> 'señal'", "")),
        (False, "sin fechas", re.sub(r" AND e\.hora >= .*?\n AND .*?\n", "", unir, flags=re.S)),
        (False, "sin hasta vacío", unir.replace("i.hasta IS NULL OR ", "")),
        (False, "con JOIN", unir.replace("LEFT JOIN", "JOIN")),
        (False, "con BETWEEN y sin fuente", unir.replace("i.fuente = e.fuente\n AND ", "")),
        (False, "sin mirar la dirección", unir.replace("COALESCE(e.actor, e.origen)", "e.actor")),
        (False, "que borra", "DELETE FROM eventos"), (False, "mal escrita", "SELECT id identidad FROM")]
    for bien, motivo, sql in variantes:
        if sql == unir:
            falla(f"la variante «{motivo}» no cambió nada")
        escribir("unir.sql", sql)
        check("todo", bien, f"unir {motivo}", "bien   unir" if bien else "FALTA  unir")
    escribir("unir.sql", unir)
    antes = apoyo.leer("fuentes.csv")
    uno = list(csv.DictReader(io.StringIO(antes)))[0]
    t, trozos = uno["desde"], []
    while t < uno["hasta"]:
        trozos.append([uno["fuente"], uno["equipo"], t, apoyo.mas(t, 3600)])
        t = apoyo.mas(t, 3600)
    hoja("fuentes.csv", list(uno), trozos)
    check("todo", True, "un renglón por hora")
    hoja("fuentes.csv", list(uno), trozos[:-1])
    check("todo", False, "falta una hora", "hay 1 horas sin señal")
    hoja("fuentes.csv", list(uno), trozos + [["flujos", "agentes", "2027-03-01T00:00:00Z", "2027-03-01T01:00:00Z"]])
    check("todo", False, "una hora de más", "tiene 1 horas que sí tienen señal")
    escribir("fuentes.csv", "\ufeff" + antes.replace(",", ";").replace("\n", "\r\n"))
    check("todo", True, "con BOM, punto y coma y fin de línea de Windows")
    escribir("fuentes.csv", antes)


def equivocadas(r, renglones):
    real, casos = r["historias"]["real"], apoyo.leer("casos.csv")
    filas = [f.split(",") for f in casos.splitlines()[1:]]
    cambiado("casos.csv", lambda t: t.replace(filas[-1][2], "", 1).replace(filas[0][2], filas[0][2] + " " + filas[-1][2]), "sin una alerta", "FALTA  casos")
    cambiado("casos.csv", lambda t: "\n".join(t.splitlines()[:-1]), "faltan alertas", "faltan 1 alertas")
    cambiado("casos.csv", lambda t: "lugar,caso,alertas,motivo\n1,todo," + " ".join(f[2] for f in filas) + ",x\n", "todo junto", "junta alertas de asuntos distintos")
    cambiado("cierres.csv", lambda t: t.replace("problema real,ninguno", f"actividad permitida,{r['casi'][0]}"), "con el permiso que casi sirve", "no lo cubre")
    cambiado("cierres.csv", lambda t: t.replace("ninguno,sí", "ninguno,no"), "sin escalar", "se escala")
    cambiado("cierres.csv", lambda t: t.replace(" " + real["conexión"][0], ""), "sin la conexión", "se te escapó la conexión")
    cambiado("cierres.csv", lambda t: t.replace(real["conexión"][0], "flujos.csv:99999"), "con una cita falsa", "no existen")
    if "parecida" in apoyo.leer("cierres.csv"):
        cambiado("cierres.csv", lambda t: t.replace("actividad permitida", "problema real"), "la permitida como problema", "lo cubre entero")
    cambiado("linea.csv", lambda t: t.replace("dudoso", "seguro"), "un par dudoso como seguro", "seguro o dudoso")
    cambiado("linea.csv", lambda t: t.replace("seguro", "dudoso", 1), "un par seguro como dudoso", "seguro o dudoso")
    cambiado("linea.csv", lambda t: t.replace(renglones[-1][1], "23:59:59"), "una hora mal", "la hora corregida no da")
    cambiado("linea.csv", lambda t: "\n".join(t.splitlines()[:-1]), "sin el último", "FALTA  linea")
    cambiado("preguntas.csv", lambda t: t.replace("no se puede saber", "no"), "el hueco como «no»", "el hueco quedó sin decir")


def arreglar(r):
    """La prueba y el arreglo de la regla que falla, y arreglos que no sirven."""
    check("regla", False, "sin arreglar", "FALTA  regla")
    escribir(f"reglas/{r['regla']}.sql", reglas.BUENAS[r["regla"]])
    check("regla", False, "sin prueba nueva", "Falta el caso que muestra la falla")
    pasan = {(f["regla"], f["caso"]) for f in apoyo.leer_pruebas()}
    antes, casos = apoyo.leer("pruebas.csv"), apoyo.por_caso(reglas.pruebas())
    papel = io.StringIO()
    faltan = [c for c in casos if c not in pasan and casos[c][0]["espera"] == "avisa"]
    csv.DictWriter(papel, reglas.COLUMNAS, lineterminator="\n").writerows([dict(f, caso="mi caso") for f in casos[faltan[0]]])
    escribir("pruebas.csv", antes + papel.getvalue())
    check("regla", True, "arreglada", "tus pruebas descubren la falla")
    cambiado("pruebas.csv", lambda t: t.replace("mi caso,avisa", "mi caso,no"), "espera al revés", "según la ficha", "regla")
    cambiado("pruebas.csv", lambda t: "\n".join([t.splitlines()[0]] + t.splitlines()[4:]), "con casos borrados", "sacaste casos", "regla")
    for falla_ in [f for regla, f in reglas.FALLAS if regla == r["regla"]]:
        escribir(f"reglas/{r['regla']}.sql", reglas.romper(r["regla"], falla_))
        check("regla", False, f"rota por {falla_}", "la ficha pide")
    escribir(f"reglas/{r['regla']}.sql", reglas.BUENAS[r["regla"]])


OTRAS_REGLAS = {
    "R1": """WITH i AS (SELECT *, CAST(strftime('%s', hora) AS INTEGER) AS s FROM eventos WHERE fuente = 'ingresos' AND accion = 'ingreso')
SELECT e.id, CASE WHEN SUM(f.repite IS NULL AND f.s < e.s) >= 5 THEN 'avisa' ELSE 'dudoso' END AS salida
FROM i AS e JOIN i AS f ON f.actor = e.actor AND f.equipo = e.equipo AND f.resultado = 'fallo' AND f.s BETWEEN e.s - 600 AND e.s
WHERE e.resultado = 'éxito' AND e.repite IS NULL GROUP BY e.id HAVING COUNT(*) >= 5""",
    "R2": """SELECT l.id, 'avisa' AS salida FROM eventos AS l JOIN eventos AS a ON a.fuente = 'agente' AND a.accion = 'leer' AND a.resultado = 'éxito'
AND substr(a.objeto, 1, 8) = '/socios/' AND strftime('%s', l.hora) - strftime('%s', a.hora) BETWEEN 0 AND 3600
WHERE l.fuente = 'agente' AND l.accion = 'leer' AND l.resultado = 'éxito' AND l.objeto LIKE '/socios/%'
GROUP BY l.id HAVING COUNT(DISTINCT a.objeto) >= 30""",
    "R3": """SELECT DISTINCT f.id, 'avisa' AS salida FROM eventos AS f JOIN eventos AS s ON s.origen = f.origen AND s.resultado = 'éxito'
AND ((s.accion = 'exportar' AND s.objeto = 'socios') OR (s.accion = 'leer' AND s.objeto LIKE '/socios/%'))
AND strftime('%s', f.hora) - strftime('%s', s.hora) BETWEEN 0 AND 3600
LEFT JOIN destinos AS d ON d.destino = f.objeto AND f.hora >= d.desde AND f.hora < COALESCE(d.hasta, '9999')
WHERE f.accion = 'conexión' AND f.repite IS NULL AND d.destino IS NULL""",
}


def una_semana(numero, unir):
    s, r = preparar(numero)
    ctx = revisar.contexto()
    deben = {"R1", "R3"} if s.tipo == "cuenta" else {"R2", "R3"}

    def historias(sqls):
        lista = {}
        for ident, regla, salida, *_ in semana.las_alertas(ctx["con"], sqls):
            lista.setdefault(ctx["historia"].get(ident), set()).add((regla, salida))
        return lista
    buenas, rotas = historias(reglas.BUENAS), historias(r["reglas"])
    avisan = {(regla, "avisa") for regla in deben}
    if buenas != {"real": avisan, "parecida": avisan, "fallos": {("R1", "avisa")}, "dudosa": {("R1", "dudoso")}}:
        falla(f"semana {numero}: con las reglas buenas salen {buenas}")
    if rotas["real"] != avisan - {(r["regla"], "avisa")}:
        falla(f"semana {numero}: la regla rota tenía que callar solo por el problema, y sale {rotas}")
    if "falla" in ver("probar").lower():
        falla(f"semana {numero}: una prueba publicada falla con la regla como vino")
    h = r["hueco"]
    if apoyo.filas(ctx["con"], f"SELECT COUNT(*) FROM eventos WHERE accion = 'señal' AND fuente = '{h['fuente']}' AND equipo = '{h['equipo']}'")[1] != [(168,)]:
        falla(f"semana {numero}: el lote repetido no tapa el hueco")
    if h["hasta"] > s.hora(s.dia + 1, 0):
        falla(f"semana {numero}: el hueco pasa de la medianoche")
    renglones = resolver(r, unir, ctx, ingles=True)
    check("todo", True, f"semana {numero}, en inglés")
    renglones = resolver(r, unir, ctx)
    check("todo", True, f"semana {numero}", "Coincide con la respuesta guardada")
    check("forma", True, f"semana {numero}")
    equivocadas(r, renglones)
    arreglar(r)
    otras_formas(unir)
    escribir(f"reglas/{r['regla']}.sql", OTRAS_REGLAS[r["regla"]])
    check("regla", True, f"semana {numero}, otra manera de escribir {r['regla']}")
    for idioma in ("es", "en"):
        if len(ver("preguntas", idioma).splitlines()) != 4 or r["regla"] not in ver("respuesta", idioma):
            falla(f"semana {numero}: preguntas o respuesta en {idioma}")


if PARTE == 0:
    print(platform.platform(), "Python", platform.python_version(), "SQLite", sqlite3.sqlite_version)
    print("== las fichas y sus pruebas")
    for regla, caso, espera, salio in apoyo.probar(reglas.BUENAS, reglas.pruebas()) + apoyo.probar(OTRAS_REGLAS, reglas.pruebas()):
        if espera != salio:
            falla(f"{regla}, «{caso}»: se espera {espera} y sale {salio}")
    print("== la semana 15, con lo publicado")
    la_quince()
    print("== las afirmaciones del error plantado")
    el_error()
print(f"== una semana de cada clase, parte {PARTE + 1} de {PARTES}")
unir = bloque(IDIOMAS[0], "sql", "SELECT e.id, i.identidad")
vistas, numero = {}, 0
while len(vistas) < 16 and numero < 500:
    numero += 1
    s = armar.Semana(numero)
    vistas.setdefault((s.tipo, s.rota, s.falla), numero)
if len(vistas) != 16:
    falla(f"en 500 semanas salieron {len(vistas)} clases de las 16")
for clase, numero in sorted(vistas.items(), key=lambda v: v[1])[PARTE::PARTES]:
    una_semana(numero, unir)
    print(f"   {numero}: problema por {clase[0]}, {clase[1]} rota por {clase[2]}")
if armar.Semana(77).archivos != armar.Semana(77).archivos:
    falla("con el mismo número salen dos semanas distintas")
