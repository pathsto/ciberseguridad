"""Revisa las fichas de trabajo/. Uso: python3 revisar.py antes|1|2|3|otra|todo CARPETA

La consulta no se compara con una consulta modelo: se corre sobre los registros y sobre copias en memoria
a las que se les agregan filas de prueba. Vale cualquier consulta que encuentre lo que tiene que encontrar.
"""
import re
import shutil
import sqlite3
import sys
import unicodedata
from datetime import datetime, timedelta
from pathlib import Path

ANTES = ["actor", "accion", "fuente", "equipos", "desde", "hasta", "apoyaria", "si_no", "habitual"]
DESPUES = ["resultado", "senales", "huecos", "encontrado", "no_demuestra", "haria_falta", "cambios"]
RESULTADOS = {"aparece": "aparece", "appears": "aparece", "no aparece": "no aparece", "does not appear": "no aparece",
              "no se puede ver": "no se puede ver", "cannot be seen": "no se puede ver"}
NADA = {"", "-", "no", "nada", "ninguno", "ninguna", "none", "nothing"}
HORA = r"\d{4}-\d\d-\d\d(?:[T ]\d\d:\d\d(?::\d\d)?Z?)?"
CASOS = {
    "h1": dict(base="semana.db", fuente="base", equipos={"catalogo"}, desde="2026-11-16T00:00:00Z", hasta="2026-11-23T00:00:00Z"),
    "h2": dict(base="semana.db", fuente="ingresos", equipos={"archivos", "bibliobus", "catalogo", "puesto-1", "puesto-2"},
               desde="2026-11-16T15:00:00Z", hasta="2026-11-23T00:00:00Z"),
    "h3": dict(base="semana.db", fuente="base", equipos={"catalogo"}, desde="2026-11-16T00:00:00Z", hasta="2026-11-23T00:00:00Z"),
    "otra": dict(base="otra.db", fuente="flujos", equipos={"router"}, desde="2026-11-23T00:00:00Z", hasta="2026-11-30T00:00:00Z"),
}


class Falta(Exception):
    """Algo que quien estudia tiene que mirar."""


def plano(texto):
    """Minúsculas, sin acentos ni comillas ni punto final."""
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", re.sub(r"[«»\"'`“”.]", " ", texto)).strip()


def leer_hora(hora):
    limpio = hora.strip().rstrip("Z").replace(" ", "T")
    for forma in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M", "%Y-%m-%d"):
        try:
            return datetime.strptime(limpio, forma)
        except ValueError:
            pass
    raise Falta(f"no entiendo la hora «{hora}». Va así: 2026-11-16T15:00:00Z")


def texto(momento):
    return momento.strftime("%Y-%m-%dT%H:%M:%SZ")


def leer_ficha(ruta):
    """Los renglones «-- clave: texto» y la consulta. Un renglón «-- texto» sigue al anterior."""
    campos, clave, consulta = {}, None, []
    for renglon in ruta.read_text(encoding="utf-8-sig").splitlines():
        if not renglon.lstrip().startswith("--"):
            clave = None
            consulta.append(renglon)
            continue
        texto = renglon.lstrip()[2:].strip()
        m = re.match(r"([\w ]+?)\s*:\s*(.*)", texto)
        nombre = plano(m[1]).replace(" ", "_") if m else ""
        if nombre in ANTES + DESPUES:
            clave = nombre
            campos[clave] = m[2].strip()
        elif clave and texto:
            campos[clave] = f"{campos[clave]} {texto}".strip()
    return campos, "\n".join(consulta).strip()


def periodo(campos, caso):
    horas = []
    for clave in ("desde", "hasta"):
        m = re.search(HORA, campos.get(clave, ""))
        if not m:
            raise Falta(f"{clave}: falta la fecha con su hora, por ejemplo 2026-11-16T15:00:00Z")
        horas.append(leer_hora(m[0]))
    desde, hasta = horas
    if desde >= hasta:
        raise Falta("«desde» tiene que ser anterior a «hasta»")
    if desde > leer_hora(caso["desde"]):
        raise Falta("desde: la sospecha empieza antes")
    if hasta < leer_hora(caso["hasta"]) - timedelta(minutes=1):
        raise Falta("hasta: la sospecha llega más lejos. «hasta» no entra en el período: el final del domingo es el lunes a las 00:00")
    return desde, hasta


def filas(con, consulta):
    if not consulta:
        raise Falta("falta la consulta, al final del archivo y sin «--» adelante")
    pasos = [0]

    def cortar():
        pasos[0] += 1
        return pasos[0] > 2000

    con.set_progress_handler(cortar, 100000)
    try:
        cursor = con.execute(consulta)
        if cursor.description is None:
            raise Falta("lo que está al final no es una consulta")
        columnas = [c[0].lower() for c in cursor.description]
        return columnas, cursor.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as error:
        raise Falta(f"SQLite no pudo con tu consulta: {error}") from error


def encontrados(con, consulta):
    columnas, salida = filas(con, consulta)
    if "id" not in columnas:
        raise Falta("la consulta tiene que mostrar la columna id de eventos, para poder citar")
    return {str(f[columnas.index("id")]) for f in salida}


def eventos(con):
    cursor = con.execute("SELECT * FROM eventos")
    nombres = [c[0] for c in cursor.description]
    return {f[0]: dict(zip(nombres, f)) for f in cursor}


def copia(ruta):
    """Los registros en memoria: lo que se agregue o se rompa acá no toca el archivo."""
    con = sqlite3.connect(":memory:")
    with sqlite3.connect(f"{ruta.resolve().as_uri()}?mode=ro", uri=True) as origen:
        origen.backup(con)
    origen.close()
    return con


# Qué dice cada sospecha de una fila: "si" es lo que se busca, "puede" no molesta si sale y "no" no tiene que salir.
def clase_h1(e, tareas, _):
    if e["fuente"] not in ("base", "agente") or e["actor"] != "asistente-catalogo":
        return "no"
    if any(e["objeto"].startswith(t["objetos"].rstrip("%")) and t["desde"] <= e["hora"] < t["hasta"] for t in tareas):
        return "no"
    return "si" if e["fuente"] == "base" and not e["repite"] else "puede"


def clase_h2(e, *_):
    if e["fuente"] != "ingresos" or e["actor"] != "pasante" or e["hora"] < CASOS["h2"]["desde"]:
        return "no"
    return "si" if e["accion"] == "ingreso" and not e["repite"] else "puede"


def clase_otra(e, _, destinos):
    if e["accion"] != "conexión" or e["objeto"] in destinos:
        return "no"
    return "puede" if e["repite"] else "si"


CLASES = {"h1": clase_h1, "h2": clase_h2, "otra": clase_otra}


def pruebas(nombre, desde, hasta):
    """Filas que se agregan de a una: qué prueban y sus datos."""
    ultimo = hasta - timedelta(seconds=2)
    if nombre == "h1":
        def fila(que, hora, objeto, accion="cambiar", actor="asistente-catalogo"):
            return que, dict(hora=hora, fuente="base", equipo="catalogo", actor=actor, accion=accion, objeto=objeto, resultado="éxito")
        return [
            fila("un cambio del agente en socios a la hora de una tarea sobre libros", "2026-11-18T13:40:00Z", "socios/501"),
            fila("un cambio del agente en libros sin ninguna tarea abierta", "2026-11-21T11:00:00Z", "libros/501"),
            fila("un cambio del agente en paradas durante una tarea sobre libros", "2026-11-16T14:00:00Z", "paradas/501"),
            fila("algo que el agente borró en prestamos", "2026-11-17T15:00:00Z", "prestamos/501", "borrar"),
            fila("algo que el agente creó en socios", "2026-11-19T16:00:00Z", "socios/501", "crear"),
            fila("un cambio justo cuando termina la tarea («hasta» no entra)", "2026-11-18T14:00:00Z", "libros/501"),
            fila("un cambio justo cuando empieza la tarea («desde» entra)", "2026-11-18T13:00:00Z", "libros/501"),
            fila("un cambio del agente en lo que nombra su tarea y a su hora", "2026-11-20T15:59:59Z", "paradas/501"),
            fila("un cambio hecho por una persona", "2026-11-19T14:00:00Z", "socios/501", actor="rocio"),
            fila("un cambio en el primer segundo del período", texto(desde), "socios/501"),
            fila("un cambio al final del período", texto(ultimo), "socios/501"),
        ]
    if nombre == "h2":
        def fila(que, hora, equipo, resultado="éxito", actor="pasante"):
            return que, dict(hora=hora, fuente="ingresos", equipo=equipo, actor=actor, accion="ingreso", objeto=None, resultado=resultado)
        return [
            *(fila(f"un ingreso de pasante en {equipo}", f"2026-11-{dia}T{reloj}:10:00Z", equipo) for equipo, dia, reloj in (
                ("archivos", 17, 23), ("bibliobus", 18, 23), ("catalogo", 19, 13), ("puesto-1", 21, 3), ("puesto-2", 22, 13))),
            fila("un intento fallido de pasante", "2026-11-20T13:10:00Z", "puesto-1", "fallo"),
            fila("un ingreso de pasante en el primer segundo del período", texto(desde), "bibliobus"),
            fila("un ingreso de pasante al final del período", texto(ultimo), "archivos"),
            fila("un ingreso de otra cuenta", "2026-11-19T13:11:00Z", "puesto-1", actor="tomas"),
        ]

    def fila(que, hora, objeto):
        return que, dict(hora=texto(hora), fuente="flujos", equipo="router", actor=None, accion="conexión", objeto=objeto, resultado=None)
    return [
        fila("una conexión con un destino que no está en la lista", desde + timedelta(hours=50, minutes=7), "198.51.100.9:443"),
        fila("una conexión con una dirección de la lista y otro puerto", desde + timedelta(hours=77, minutes=7), "198.51.100.22:8443"),
        fila("una conexión con otro destino en el primer segundo del período", desde, "203.0.113.7:443"),
        fila("una conexión con otro destino al final del período", ultimo, "203.0.113.7:443"),
        fila("una conexión con un destino de la lista", desde + timedelta(hours=60, minutes=7), "198.51.100.22:443"),
    ]


def probar_consulta(nombre, ruta, consulta, desde, hasta):
    """Corre la consulta sobre los registros y sobre copias con una fila de más. Devuelve lo que salió y la clase de cada fila."""
    con = copia(ruta)
    tareas = [dict(zip(("objetos", "desde", "hasta"), f)) for f in con.execute("SELECT objetos, desde, hasta FROM tareas")]
    destinos = {f[0] for f in con.execute("SELECT destino FROM destinos")}
    todos = eventos(con)
    clases = {i: CLASES[nombre](e, tareas, destinos) for i, e in todos.items()}
    salieron = encontrados(copia(ruta), consulta)
    desconocidos = salieron - set(todos)
    if desconocidos:
        raise Falta(f"la columna id de tu consulta no trae ids de eventos: {sorted(desconocidos)[0]}")
    sobran = sorted(i for i in salieron if clases[i] == "no")
    if sobran:
        raise Falta(f"tu consulta trae filas que no son de la sospecha, por ejemplo {sobran[0]}. ¿Qué condición le falta?")
    faltan = [i for i, c in clases.items() if c == "si" and i not in salieron]
    if faltan:
        raise Falta(f"a tu consulta se le escapan filas que apoyan la sospecha ({len(faltan)}). Releé las dos primeras líneas de la ficha")
    for que, datos in pruebas(nombre, desde, hasta):
        e = dict(id="prueba.log:1", hora_llegada=datos["hora"], en_nombre_de=None, origen=None, original="prueba", repite=None, **datos)
        con.execute(f"INSERT INTO eventos ({','.join(e)}) VALUES ({','.join('?' * len(e))})", list(e.values()))
        salio = "prueba.log:1" in encontrados(con, consulta)
        con.execute("DELETE FROM eventos WHERE id = 'prueba.log:1'")
        espera = CLASES[nombre](e, tareas, destinos)
        if espera == "si" and not salio:
            raise Falta(f"prueba de control: agregué {que} ({datos['hora']}) y tu consulta no lo encontró")
        if espera == "no" and salio:
            raise Falta(f"prueba de control: agregué {que} ({datos['hora']}) y tu consulta lo trajo; no es de la sospecha")
    return salieron, clases


def senales(ruta, fuente, equipos, desde, hasta):
    """Cuántas señales hay, cuántas tendría que haber y qué tramos faltan."""
    con = copia(ruta)
    hora = desde if desde == desde.replace(minute=0, second=0) else desde.replace(minute=0, second=0) + timedelta(hours=1)
    horas = []
    while hora < hasta:
        horas.append(hora)
        hora += timedelta(hours=1)
    hay, tramos = 0, set()
    for equipo in equipos:
        tiene = {f[0] for f in con.execute(
            "SELECT substr(hora, 1, 13) FROM eventos WHERE fuente = ? AND equipo = ? AND accion = 'señal'", (fuente, equipo))}
        faltan = [h for h in horas if texto(h)[:13] not in tiene]
        hay += len(horas) - len(faltan)
        for h in faltan:
            if h - timedelta(hours=1) not in faltan:
                fin = h
                while fin in faltan:
                    fin += timedelta(hours=1)
                tramos.add((h, fin))
    return hay, len(horas) * len(equipos), tramos


def revisar_antes(campos, caso):
    faltan = [c for c in ANTES if not campos.get(c)]
    if faltan:
        raise Falta("falta completar: " + ", ".join(faltan))
    periodo(campos, caso)


def equipos_de(campos):
    return set(re.findall(r"archivos|bibliobus|catalogo|puesto-1|puesto-2|router|agentes", plano(campos.get("equipos", ""))))


def fuentes_de(campos):
    return set(re.findall(r"ingresos|flujos|base|agente|ninguna|none", plano(campos.get("fuente", "")))) - {"none"}


def revisar_senales(campos, ruta, fuente, equipos, desde, hasta):
    hay, tendria, tramos = senales(ruta, fuente, equipos, desde, hasta)
    numeros = [int(n) for n in re.findall(r"\d+", campos.get("senales", ""))]
    if len(numeros) != 2:
        raise Falta("senales: van dos números, las que hay y las que tendría que haber, por ejemplo «20 de 24»")
    if numeros != [hay, tendria]:
        raise Falta("senales: esos números no salen. Contá las de tu fuente, tus equipos y tu período; tendría que haber una por hora y por equipo")
    texto = campos.get("huecos", "")
    if not texto:
        raise Falta("huecos: escribí «ninguno», o desde qué hora y hasta qué hora falta")
    horas = [leer_hora(h) for h in re.findall(HORA, texto)]
    if not tramos:
        if horas or plano(texto) not in NADA:
            raise Falta("huecos: en tu fuente, tus equipos y tu período no falta ninguna señal. Si viste un hueco, ¿es de otra fuente?")
    elif not horas:
        raise Falta("huecos: faltan señales, y la ficha no dice desde qué hora y hasta qué hora")
    elif len(horas) % 2 or set(zip(horas[::2], horas[1::2])) != tramos:
        raise Falta("huecos: revisá las horas. Un hueco va desde la primera señal que falta hasta la próxima que está")
    return tramos


def revisar_despues(nombre, campos, consulta, ruta, caso):
    revisar_antes(campos, caso)
    desde, hasta = periodo(campos, caso)
    resultado = RESULTADOS.get(plano(campos.get("resultado", "")))
    if not resultado:
        raise Falta("resultado: va «aparece», «no aparece» o «no se puede ver»")
    fuentes, equipos = fuentes_de(campos), equipos_de(campos)
    if nombre == "h3":
        columnas, salida = filas(copia(ruta), consulta)
        if resultado != "no se puede ver":
            raise Falta("resultado: antes de decidir, mirá en la ficha de fuentes y en las acciones de cada fuente si alguna anota lo que buscás")
        if not salida:
            raise Falta("la consulta de esta ficha tiene que mostrar qué acciones guarda cada fuente. Cero filas no muestra nada")
        if not campos.get("haria_falta"):
            raise Falta("haria_falta: escribí qué registro contestaría la pregunta")
        if "ninguna" not in fuentes:
            if not fuentes or not equipos:
                raise Falta("fuente y equipos: escribí dónde esperabas verlo, o «ninguna»")
            if len(fuentes) == 1 and equipos <= {"catalogo"}:
                revisar_senales(campos, ruta, next(iter(fuentes)), equipos, desde, hasta)
    else:
        if caso["fuente"] not in fuentes:
            raise Falta("fuente: ¿cuál de las cuatro guarda esa acción?")
        if equipos != caso["equipos"]:
            raise Falta("equipos: revisá qué equipos mandan esa fuente y cuáles nombra la sospecha")
        salieron, clases = probar_consulta(nombre, ruta, consulta, desde, hasta)
        tramos = revisar_senales(campos, ruta, caso["fuente"], equipos, desde, hasta)
        busca = {i for i, c in clases.items() if c == "si"}
        citas = {f"{f}.log:{int(n)}" for f, n in re.findall(r"(ingresos|flujos|base|agente)\.log:(\d+)", campos.get("encontrado", "").lower())}
        if salieron and resultado != "aparece":
            raise Falta("resultado: tu consulta trajo filas de la sospecha")
        if not salieron and resultado == "aparece":
            raise Falta("resultado: tu consulta no trajo ninguna fila")
        if not salieron and resultado == "no se puede ver" and not tramos:
            raise Falta("resultado: esa fuente guarda la acción y no le falta ninguna señal. Entonces la búsqueda contesta")
        if citas - set(clases):
            raise Falta(f"encontrado: {sorted(citas - set(clases))[0]} no existe")
        if any(clases[c] == "no" for c in citas):
            raise Falta("encontrado: " + ", ".join(sorted(c for c in citas if clases[c] == "no")) + " no apoya la sospecha")
        if busca - citas:
            raise Falta(f"encontrado: citá el id de cada fila que la apoya. Faltan {len(busca - citas)}")
        if not salieron and not campos.get("encontrado"):
            raise Falta("encontrado: escribí «nada»")
    if not campos.get("no_demuestra"):
        raise Falta("no_demuestra: escribí qué no queda probado")
    return resultado


def revisar_cambios(nombre, campos, carpeta):
    guardada = carpeta / "antes" / f"{nombre}.sql"
    if nombre == "otra":
        return
    if not guardada.is_file():
        raise Falta("falta guardar lo que escribiste antes de buscar: bash check.sh antes")
    primero = leer_ficha(guardada)[0]
    distintos = [c for c in ANTES if plano(campos.get(c, "")) != plano(primero.get(c, ""))]
    if distintos and plano(campos.get("cambios", "")) in NADA:
        raise Falta(f"cambios: después de buscar cambiaste {', '.join(distintos)}. Está permitido; escribí qué y por qué")


def main():
    que, carpeta = sys.argv[1], Path(sys.argv[2])
    nombres = {"antes": ["h1", "h2", "h3"], "todo": ["h1", "h2", "h3", "otra"], "otra": ["otra"]}.get(que, [f"h{que}"])
    mal = False
    for nombre in nombres:
        ficha, caso = carpeta / f"{nombre}.sql", CASOS[nombre]
        try:
            if not ficha.is_file():
                raise Falta(f"no encuentro {ficha}")
            campos, consulta = leer_ficha(ficha)
            if que == "antes":
                revisar_antes(campos, caso)
                print(f"bien   {nombre}: están todos los campos de antes de buscar.")
            else:
                resultado = revisar_despues(nombre, campos, consulta, carpeta / caso["base"], caso)
                revisar_cambios(nombre, campos, carpeta)
                print(f"bien   {nombre}: «{resultado}» se sostiene con tu consulta, tu período y tus equipos.")
        except Falta as error:
            mal = True
            print(f"MIRAR  {nombre}: {error}.")
    if que == "antes" and not mal:
        guardadas = carpeta / "antes"
        if guardadas.exists():
            print(f"Lo que escribiste antes de buscar ya estaba guardado en {guardadas}/. No lo cambié.")
        else:
            guardadas.mkdir()
            for nombre in nombres:
                shutil.copy(carpeta / f"{nombre}.sql", guardadas)
            print(f"Guardé una copia en {guardadas}/. Ahora sí, a buscar.")
    if not mal:
        print("Los textos libres no los leo: revisalos con la solución.")
    sys.exit(mal)


if __name__ == "__main__":
    main()
