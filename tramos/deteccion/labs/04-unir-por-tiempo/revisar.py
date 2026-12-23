"""Comprueba lo que escribiste en trabajo/. Tiene las respuestas: abrilo después de la parte 5.

No mira cómo está escrita una consulta. Hace la misma cuenta en Python, evento
por evento y sin SQL, y compara: primero con las dos bases de la clase y después
con otros registros, distintos en cada corrida.
"""
import random
import re
from datetime import datetime, timedelta

import taller
from taller import NoSeLee, TRABAJO

PARTES = ("a-mano", "por-hora", "regla", "a-tal-hora")
PLAZO, MINIMO = 600, 5
OTRAS_VUELTAS = 12
PALABRAS = {"avisa": "avisa", "alert": "avisa", "alerts": "avisa", "dudoso": "dudoso", "doubtful": "dudoso",
            "no": "no"}
FORMATO = "%Y-%m-%dT%H:%M:%SZ"


# --- La cuenta sin SQL -------------------------------------------------------

def leer(base):
    filas = base.execute("SELECT id, hora, hora_llegada, identidad, resultado, repite FROM ingresos").fetchall()
    return [(i, datetime.strptime(h, FORMATO), llego, quien, que, repite) for i, h, llego, quien, que, repite in filas]


def veredictos(ingresos, corte=None):
    """Para cada ingreso correcto: avisa, dudoso o no."""
    if corte is not None:
        ingresos = [fila for fila in ingresos if fila[2] <= corte]
    salida = {}
    for id_, hora, _, quien, resultado, repite in ingresos:
        if resultado != "éxito" or repite is not None:
            continue
        seguros = posibles = 0
        for _, otra, _, otro, que, copia in ingresos:
            if otro != quien or que != "fallo" or not 0 <= (hora - otra).total_seconds() <= PLAZO:
                continue
            posibles += 1
            if copia is None and otra < hora:
                seguros += 1
        salida[id_] = "avisa" if seguros >= MINIMO else "dudoso" if posibles >= MINIMO else "no"
    return salida


def por_reloj(ingresos):
    cuentas = {}
    for _, hora, _, quien, resultado, repite in ingresos:
        if repite is None:
            cuenta = cuentas.setdefault((quien, hora.strftime("%Y-%m-%d %H")), {"fallo": 0, "éxito": 0})
            cuenta[resultado] += 1
    return {grupo for grupo, c in cuentas.items() if c["fallo"] >= MINIMO and c["éxito"] >= 1}


# --- Otros registros ---------------------------------------------------------

def otros_registros(azar):
    """Una base nueva que siempre trae los casos que confunden, en otro orden y con otras personas."""
    cuentas = {"Irene Paz": [("ingresos", "irene")], "Tomás Luna": [("ingresos", "tomas")],
               "Rocío Vera": [("ingresos", "rocio"), ("base", "rocio.vera")],
               "copias": [("ingresos", "copias")], "asistente-catalogo": [("base", "asistente-catalogo")]}
    filas = []

    def sumar(quien, hora, resultado, repite=False, tarde=0):
        fuente, actor = azar.choice(cuentas[quien])
        fila = dict.fromkeys(taller.COLUMNAS, "")
        fila.update(hora=hora, llega=hora + timedelta(seconds=3 + tarde), fuente=fuente, actor=actor,
                    accion="ingreso", resultado=resultado, original="inventada", copia=None,
                    equipo="catalogo" if fuente == "base" else azar.choice(("puesto-1", "puesto-2", "bibliobus")))
        filas.append(fila)
        if repite:
            filas.append(dict(fila, llega=fila["llega"] + timedelta(seconds=azar.randint(5, 90)), copia=fila))

    # Cada caso: segundos de cada fallo antes del ingreso correcto; cuáles se repiten; cuál llega tarde.
    # Un número negativo es un fallo posterior.
    def antes(cuantos, desde=20, hasta=590):
        return azar.sample(range(desde, hasta), cuantos)

    casos = [
        ([600] + antes(4), 0, False), ([601] + antes(4), 0, False), ([0] + antes(4), 0, False),
        ([0] + antes(3), 0, False), (antes(4), 1, False), (antes(3), 2, False), (antes(3), 1, False),
        (antes(5), 2, False), (antes(5), 0, True), (antes(4), 1, True), ([-s for s in antes(5)], 0, False),
        ([300, 300] + antes(3, 301), 0, False), (antes(3) + antes(4, 610, 1700), 0, False),
        (antes(4), 0, False), (antes(6), 0, True),
    ]
    azar.shuffle(casos)
    dia = datetime(2026, 12, azar.randint(1, 20))
    for n, (segundos, repetidos, tarde) in enumerate(casos):
        # Casi siempre cerca del cambio de hora, para que se note quién agrupa por reloj.
        hora = dia + timedelta(hours=n + 1, seconds=azar.choice((azar.randint(5, 500), azar.randint(1800, 2400))))
        quien = azar.choice(list(cuentas))
        sumar(quien, hora, "éxito")
        for lugar, s in enumerate(segundos):
            sumar(quien, hora - timedelta(seconds=s), "fallo", lugar < repetidos,
                  azar.randint(900, 4000) if tarde and lugar == len(segundos) - 1 else 0)
        # Alguien más, al mismo tiempo: no se tiene que mezclar.
        vecino = azar.choice([c for c in cuentas if c != quien])
        for s in antes(2):
            sumar(vecino, hora - timedelta(seconds=s), "fallo")
        # Un ingreso correcto en el medio no reinicia la cuenta.
        if azar.random() < 0.3:
            sumar(quien, hora - timedelta(seconds=azar.randint(1, 15)), "éxito")
    lineas = {"ingresos": 0, "base": 0}
    for fila in sorted(filas, key=lambda f: (f["llega"], f["copia"] is not None)):
        lineas[fila["fuente"]] += 1
        fila["id"] = f"{fila['fuente']}.log:{lineas[fila['fuente']]}"
    for fila in filas:
        fila["repite"] = fila["copia"]["id"] if fila["copia"] else ""
        fila["hora"], fila["hora_llegada"] = fila["hora"].strftime(FORMATO), fila["llega"].strftime(FORMATO)
    return filas


# --- Comparar ----------------------------------------------------------------

def columnas(nombres, pedidas):
    minusculas = [n.lower() for n in nombres]
    faltan = [p for p in pedidas if p not in minusculas]
    if faltan:
        raise NoSeLee(f"Falta la columna {' y la columna '.join(faltan)}. Tu consulta devuelve: {', '.join(nombres)}. "
                      "El nombre se pone con AS.")
    return [minusculas.index(p) for p in pedidas]


def leer_resultado(parte, base, texto, corte=None):
    nombres, filas = taller.correr(base, texto, corte)
    if parte == "por-hora":
        quien, hora = columnas(nombres, ("identidad", "hora_de_reloj"))
        lista = [(f[quien], str(f[hora])[:13].replace("T", " ")) for f in filas]
    else:
        id_, veredicto = columnas(nombres, ("id", "veredicto"))
        lista = [(f[id_], PALABRAS.get(str(f[veredicto]).strip().lower(), str(f[veredicto]))) for f in filas]
        lista = [fila for fila in lista if fila[1] != "no"]
    return lista


def diferencia(parte, base, texto, corte=None):
    """Devuelve lista de avisos; vacía si coincide."""
    ingresos = leer(base)
    if parte == "por-hora":
        bien = por_reloj(ingresos)
    else:
        bien = {(i, v) for i, v in veredictos(ingresos, corte).items() if v != "no"}
    lista = leer_resultado(parte, base, texto, corte)
    avisos = [f"no tendría que salir: {' | '.join(map(str, fila))}" for fila in sorted(set(lista) - bien, key=str)]
    avisos += [f"falta: {' | '.join(fila)}" for fila in sorted(bien - set(lista))]
    if len(lista) != len(set(lista)):
        avisos.append("hay filas repetidas: tiene que salir una sola vez cada una")
    return avisos


def cortes(base, azar, todos):
    """Las horas en que cambia lo que se sabe, y un segundo antes de cada una."""
    horas = [f[0] for f in base.execute("SELECT DISTINCT hora_llegada FROM ingresos ORDER BY 1")]
    elegidas = horas if todos else azar.sample(horas, 12)
    antes = [(datetime.strptime(h, FORMATO) - timedelta(seconds=1)).strftime(FORMATO) for h in elegidas]
    return sorted(set(elegidas + antes))


def mostrar_avisos(parte, donde, avisos):
    print(f"{parte}: MAL {donde}")
    for aviso in avisos[:6]:
        print(f"  {aviso}")
    if len(avisos) > 6:
        print(f"  y {len(avisos) - 6} más")
    return 1


def comprobar_consulta(parte):
    texto = taller.leer_consulta(TRABAJO / f"{parte}.sql")
    azar = random.Random()
    for nombre in ("veinte", "bordes"):
        base = taller.crear_base(taller.leer_filas(nombre))
        for corte in cortes(base, azar, True) if parte == "a-tal-hora" else [None]:
            avisos = diferencia(parte, base, texto, corte)
            if avisos:
                donde = f"con la base {nombre}" + (f" y --corte {corte}" if corte else "")
                return mostrar_avisos(parte, donde, avisos)
    for _ in range(OTRAS_VUELTAS):
        filas = otros_registros(azar)
        base = taller.crear_base(filas)
        for corte in cortes(base, azar, False) if parte == "a-tal-hora" else [None]:
            avisos = diferencia(parte, base, texto, corte)
            if avisos:
                (TRABAJO / "otra.db").unlink(missing_ok=True)
                taller.crear_base(filas, TRABAJO / "otra.db").close()
                donde = "con otros registros, guardados en trabajo/otra.db" + (f", y --corte {corte}" if corte else "")
                estado = mostrar_avisos(parte, donde, avisos)
                print("  Con los de la clase da bien. Miralos con: python3 taller.py mostrar --base otra")
                return estado
    print(f"{parte}: bien, con las dos bases de la clase y con {OTRAS_VUELTAS} más, hechas al azar.")
    return 0


def comprobar_a_mano():
    try:
        renglones = (TRABAJO / "a-mano.txt").read_text(encoding="utf-8-sig").splitlines()
    except (OSError, UnicodeDecodeError) as error:
        raise NoSeLee(f"No puedo leer trabajo/a-mano.txt: {error}")
    bien = veredictos(leer(taller.crear_base(taller.leer_filas("veinte"))))
    tuyos = {}
    for renglon in renglones:
        partes = renglon.replace(",", " ").replace("|", " ").split()
        if not partes or partes[0].startswith("#"):
            continue
        id_, palabra = partes[0].rstrip(":").lower(), partes[-1].lower().rstrip(".")
        corto = re.fullmatch(r"(ingresos|base)\D+(\d+)", id_)
        if corto:
            id_ = f"{corto[1]}.log:{int(corto[2])}"
        if len(partes) < 2 or palabra not in PALABRAS:
            raise NoSeLee(f"No entiendo «{renglon.strip()}». Va el id y avisa, dudoso o no: ingresos.log:9999 dudoso")
        if id_ in tuyos:
            raise NoSeLee(f"{id_} está en dos renglones: dejá uno.")
        tuyos[id_] = PALABRAS[palabra]
    if not tuyos:
        raise NoSeLee("trabajo/a-mano.txt todavía no tiene ningún renglón tuyo.")
    avisos = [f"{i}: no es un ingreso correcto de los veinte" for i in tuyos if i not in bien]
    avisos += [f"{i}: revisalo otra vez" for i in tuyos if i in bien and tuyos[i] != bien[i]]
    faltan = len(set(bien) - set(tuyos))
    if faltan:
        avisos.append(f"faltan {faltan} ingresos correctos" if faltan > 1 else "falta 1 ingreso correcto")
    if avisos:
        return mostrar_avisos("a-mano", "", avisos)
    print("a-mano: bien, los cuatro ingresos correctos.")
    return 0


def comprobar(pedidas):
    for parte in pedidas:
        if parte not in PARTES:
            raise NoSeLee(f"No hay una parte «{parte}». Están: {', '.join(PARTES)}.")
    if not TRABAJO.is_dir():
        raise NoSeLee("Falta trabajo/. Empezá con: python3 taller.py preparar")
    peor = 0
    for parte in pedidas or PARTES:
        try:
            estado = comprobar_a_mano() if parte == "a-mano" else comprobar_consulta(parte)
        except NoSeLee as problema:
            print(f"{parte}: {problema}")
            estado = 2
        peor = max(peor, estado)
    return peor
