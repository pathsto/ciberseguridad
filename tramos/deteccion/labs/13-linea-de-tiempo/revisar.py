"""Comprueba lo que escribiste en trabajo/. Tiene las respuestas: abrilo después de la parte 6."""
import re
import unicodedata
from datetime import timedelta

import taller
from taller import NoSeLee, TRABAJO

PARTES = ("a-mano", "linea", "pares", "renglones", "alcance", "atrasado")
TARDE = "ingresos.log:6"

# Los ocho actos de la parte 4: qué es y con qué evento se lo puede citar.
ACTOS = (
    ("la entrada de mostrador a puesto-1", {"ingresos.log:3"}),
    ("la lectura de donacion-83.txt", {"agente.log:4", "lecturas.log:4"}),
    ("el pedido de /socios/", {"agente.log:5"}),
    ("la primera lectura de /socios/", {"lecturas.log:5"}),
    ("la última lectura de /socios/", {"lecturas.log:6"}),
    ("la salida de mostrador de puesto-1", {"ingresos.log:4"}),
    ("la conexión con 203.0.113.80", {"flujos.log:5"}),
    ("el cambio de la ficha 216", {"agente.log:6", "base.log:3"}),
)

LECTURA, FICHA = {"agente.log:4", "lecturas.log:4"}, {"agente.log:6", "base.log:3"}
ANTES = {
    "primer rastro seguro": LECTURA, "ultimo rastro seguro": {"lecturas.log:6"}, "ultimo rastro posible": FICHA,
    "cuenta asistente-catalogo": "seguro", "cuenta irene": "quizas", "cuenta mostrador": "quizas", "cuenta rocio": "fuera",
    "equipo agentes": "seguro", "equipo archivos": "seguro", "equipo catalogo": "quizas", "equipo puesto-1": "quizas",
    "archivo /recibidos/donacion-83.txt": "seguro", "archivo /socios/": "seguro", "archivo /cartas/0017": "fuera",
    "archivo fichas/214": "fuera", "archivo fichas/216": "quizas",
}
DESPUES = dict(ANTES, **{"primer rastro seguro": {TARDE}, "cuenta irene": "fuera", "cuenta mostrador": "seguro",
                         "equipo puesto-1": "seguro"})

PALABRAS = {"seguro": "seguro", "segura": "seguro", "certain": "seguro", "sure": "seguro", "quizas": "quizas", "quiza": "quizas",
            "maybe": "quizas", "perhaps": "quizas", "fuera": "fuera", "out": "fuera", "outside": "fuera"}
CLAVES = {"cites": "cita", "cite": "cita", "citas": "cita", "time": "hora", "fact": "hecho", "deduced": "se deduce",
          "gap": "hueco", "after": "despues de", "what": "que", "before": "antes", "now": "ahora", "because of": "por",
          "known from": "se supo", "first certain trace": "primer rastro seguro", "last certain trace": "ultimo rastro seguro",
          "last possible trace": "ultimo rastro posible"}
CLASES = {"account": "cuenta", "machine": "equipo", "file": "archivo"}
ID = re.compile(r"\b(agente|base|flujos|ingresos|lecturas)(?:\.log)?\s*:\s*0*(\d+)", re.I)


# --- Leer lo escrito ---------------------------------------------------------

def simple(texto):
    """Minúsculas, sin tildes ni espacios de más."""
    sin = unicodedata.normalize("NFD", texto.lower())
    return " ".join("".join(c for c in sin if unicodedata.category(c) != "Mn").split())


def clave(texto):
    limpia = CLAVES.get(simple(texto), simple(texto))
    primera, _, resto = limpia.partition(" ")
    return f"{CLASES[primera]} {resto}" if primera in CLASES and resto else limpia


def ids(texto):
    return [f"{f.lower()}.log:{n}" for f, n in ID.findall(texto)]


def leer_texto(nombre):
    try:
        return (TRABAJO / nombre).read_text(encoding="utf-8-sig").splitlines()
    except (OSError, UnicodeDecodeError) as error:
        raise NoSeLee(f"No puedo leer trabajo/{nombre}: {error}")


def bloques(nombre, conocidas):
    """Bloques «clave: valor» separados por renglones vacíos. Un renglón sin clave sigue al anterior."""
    salida, actual, ultima = [], {}, None
    for renglon in leer_texto(nombre) + [""]:
        if renglon.strip().startswith("#"):
            continue
        if not renglon.strip():
            if any(actual.values()):
                salida.append(actual)
            actual, ultima = {}, None
            continue
        izquierda, dos_puntos, derecha = renglon.partition(":")
        if dos_puntos and clave(izquierda) in conocidas:
            ultima = clave(izquierda)
            if ultima in actual:
                raise NoSeLee(f"En {nombre}, un bloque tiene dos veces «{izquierda.strip()}». ¿Falta un renglón vacío en el medio?")
            actual[ultima] = derecha.strip()
        elif ultima:
            actual[ultima] = f"{actual[ultima]} {renglon.strip()}".strip()
        else:
            raise NoSeLee(f"En {nombre} no entiendo «{renglon.strip()}».")
    return salida


def leer_hora(texto):
    """Acepta la hora sola o con la fecha. Devuelve HH:MM:SS, o None."""
    m = re.search(r"(?:^|[T\s])(\d{1,2}):(\d{2}):(\d{2})(?:Z|\b)", texto)
    return f"{int(m[1]):02d}:{m[2]}:{m[3]}" if m else None


def leer_margen(texto):
    m = re.search(r"\d+", texto)
    return int(m[0]) if m else None


# --- La cuenta ---------------------------------------------------------------

def linea_bien(filas):
    salida = {}
    for e in filas:
        marcada = taller.hora(e["hora"])
        r = next(r for r in taller.relojes() if r["equipo"] == e["equipo"] and (r["desde"] is None or marcada >= r["desde"])
                 and (r["hasta"] is None or marcada < r["hasta"]))
        salida[e["id"]] = dict(equipo=e["equipo"], marcada=marcada, corregida=marcada - timedelta(seconds=r["marca_de_mas"]),
                               margen=r["margen"], de_mas=r["marca_de_mas"])
    return salida


def orden(a, b):
    """-1 si a fue antes con seguridad, 1 si fue después, 0 si no se sabe."""
    distancia = (b["corregida"] - a["corregida"]).total_seconds()
    if a["equipo"] != b["equipo"] and abs(distancia) <= a["margen"] + b["margen"]:
        return 0
    return (distancia < 0) - (distancia > 0)


def pares_bien(linea):
    lista = sorted(linea)
    return {frozenset((a, b)) for n, a in enumerate(lista) for b in lista[n + 1:]
            if linea[a]["equipo"] != linea[b]["equipo"] and orden(linea[a], linea[b]) == 0}


# --- Comprobar ---------------------------------------------------------------

def motivo_hora(tuya, bien):
    """Una pista sobre la equivocación, sin decir la hora."""
    otras = {(bien["marcada"] + timedelta(seconds=bien["de_mas"])).strftime("%H:%M:%S"): "¿sumaste lo que había que restar?",
             bien["marcada"].strftime("%H:%M:%S"): "es la hora marcada, sin corregir"}
    for r in taller.relojes():
        if r["equipo"] == bien["equipo"] and r["marca_de_mas"] != bien["de_mas"]:
            otra = (bien["marcada"] - timedelta(seconds=r["marca_de_mas"])).strftime("%H:%M:%S")
            otras.setdefault(otra, "mirá qué fila de relojes.csv valía a esa hora")
    return otras.get(tuya, "revisá la cuenta")


def revisar_horas(filas, linea, pedidos, donde):
    avisos, vistos = [], set()
    for fila in filas:
        id_ = (ids(fila.get("id", "")) or [fila.get("id", "")])[0]
        if id_ not in linea:
            avisos.append(f"{id_ or 'un renglón sin id'}: no es un evento de trabajo/eventos.csv")
            continue
        if id_ in vistos:
            avisos.append(f"{id_}: está dos veces")
            continue
        vistos.add(id_)
        bien, tuya = linea[id_], leer_hora(fila.get("corregida", ""))
        if tuya is None:
            avisos.append(f"{id_}: falta la hora corregida, o no la entiendo. Va así: 14:06:03")
        elif tuya != bien["corregida"].strftime("%H:%M:%S"):
            avisos.append(f"{id_}: la hora corregida no da; {motivo_hora(tuya, bien)}")
        if leer_margen(fila.get("margen", "")) != bien["margen"]:
            avisos.append(f"{id_}: revisá el margen")
        if "marcada" in fila and leer_hora(fila["marcada"]) != bien["marcada"].strftime("%H:%M:%S"):
            avisos.append(f"{id_}: la hora marcada no es la del registro. Esa no se toca")
    faltan = [i for i in pedidos if i not in vistos]
    if faltan:
        avisos.append(f"{'falta' if len(faltan) == 1 else 'faltan'} {len(faltan)}, por ejemplo {faltan[0]}. {donde}".strip())
    return avisos


def ver_a_mano(filas, linea):
    tuyas = taller.leer_csv(TRABAJO / "a-mano.csv")
    if not any(f.get("corregida") for f in tuyas):
        raise NoSeLee("trabajo/a-mano.csv todavía no tiene ninguna hora tuya.")
    return revisar_horas(tuyas, linea, taller.A_MANO, ""), "las seis horas y sus márgenes"


def leer_armado(nombre):
    if not (TRABAJO / nombre).is_file():
        raise NoSeLee(f"Todavía no hay trabajo/{nombre}: se escribe con python3 taller.py armar")
    return taller.leer_csv(TRABAJO / nombre)


def ver_linea(filas, linea):
    # El orden de los renglones es parte del trabajo: tiene que ser el de la hora corregida.
    tuyas = leer_armado("linea.csv")
    avisos = revisar_horas(tuyas, linea, list(linea), "Corré otra vez: python3 taller.py armar")
    horas = [leer_hora(f.get("corregida", "")) for f in tuyas]
    if not avisos and horas != sorted(horas):
        avisos.append("los renglones no están ordenados por la hora corregida")
    return avisos, f"{len(linea)} horas corregidas, con la marcada al lado"


def ver_pares(filas, linea):
    bien, tuyos, avisos = pares_bien(linea), set(), []
    for fila in leer_armado("pares.csv"):
        par = ids(f"{fila.get('uno', '')} {fila.get('otro', '')}")
        if len(par) != 2 or par[0] == par[1] or any(i not in linea for i in par):
            avisos.append(f"no entiendo el par «{fila.get('uno', '')}, {fila.get('otro', '')}»")
            continue
        if frozenset(par) in tuyos:
            avisos.append(f"{par[0]} y {par[1]}: el par está dos veces")
        tuyos.add(frozenset(par))
        if frozenset(par) not in bien:
            mismo = linea[par[0]]["equipo"] == linea[par[1]]["equipo"]
            avisos.append(f"{par[0]} y {par[1]}: " + ("los anotó el mismo reloj" if mismo else "sus márgenes no se tocan"))
    faltan = len(bien - tuyos)
    if faltan:
        avisos.append(f"{'falta 1 par' if faltan == 1 else f'faltan {faltan} pares'}. ¿Qué pasa cuando la distancia es igual a la suma de los márgenes?")
    return avisos, f"los {len(bien)} pares en duda, y ninguno de más"


def ver_renglones(filas, linea):
    claves = {"cita", "hora", "hecho", "se deduce", "hueco", "despues de"}
    tuyos = [b for b in bloques("renglones.txt", claves)]
    ejemplo = {"agente.log:3", "base.log:2"}
    if not [b for b in tuyos if not set(ids(b.get("cita", ""))) <= ejemplo]:
        raise NoSeLee("trabajo/renglones.txt todavía no tiene ningún bloque tuyo.")
    avisos, citados = [], []
    for n, b in enumerate(tuyos, 1):
        cita = ids(b.get("cita", ""))
        nombre = f"bloque {n} ({' '.join(cita) or 'sin cita'})"
        malos = [i for i in cita if i not in linea]
        if not cita or malos:
            avisos.append(f"{nombre}: " + (f"{malos[0]} no existe" if malos else "falta el id de un evento"))
            continue
        citados.append(set(cita))
        horas = {linea[i]["corregida"].strftime("%H:%M:%S"): linea[i]["margen"] for i in cita}
        tuya = leer_hora(b.get("hora", ""))
        if tuya not in horas:
            avisos.append(f"{nombre}: la hora no es la corregida de ningún evento citado")
        elif leer_margen(b["hora"].split(tuya[-5:], 1)[-1]) != horas[tuya]:
            avisos.append(f"{nombre}: falta el margen de esa hora, o es otro")
        for campo, como in (("hecho", "hecho"), ("se deduce", "se deduce"), ("hueco", "hueco")):
            if not b.get(campo, "").strip(" .…_-"):
                avisos.append(f"{nombre}: falta «{como}». Si no hay nada que poner, escribí: nada")
        previos = ids(b.get("despues de", ""))
        if b.get("despues de", "").strip(" .…_-") and not previos and simple(b["despues de"]).strip(".") not in ("nada", "nothing"):
            avisos.append(f"{nombre}: en «después de» van solo id de eventos")
        for previo in previos:
            if previo not in linea:
                avisos.append(f"{nombre}: {previo} no existe")
                continue
            ordenes = [orden(linea[previo], linea[i]) for i in cita]
            if 1 in ordenes or previo in cita:
                avisos.append(f"{nombre}: {previo} no fue antes")
            elif -1 not in ordenes:
                avisos.append(f"{nombre}: los relojes no alcanzan para decir que {previo} fue antes")
    for que, valen in ACTOS:
        if not any(c & valen for c in citados):
            avisos.append(f"falta un bloque para {que}")
    # Se cuentan bloques, no id, y el del ejemplo no cuenta.
    con_orden = sum(1 for b in tuyos if not set(ids(b.get("cita", ""))) <= ejemplo and ids(b.get("despues de", "")))
    if con_orden < 3:
        avisos.append("usá «después de» en al menos tres bloques tuyos")
    return avisos, f"{len(tuyos)} bloques; las citas existen y ningún orden pasa lo que dan los relojes"


def leer_alcance(nombre, linea):
    claves = set(ANTES)
    dicho = {}
    for b in bloques(nombre, claves):
        for k, v in b.items():
            if k in dicho:
                raise NoSeLee(f"En {nombre} está dos veces «{k}».")
            dicho[k] = v
    if not any(dicho.values()):
        raise NoSeLee(f"trabajo/{nombre} está sin completar.")
    return dicho


def valor(renglon, texto):
    """El id, o una de las tres palabras."""
    if "rastro" in renglon:
        return (ids(texto) or [None])[0]
    palabra = re.match(r"\w+", simple(texto))
    return PALABRAS.get(palabra[0]) if palabra else None


def comparar_alcance(nombre, bien, linea):
    dicho, avisos = leer_alcance(nombre, linea), []
    for renglon, esperado in bien.items():
        texto = dicho.get(renglon, "")
        tuyo = valor(renglon, texto)
        if tuyo is None:
            avisos.append(f"{renglon}: falta, o no la entiendo. Va " + ("el id de un evento" if "rastro" in renglon else "seguro, quizás o fuera"))
        elif (tuyo not in esperado) if isinstance(esperado, set) else (tuyo != esperado):
            avisos.append(f"{renglon}: revisalo con las tres definiciones de la práctica")
        elif tuyo == "quizas" and len(simple(texto).split()) < 3:
            avisos.append(f"{renglon}: al lado de «quizás» va el hueco que lo deja abierto")
    return avisos


def ver_alcance(filas, linea):
    return comparar_alcance("alcance.txt", ANTES, linea), "los tres rastros y las trece cuentas, equipos y archivos"


def ver_atrasado(filas, linea):
    if TARDE not in linea or not (TRABAJO / "alcance-2.txt").is_file():
        raise NoSeLee("El registro atrasado todavía no llegó. Se agrega con: python3 taller.py atrasado")
    avisos = [f"linea.csv: {a}" for a in ver_linea(filas, linea)[0]]
    avisos += [f"alcance.txt: {a}. Ahí queda lo que se creía antes" for a in comparar_alcance("alcance.txt", ANTES, linea)]
    avisos += [f"alcance-2.txt: {a}" for a in comparar_alcance("alcance-2.txt", DESPUES, linea)]
    tuyos = [b for b in bloques("cambios.txt", {"que", "antes", "ahora", "por", "se supo"})]
    if not tuyos:
        raise NoSeLee("trabajo/cambios.txt está sin completar.")
    cambian = {k for k in ANTES if ANTES[k] != DESPUES[k]}
    vistos = set()
    llegada = next(e["hora_llegada"] for e in filas if e["id"] == TARDE)
    for n, b in enumerate(tuyos, 1):
        que = clave(b.get("que", "").strip(" :."))
        if que not in ANTES:
            avisos.append(f"cambios.txt, bloque {n}: en «qué» va un renglón de alcance.txt, por ejemplo: cuenta rocio")
            continue
        if que not in cambian:
            avisos.append(f"cambios.txt, {que}: ese renglón no cambió")
            continue
        if que in vistos:
            avisos.append(f"cambios.txt, {que}: está en dos bloques")
        vistos.add(que)
        for campo, bien in (("antes", ANTES), ("ahora", DESPUES)):
            tuyo = valor(que, b.get(campo, ""))
            if tuyo is None or ((tuyo not in bien[que]) if isinstance(bien[que], set) else tuyo != bien[que]):
                avisos.append(f"cambios.txt, {que}: revisá «{campo}»")
        if ids(b.get("por", "")) != [TARDE]:
            avisos.append(f"cambios.txt, {que}: en «por» va el id del evento que lo cambió")
        # Acá la fecha importa: el hecho es del 19 y se supo ocho días después.
        supo = b.get("se supo", "")
        if leer_hora(supo) != llegada[11:19] or not re.search(r"2027-01-27|\b27\b", supo):
            avisos.append(f"cambios.txt, {que}: en «se supo» va el día y la hora en que se pudo saber, no los del hecho")
    if cambian - vistos:
        cuantos = len(cambian - vistos)
        avisos.append(f"cambios.txt: {'falta 1 renglón que cambió' if cuantos == 1 else f'faltan {cuantos} renglones que cambiaron'}")
    return avisos, "lo de antes sigue escrito y los cuatro cambios citan su motivo"


VER = {"a-mano": ver_a_mano, "linea": ver_linea, "pares": ver_pares, "renglones": ver_renglones, "alcance": ver_alcance,
       "atrasado": ver_atrasado}


def comprobar(pedidas):
    for parte in pedidas:
        if parte not in PARTES:
            raise NoSeLee(f"No hay una parte «{parte}». Están: {', '.join(PARTES)}.")
    filas = taller.eventos()
    linea, peor = linea_bien(filas), 0
    for parte in pedidas or PARTES:
        try:
            avisos, bien = VER[parte](filas, linea)
        except NoSeLee as problema:
            print(f"{parte}: {problema}")
            peor = 2
            continue
        if not avisos:
            print(f"{parte}: bien, {bien}.")
            continue
        peor = max(peor, 1)
        print(f"{parte}: hay algo para mirar")
        for aviso in avisos[:8]:
            print(f"  {aviso}")
        if len(avisos) > 8:
            print(f"  y {len(avisos) - 8} más")
    return peor
