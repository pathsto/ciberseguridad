#!/usr/bin/env python3
"""Laboratorio de la clase 14 de Detección: escalar y traspasar un caso.

Uso:
  python3 traspaso.py preparar [en]       crea trabajo/ con los archivos para completar
  python3 traspaso.py criterios           muestra los criterios de la biblioteca, después de escribir los tuyos
  python3 traspaso.py casos               muestra los seis casos
  python3 traspaso.py pausar HH:MM        cuántas fichas habría leído el agente si se lo pausaba a esa hora
  python3 traspaso.py bitacora            muestra tus apuntes del caso E, con su número de línea
  python3 traspaso.py consulta "SELECT…"  consulta los registros del 10 de marzo, en la tabla eventos
  python3 traspaso.py cerrar              deja en trabajo/para-rocio/ la nota y las líneas que cita, y hace las preguntas

No usa la red ni cambia los registros. Sale con 0 si pudo, con 1 si falta algo tuyo y con 2 si algo no se pudo leer.
"""
import re
import sqlite3
import sys
import unicodedata
from datetime import datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO, REGISTROS, TEXTOS = AQUI / "trabajo", AQUI / "registros", AQUI / "textos"
FUENTES = ("permisos", "agente", "lecturas", "flujos")
PERSONAS = ("irene", "tomas", "rocio")
ID = re.compile(r"\b(permisos|agente|lecturas|flujos|bitacora)(?:\.en)?\.(?:log|txt):(\d+)", re.I)
# Nombre de cada parte de la nota: el que se usa adentro, el de la plantilla en español y el de la plantilla en inglés.
PARTES = (("sabe", "se sabe", "known"), ("nosabe", "no se sabe", "not known"), ("hizo", "se hizo", "done"),
          ("notocar", "no tocar", "do not touch"), ("paso", "próximo paso", "next step"),
          ("responsable", "responsable", "responsible"), ("revision", "revisión", "review"))


class NoSeLee(Exception):
    """Algo no está o no se entiende. El mensaje dice qué hacer."""


def en_ingles():
    marca = TRABAJO / "idioma.txt"
    return marca.exists() and marca.read_text(encoding="utf-8").strip() == "en"


def di(es, en):
    return en if en_ingles() else es


def sin_tildes(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if not unicodedata.combining(c))


def leer(ruta):
    if not ruta.exists():
        raise NoSeLee(di(f"No encuentro {ruta.relative_to(AQUI)}. ¿Corriste «preparar»?",
                         f"I can't find {ruta.relative_to(AQUI)}. Did you run «preparar»?"))
    datos = ruta.read_bytes()
    try:
        return datos.decode("utf-8-sig")
    except UnicodeDecodeError:
        return datos.decode("cp1252", errors="replace")


def texto_de(nombre):
    return leer(TEXTOS / (nombre + (".en" if en_ingles() else "") + ".txt")).rstrip()


def renglones(texto):
    """Los renglones escritos, sin los vacíos ni los que empiezan con #."""
    return [r.strip() for r in texto.splitlines() if r.strip() and not r.strip().startswith("#")]


def lineas_de(fuente):
    if fuente == "bitacora":
        nombre = "bitacora.en.txt" if en_ingles() else "bitacora.txt"
    else:
        nombre = fuente + ".log"
    return leer(REGISTROS / nombre).splitlines()


# --- La nota -----------------------------------------------------------------

def nota(ruta=None):
    """La nota, partida: {parte: texto}. Los títulos van entre corchetes, en cualquiera de los dos idiomas."""
    titulos = {sin_tildes(n): clave for clave, es, en in PARTES for n in (es, en)}
    partes, actual = {}, None
    for renglon in leer(ruta or TRABAJO / "nota.txt").splitlines():
        r = renglon.strip()
        titulo = re.fullmatch(r"\[\s*(.*?)\s*\]:?", r)
        if titulo:
            actual = titulos.get(sin_tildes(titulo.group(1)))
            if actual is None:
                raise NoSeLee(di(f"La nota tiene un título que no conozco: {r}", f"The note has a heading I don't know: {r}"))
            partes.setdefault(actual, "")
        elif actual and r and not r.startswith("#"):
            partes[actual] += renglon.rstrip() + "\n"
    return partes


def citas(texto):
    """Los identificadores que aparecen en un texto: [("lecturas", 25), …], sin repetir."""
    return list(dict.fromkeys((f.lower(), int(n)) for f, n in ID.findall(texto)))


def linea(cita):
    fuente, numero = cita
    todas = lineas_de(fuente)
    return todas[numero - 1] if 1 <= numero <= len(todas) else None


def nombre(cita):
    return f"{cita[0]}.{'txt' if cita[0] == 'bitacora' else 'log'}:{cita[1]}"


# --- La tabla eventos --------------------------------------------------------

def base():
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE eventos (id TEXT PRIMARY KEY, hora TEXT, hora_llegada TEXT, fuente TEXT, equipo TEXT, actor TEXT,"
                " en_nombre_de TEXT, accion TEXT, objeto TEXT, resultado TEXT, origen TEXT, original TEXT, repite TEXT)")
    for fuente in FUENTES:
        vistas = {}
        for n, original in enumerate(lineas_de(fuente), 1):
            campos = dict(re.findall(r'(\w+)=("[^"]*"|\S+)', original))
            quien = f"{fuente}.log:{n}"
            igual = re.sub(r" llega=\S+", "", original)
            con.execute("INSERT INTO eventos VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                quien, original.split()[0], campos.get("llega"), fuente, campos.get("equipo"), campos.get("cuenta"),
                campos.get("permiso"), campos.get("accion"), campos.get("objeto"), campos.get("resultado"),
                campos.get("origen"), original, vistas.get(igual)))
            vistas.setdefault(igual, quien)
    con.commit()
    con.execute("PRAGMA query_only = ON")
    return con


def tabla(cabeza, filas):
    filas = [["NULL" if c is None else str(c) for c in f] for f in filas]
    anchos = [max(len(f[i]) for f in [cabeza] + filas) for i in range(len(cabeza))]
    armar = lambda f: "  ".join(c.ljust(a) for c, a in zip(f, anchos)).rstrip()
    return "\n".join([armar(cabeza)] + [armar(f) for f in filas] + [
        di(f"({len(filas)} fila{'s' * (len(filas) != 1)})", f"({len(filas)} row{'s' * (len(filas) != 1)})")])


def consulta(sql):
    try:
        cursor = base().execute(sql)
        filas = cursor.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as e:
        raise NoSeLee(di(f"SQLite no pudo con la consulta: {e}", f"SQLite couldn't run the query: {e}"))
    if cursor.description is None:
        raise NoSeLee(di("Eso no es una consulta: empezá con SELECT.", "That isn't a query: start with SELECT."))
    return tabla([d[0] for d in cursor.description], filas)


# --- Los pasos ---------------------------------------------------------------

PLANTILLAS = {
    "criterios.txt": ("""# Tus criterios para escalar, antes de ver los casos.
# Un renglón por tema: qué tiene que pasar, una flecha y a quién llamás (irene, tomas o rocio).
# Ejemplo de otra organización: tiempo: 90 minutos de trabajo sin saber qué pasó -> marta
daño:
cuentas:
tiempo:
decisión:
""", """# Your criteria for escalating, before seeing the cases.
# One line per topic: what has to happen, an arrow and who you call (irene, tomas or rocio).
# Example from another organization: time: 90 minutes of work without knowing what happened -> marta
damage:
accounts:
time:
decision:
"""),
    "casos.csv": ("""caso,escalar,criterios,a_quien,pausar,motivo
A,,,,,
B,,,,,
C,,,,,
D,,,,,
E,,,,,
F,,,,,
""",) * 2,
    "nota.txt": ("""# Nota de traspaso del caso E, alerta AL-52. Escrita el miércoles 10 de marzo de 2027, 20:45 UTC.
# Los renglones que empiezan con # no cuentan. Un hecho por renglón, y cada uno con su línea: lecturas.log:1

[se sabe]

[no se sabe]

[se hizo]

[no tocar]

[próximo paso]

[responsable]

[revisión]
""", """# Handover note for case E, alert AL-52. Written on Wednesday 10 March 2027, 20:45 UTC.
# Lines starting with # don't count. One fact per line, each with its log line: lecturas.log:1

[known]

[not known]

[done]

[do not touch]

[next step]

[responsible]

[review]
"""),
    "respuestas.txt": ("".join(f"{n}: \n" for n in range(1, 9)),) * 2,
}


def preparar(idioma="es"):
    if idioma not in ("es", "en"):
        raise NoSeLee("Va «preparar» o «preparar en».")
    if TRABAJO.exists():
        raise NoSeLee(di("Ya existe trabajo/. No lo piso: si querés empezar de nuevo, cambiale el nombre.",
                         "trabajo/ already exists. I won't overwrite it: to start again, rename it."))
    TRABAJO.mkdir()
    (TRABAJO / "idioma.txt").write_text(idioma + "\n", encoding="utf-8")
    for archivo, versiones in PLANTILLAS.items():
        (TRABAJO / archivo).write_text(versiones[idioma == "en"], encoding="utf-8")
    return di("Listo: completá los archivos de trabajo/ a medida que la práctica los pide.",
              "Ready: complete the files in trabajo/ as the practice asks for them.")


def criterios():
    import revisar
    fallas = revisar.criterios()
    if fallas:
        raise NoSeLee("\n".join(fallas + [di("Primero los tuyos: después se comparan.", "Yours first: then you compare them.")]))
    return texto_de("criterios")


def pausar(reloj):
    m = re.fullmatch(r"(\d\d):(\d\d)", reloj)
    if not m or not (14, 21) <= (int(m.group(1)), int(m.group(2))) <= (15, 59):
        raise NoSeLee(di("Va una hora entre 14:21 y 15:59, por ejemplo 14:33.", "Give a time between 14:21 and 15:59, such as 14:33."))
    # El ritmo real: una ficha cada tres segundos y medio desde las 14:21:08, hasta terminar las 900.
    # Se cuenta hasta el segundo 42 de ese minuto, como la pausa de verdad.
    empezo = datetime(2027, 3, 10, 14, 21, 8)
    corte = datetime(2027, 3, 10, int(m.group(1)), int(m.group(2)), 42)
    leidas = min(900, int((corte - empezo).total_seconds() / 3.5) + 1)
    fin = empezo + timedelta(seconds=int(3.5 * 899))
    return di(f"Con la pausa a las {reloj}: {leidas} fichas leídas de 900. Sin pausa, terminaba a las {fin:%H:%M}.",
              f"With the pause at {reloj}: {leidas} records read out of 900. Without a pause, it would have finished at {fin:%H:%M}.")


def bitacora():
    return "\n".join(f"bitacora.txt:{n}  {r}" for n, r in enumerate(lineas_de("bitacora"), 1))


def cerrar():
    import revisar
    fallas = revisar.nota_completa()
    if fallas:
        raise NoSeLee("\n".join(fallas))
    destino = TRABAJO / "para-rocio"
    destino.mkdir(exist_ok=True)
    texto = leer(TRABAJO / "nota.txt")
    # Los renglones con # son de la plantilla: no viajan con la nota.
    limpia = "\n".join(r for r in texto.splitlines() if not r.lstrip().startswith("#")).strip() + "\n"
    (destino / "nota.txt").write_text(limpia, encoding="utf-8")
    pares = [f"{nombre(c)}  {linea(c)}" for c in citas(limpia)]
    (destino / "lineas.txt").write_text("\n".join(pares) + "\n", encoding="utf-8")
    return di(f"trabajo/para-rocio/ tiene la nota y {len(pares)} líneas citadas. Cerrá todo lo demás.\n\n",
              f"trabajo/para-rocio/ holds the note and {len(pares)} cited lines. Close everything else.\n\n") + texto_de("preguntas")


def main(args):
    ordenes = {"preparar": (preparar, (0, 1)), "criterios": (criterios, (0,)), "casos": (lambda: texto_de("casos"), (0,)),
               "pausar": (pausar, (1,)), "bitacora": (bitacora, (0,)), "consulta": (consulta, (1,)), "cerrar": (cerrar, (0,))}
    if not args or args[0] not in ordenes or len(args) - 1 not in ordenes[args[0]][1]:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        if args[0] != "preparar" and not TRABAJO.exists():
            raise NoSeLee("No encuentro trabajo/. Corré primero: python3 traspaso.py preparar")
        if args[0] == "casos" and not (TRABAJO / "criterios-vistos.txt").exists():
            print(di("Primero escribí tus criterios y miralos junto a los de la biblioteca: python3 traspaso.py criterios",
                     "First write your criteria and look at them next to the library's: python3 traspaso.py criterios"), file=sys.stderr)
            return 1
        print(ordenes[args[0]][0](*args[1:]))
        if args[0] == "criterios":
            # Queda una copia de lo que escribiste antes de ver los casos.
            (TRABAJO / "criterios-vistos.txt").write_text(leer(TRABAJO / "criterios.txt"), encoding="utf-8")
    except NoSeLee as e:
        print(e, file=sys.stderr)
        return 1 if args[0] in ("criterios", "cerrar") else 2
    return 0


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    import traspaso  # el mismo módulo que usa revisar.py, para compartir NoSeLee
    sys.exit(traspaso.main(sys.argv[1:]))
