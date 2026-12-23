#!/usr/bin/env python3
"""Laboratorio de la clase 8 de Detección: qué se vería y qué no.

Uso:
  python3 cobertura.py preparar              crea trabajo/ con la base y los archivos para completar
  python3 cobertura.py tabla <nombre>        muestra una tabla (hipotesis, alcance, reglas, pruebas, eventos...)
  python3 cobertura.py consulta <archivo>    corre una consulta y muestra las filas
  python3 cobertura.py ensayar               corre R1.sql sobre un ensayo de cada forma de H01
  python3 cobertura.py quitar <equipo>       borra los registros de ese equipo en una copia y vuelve a armar tu tabla
  python3 cobertura.py resumen               cuenta tu tabla por hipótesis y por forma
  python3 cobertura.py simular <T..> <T..>   hace esos trabajos en una copia y muestra qué cambia

Todo lee trabajo/cobertura.db sin cambiarla. quitar, resumen y simular usan tu consulta, trabajo/cobertura.sql.
Sale con 0 si pudo hacer lo pedido y con 2 si algo no se pudo leer.
"""
import sqlite3
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
ESTADOS = ("sin dato", "con dato y sin regla", "con regla sin probar", "probada")
FORMATO = "%Y-%m-%dT%H:%M:%SZ"

A_MANO = ("H01", "H06", "H08")

# horas de trabajo, qué es y qué cambia si sale bien.
TRABAJOS = {
    "T1": (3, "probar R1 en puesto-2, puesto-3 y movil-1"),
    "T2": (4, "que movil-3 mande sus ingresos"),
    "T3": (5, "escribir una regla para H07 y probarla en catalogo"),
    "T4": (5, "que respaldo mande lo que se lee y se cambia en su base"),
    "T5": (7, "escribir una regla para H09 y probarla donde actúa el agente"),
    "T6": (4, "escribir una regla para H10 y probarla en los tres servidores"),
    "T7": (6, "escribir una regla para H01 «a-la-primera» y probarla en los cuatro equipos donde R1 está probada"),
}


class NoSeLee(Exception):
    pass


# --- Los datos ---------------------------------------------------------------

def crear_eventos(base):
    """Cincuenta y una horas de registros, desde el 8 de diciembre. Siempre salen iguales."""
    completos = [("ingresos", e) for e in ("catalogo", "archivos", "respaldo", "puesto-1", "puesto-2", "puesto-3",
                                           "movil-1", "movil-2")]
    completos += [("flujos", e) for e in ("catalogo", "archivos", "respaldo", "puesto-1", "puesto-2", "puesto-3")]
    completos += [("base", "catalogo")]
    completos += [("agente", e) for e in ("catalogo", "puesto-1", "puesto-2", "puesto-3")]
    inicio = datetime(2026, 12, 8)
    cuentas = {"puesto-1": "mostrador", "puesto-2": "irene", "puesto-3": "rocio", "movil-1": "mostrador",
               "movil-2": "mostrador", "catalogo": "tomas", "archivos": "copias", "respaldo": "copias"}
    direcciones = {"catalogo": "10.4.1.10", "archivos": "10.4.1.11", "respaldo": "10.4.1.12", "puesto-1": "10.4.1.21",
                   "puesto-2": "10.4.1.22", "puesto-3": "10.4.1.23", "movil-1": "10.4.1.31", "movil-2": "10.4.1.32"}
    filas, numero = [], Counter()

    def sumar(fuente, equipo, hora, accion, actor=None, objeto=None, resultado=None, llegada=None, por=None, repite=None,
              origen=None):
        numero[fuente] += 1
        llegada = llegada or hora + timedelta(seconds=4)
        original = " ".join(str(d) for d in (hora.strftime(FORMATO), equipo, actor or "-", accion, objeto or "-",
                                             resultado or "-", f"desde={origen}" if origen else "-"))
        clave = f"{fuente}.log:{numero[fuente]}"
        filas.append((clave, hora.strftime(FORMATO), llegada.strftime(FORMATO), fuente, equipo, actor, por, accion,
                      objeto, resultado, origen, original, repite))
        return clave

    for n in range(51):
        hora = inicio + timedelta(hours=n)
        abierto = 11 <= hora.hour < 20
        for fuente, equipo in completos:
            if (fuente, equipo) == ("agente", "puesto-3") and n >= 15:
                continue  # dejó de mandar el 8 a las 15
            if (fuente, equipo) == ("ingresos", "movil-2") and n == 37:
                continue  # le falta una hora del 9
            llegada = None
            if (fuente, equipo) == ("ingresos", "movil-1") and 42 <= n < 48:
                llegada = datetime(2026, 12, 10, 1, 30)  # un lote que llegó tarde
            clave = sumar(fuente, equipo, hora, "señal", llegada=llegada)
            if (fuente, equipo) == ("ingresos", "movil-2") and n == 30:
                sumar(fuente, equipo, hora, "señal", llegada=hora + timedelta(minutes=9), repite=clave)
            un_rato = hora + timedelta(minutes=7 + n % 40)
            if fuente == "ingresos" and hora.hour == (11 if equipo in ("puesto-1", "movil-1", "movil-2") else 12):
                sumar(fuente, equipo, un_rato, "ingreso", cuentas[equipo], resultado="éxito", llegada=llegada,
                      origen=direcciones[equipo])
            elif fuente == "base" and abierto:
                sumar(fuente, equipo, un_rato, "leer" if hora.hour % 2 else "cambiar", "mostrador", "prestamos", "éxito")
            elif fuente == "agente" and abierto and hora.hour % 3 == 0:
                sumar(fuente, equipo, un_rato, "leer", "asistente-catalogo", "fichas", "éxito", por="irene")
            elif fuente == "flujos" and abierto and hora.hour % 4 == 0:
                sumar(fuente, equipo, un_rato, "conexión", None, "proveedor-de-libros", "éxito",
                      origen=direcciones[equipo])
    base.executemany(f"INSERT INTO eventos VALUES ({', '.join('?' * 13)})", filas)


def base_de_la_clase(destino=":memory:"):
    base = sqlite3.connect(str(destino))
    base.executescript((AQUI / "datos.sql").read_text(encoding="utf-8"))
    crear_eventos(base)
    base.commit()
    return base


def abrir(copia=False):
    """La base de trabajo/, de solo lectura. Con copia, otra igual en memoria que sí se puede cambiar."""
    ruta = TRABAJO / "cobertura.db"
    if not ruta.is_file():
        raise NoSeLee("No encuentro trabajo/cobertura.db. Empezá con: bash preparar.sh")
    base = sqlite3.connect(str(ruta))
    if not copia:
        return base
    otra = sqlite3.connect(":memory:")
    base.backup(otra)
    base.close()
    return otra


def agregar_senales(base, fuente, equipo):
    """Suma una señal por hora del período para esa fuente de ese equipo."""
    desde, hasta = base.execute("SELECT desde, hasta FROM periodo").fetchone()
    hora, fin, n = datetime.strptime(desde, FORMATO), datetime.strptime(hasta, FORMATO), 0
    while hora < fin:
        texto = hora.strftime(FORMATO)
        base.execute("INSERT INTO eventos (id, hora, hora_llegada, fuente, equipo, accion) VALUES (?, ?, ?, ?, ?, 'señal')",
                     (f"{fuente}-nuevo-{equipo}.log:{n + 1}", texto, texto, fuente, equipo))
        hora, n = hora + timedelta(hours=1), n + 1


def hacer_trabajo(base, trabajo):
    """Deja la base como quedaría si el trabajo sale bien."""
    def probar(regla, version, forma, equipos):
        for equipo in equipos:
            base.execute("INSERT INTO pruebas VALUES (?, '2026-12-11', ?, ?, ?, ?, 'avisa', 'avisa')",
                         (f"{trabajo}-{equipo}", regla, version, equipo, forma))

    def regla(nombre, hipotesis, que_busca):
        base.execute("INSERT INTO reglas VALUES (?, 1, ?, ?)", (nombre, hipotesis, que_busca))

    if trabajo == "T1":
        probar("R1", 2, "intentos", ("puesto-2", "puesto-3", "movil-1"))
    elif trabajo == "T2":
        agregar_senales(base, "ingresos", "movil-3")
    elif trabajo == "T3":
        regla("R7", "H07", "lectura de toda la tabla de lectores")
        probar("R7", 1, "de-una-vez", ("catalogo",))
    elif trabajo == "T4":
        agregar_senales(base, "base", "respaldo")
    elif trabajo == "T5":
        regla("R8", "H09", "acción que nadie pidió, después de leer un texto ajeno")
        probar("R8", 1, "en-un-archivo", ("catalogo", "puesto-1", "puesto-2"))
    elif trabajo == "T6":
        regla("R9", "H10", "borrado de copias")
        probar("R9", 1, "borrar", ("catalogo", "archivos", "respaldo"))
    elif trabajo == "T7":
        regla("R10", "H01", "ingreso correcto en un equipo o a una hora sin antecedentes para esa cuenta")
        probar("R10", 1, "a-la-primera", ("catalogo", "archivos", "respaldo", "puesto-1"))


# --- Las consultas -----------------------------------------------------------

def leer_consulta(ruta):
    try:
        texto = Path(ruta).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        raise NoSeLee(f"No se pudo leer el archivo: {error}")
    if not any(linea.split("--")[0].strip() for linea in texto.splitlines()):
        raise NoSeLee(f"{ruta} todavía no tiene una consulta.")
    return texto


def correr(base, texto):
    """Devuelve los nombres de las columnas y las filas. No deja cambiar la base."""
    base.execute("PRAGMA query_only = ON")
    try:
        cursor = base.execute(texto)
        filas = cursor.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as error:
        raise NoSeLee(f"SQLite no pudo correr la consulta: {error}")
    finally:
        base.execute("PRAGMA query_only = OFF")
    if cursor.description is None:
        raise NoSeLee("Eso no es una consulta: no devuelve filas.")
    return [columna[0] for columna in cursor.description], filas


EN_INGLES = {"no data": "sin dato", "data and no rule": "con dato y sin regla", "data no rule": "con dato y sin regla",
             "data but no rule": "con dato y sin regla", "rule untested": "con regla sin probar",
             "untested rule": "con regla sin probar", "rule not tested": "con regla sin probar",
             "rule and untested": "con regla sin probar", "tested": "probada"}


def estado_normal(texto):
    """Acepta mayúsculas, comas, guiones bajos y los nombres en inglés de la clase."""
    limpio = " ".join(str(texto).lower().replace(",", " ").replace("_", " ").split())
    return EN_INGLES.get(limpio, {"con dato sin regla": "con dato y sin regla",
                                  "con regla y sin probar": "con regla sin probar"}.get(limpio, limpio))


def tabla_de(base, texto):
    """Corre la consulta de quien estudia y devuelve las filas (hipotesis, equipo, estado)."""
    columnas, filas = correr(base, texto)
    if len(columnas) < 3:
        raise NoSeLee(f"La tabla necesita tres columnas (hipotesis, equipo, estado) y salieron {len(columnas)}.")
    return [(str(f[0]).strip().upper(), str(f[1]).strip().lower(), estado_normal(f[2])) for f in filas]


def mostrar(columnas, filas, tope=None):
    textos = [["NULL" if dato is None else str(dato) for dato in fila] for fila in filas[:tope]]
    anchos = [max(map(len, columna)) for columna in zip(columnas, *textos)]
    for fila in (columnas, ["-" * ancho for ancho in anchos], *textos):
        print(" | ".join(dato.ljust(ancho) for dato, ancho in zip(fila, anchos)).rstrip())
    print(f"({len(filas)} {'fila' if len(filas) == 1 else 'filas'}"
          + (f"; se muestran {tope})" if tope and len(filas) > tope else ")"))


def mi_tabla(base):
    return tabla_de(base, leer_consulta(TRABAJO / "cobertura.sql"))


def cambios(antes, despues):
    """Muestra qué filas cambiaron de estado."""
    viejas, nuevas = {f[:2]: f[2] for f in antes}, {f[:2]: f[2] for f in despues}
    distintas = [(*fila, viejas.get(fila, "no estaba"), nuevas.get(fila, "ya no está"))
                 for fila in sorted(set(viejas) | set(nuevas)) if viejas.get(fila) != nuevas.get(fila)]
    if distintas:
        mostrar(("hipotesis", "equipo", "antes", "ahora"), distintas)
    else:
        print("No cambió ninguna fila.")
    a, b = Counter(f[2] for f in antes), Counter(f[2] for f in despues)
    for estado in ESTADOS:
        print(f"{estado}: {a[estado]} -> {b[estado]}")


def formas_vistas(base, filas):
    """Por hipótesis y forma, en cuántos equipos en estado «probada» hubo un aviso en la prueba de esa forma."""
    probadas = {f[:2] for f in filas if f[2] == "probada"}
    vistas = Counter()
    for hipotesis, forma, equipo in base.execute(
            "SELECT DISTINCT r.hipotesis, p.forma, p.equipo FROM pruebas AS p JOIN reglas AS r"
            " ON r.regla = p.regla AND r.version = p.version WHERE p.esperado = 'avisa' AND p.salio = 'avisa'"):
        vistas[hipotesis, forma] += (hipotesis, equipo) in probadas
    return [(h, f, vistas[h, f], sum(fila[0] == h for fila in filas))
            for h, f in base.execute("SELECT hipotesis, forma FROM formas ORDER BY hipotesis, rowid")]


# --- Los pedidos -------------------------------------------------------------

def preparar():
    if TRABAJO.exists():
        raise NoSeLee("Ya existe trabajo/ y no lo piso. Para empezar de nuevo, cambiale el nombre.")
    TRABAJO.mkdir()
    base = base_de_la_clase(TRABAJO / "cobertura.db")
    a_mano = base.execute("SELECT hipotesis, equipo FROM alcance WHERE hipotesis IN (?, ?, ?)"
                          " ORDER BY hipotesis, rowid", A_MANO).fetchall()
    base.close()
    (TRABAJO / "a-mano.csv").write_text(
        "hipotesis,equipo,estado\n" + "".join(f"{h},{e},\n" for h, e in a_mano), encoding="utf-8")
    (TRABAJO / "cobertura.sql").write_text(
        "-- Tu tabla de cobertura: hipotesis, equipo, estado.\n", encoding="utf-8")
    (TRABAJO / "decision.csv").write_text(
        "trabajo,decision,motivo,revisar\n" + "".join(f"{t},,,\n" for t in TRABAJOS), encoding="utf-8")
    print("Listo: trabajo/ tiene cobertura.db, a-mano.csv, cobertura.sql y decision.csv.")


def quitar(equipo):
    base = abrir(copia=True)
    equipos = [f[0] for f in base.execute("SELECT equipo FROM equipos ORDER BY rowid")]
    if equipo not in equipos:
        raise NoSeLee(f"No conozco «{equipo}». Los equipos son: {', '.join(equipos)}.")
    antes = mi_tabla(base)
    borradas = base.execute("DELETE FROM eventos WHERE equipo = ?", (equipo,)).rowcount
    print(f"En una copia, borré las {borradas} filas de {equipo} en eventos. Las reglas y las pruebas siguen igual.")
    cambios(antes, mi_tabla(base))


def resumen():
    base = abrir()
    filas = mi_tabla(base)
    cuenta = Counter((f[0], f[2]) for f in filas)
    hipotesis = sorted({f[0] for f in filas})
    mostrar(("hipotesis", "equipos", "probada", "sin probar", "sin regla", "sin dato"),
            [(h, sum(cuenta[h, e] for e in ESTADOS), *(cuenta[h, e] for e in reversed(ESTADOS))) for h in hipotesis]
            + [("total", len(filas), *(sum(f[2] == e for f in filas) for e in reversed(ESTADOS)))])
    print()
    mostrar(("hipotesis", "forma", "se ve en", "de"), formas_vistas(base, filas))


def simular(trabajos):
    for trabajo in trabajos:
        if trabajo not in TRABAJOS:
            raise NoSeLee(f"No conozco «{trabajo}». Los trabajos van de T1 a T7.")
    base = abrir(copia=True)
    antes = mi_tabla(base)
    formas_antes = formas_vistas(base, antes)
    horas = 0
    for trabajo in dict.fromkeys(trabajos):
        horas += TRABAJOS[trabajo][0]
        print(f"{trabajo} ({TRABAJOS[trabajo][0]} h): {TRABAJOS[trabajo][1]}")
        hacer_trabajo(base, trabajo)
    print(f"Son {horas} horas de 10. Así quedaría si todo sale bien:")
    despues = mi_tabla(base)
    cambios(antes, despues)
    for vieja, nueva in zip(formas_antes, formas_vistas(base, despues)):
        if vieja != nueva:
            print(f"{nueva[0]} «{nueva[1]}»: se veía en {vieja[2]} de {vieja[3]} equipos y ahora en {nueva[2]}.")


def main(args):
    if args == ["preparar"]:
        preparar()
    elif len(args) == 2 and args[0] == "tabla":
        base = abrir()
        tablas = [f[0] for f in base.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY rowid")]
        if args[1] not in tablas:
            raise NoSeLee(f"No conozco «{args[1]}». Las tablas son: {', '.join(tablas)}.")
        mostrar(*correr(base, f"SELECT * FROM {args[1]}"), tope=60)
    elif len(args) == 2 and args[0] == "consulta":
        mostrar(*correr(abrir(), leer_consulta(args[1])))
    elif args == ["ensayar"]:
        base = abrir()
        avisos = {fila[0] for fila in correr(base, leer_consulta(AQUI / "R1.sql"))[1]}
        for forma, que in base.execute("SELECT forma, que_se_hace FROM formas WHERE hipotesis = 'H01' ORDER BY rowid"):
            print(f"{forma:15} {'avisa' if forma in avisos else 'no avisa':9} {que}")
    elif len(args) == 2 and args[0] == "quitar":
        quitar(args[1])
    elif args == ["resumen"]:
        resumen()
    elif len(args) > 1 and args[0] == "simular":
        simular([a.upper() for a in args[1:]])
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    # En Windows la salida puede no ser UTF-8, y acá hay acentos.
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except NoSeLee as error:
        print(error, file=sys.stderr)
        sys.exit(2)
