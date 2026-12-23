"""Arma trabajo/ y revisa lo que escribas ahí. Dice qué mirar, no la respuesta.

  python3 revisar.py preparar NUMERO CARPETA
  python3 revisar.py cruces|ronda|linea|sueltos|series|todo CARPETA
"""
import re
import sys
from datetime import timedelta, timezone
from pathlib import Path

from registros import leer, momento
from rondas import CONSULTAS, FLUJOS, PRESTAMOS, escribir, ronda

LAB = Path(__file__).resolve().parent
PARTE_2 = ["C05", "C01", "C07", "C09", "C10", "C11", "C14"]
RESPUESTAS = """\
# Parte 2. Para cada consulta: préstamo, dirección, flujo de ida y si hay vuelta (con o sin).
# Por ejemplo: C99 P9 192.0.2.200 F98 con
# Si no hay flujo:            C99 P9 192.0.2.200 ninguno
# Si no recibió dirección:    C99 P9 ninguna ninguno
{parte2}

# Parte 2, la ronda. Igual que arriba, con los archivos de trabajo/ronda/
{ronda}

# Parte 4. Los flujos de ida sin consulta anterior, por ejemplo: sueltos F98 F99
sueltos

# Parte 5. El préstamo que dice de qué equipo salió cada serie, por ejemplo: rafaga P9
rafaga
largos
"""
NADA = {"ninguno", "ninguna", "none", "nada", "-"}
VUELTAS = {"con": True, "with": True, "sin": False, "without": False}


def abrir(carpeta):
    return [leer(carpeta / f"{n}.csv") for n in ("consultas", "prestamos", "flujos")]


def preparar(numero, carpeta):
    (carpeta / "ronda").mkdir(parents=True)
    consultas, prestamos, flujos, situaciones = ronda(numero)
    escribir(carpeta / "ronda" / "consultas.csv", CONSULTAS, consultas)
    escribir(carpeta / "ronda" / "prestamos.csv", PRESTAMOS, prestamos)
    escribir(carpeta / "ronda" / "flujos.csv", FLUJOS, flujos)
    (carpeta / "numero.txt").write_text(f"{numero}\n", encoding="utf-8")
    (carpeta / "linea.csv").write_text("hora,registro,que_muestra\n", encoding="utf-8")
    texto = RESPUESTAS.format(parte2="\n".join(PARTE_2), ronda="\n".join(situaciones))
    (carpeta / "respuestas.txt").write_text(texto, encoding="utf-8")
    print(f"Ronda {numero} lista en {carpeta}/")


# --- Los cruces


def prestamo_de(direccion, hora, prestamos):
    """El préstamo que tenía esa dirección a esa hora."""
    for p in prestamos:
        if p["direccion"] == direccion and momento(p["inicio"]) <= hora < momento(p["fin"]):
            return p


def vuelta_de(flujo, flujos):
    """El flujo con origen y destino cambiados de lugar, si está."""
    clave = flujo["destino"], flujo["puerto_destino"], flujo["origen"], flujo["puerto_origen"], flujo["protocolo"]
    for f in flujos:
        if (f["origen"], f["puerto_origen"], f["destino"], f["puerto_destino"], f["protocolo"]) == clave:
            return f


def es_ida(flujo):
    return flujo["origen"].startswith("10.7.1.")


def cruzar(consulta, prestamos, flujos):
    """Devuelve el préstamo, las direcciones recibidas y los flujos de ida posteriores del mismo equipo."""
    hora = momento(consulta["hora"])
    prestamo = prestamo_de(consulta["cliente"], hora, prestamos)
    direcciones = consulta["respuestas"].split()
    despues = [f for f in flujos if f["origen"] == consulta["cliente"] and f["destino"] in direcciones
               and hora <= momento(f["inicio"]) < momento(prestamo["fin"])]
    return prestamo, direcciones, despues


def sin_consulta(consultas, prestamos, flujos):
    """Flujos de ida de un equipo que antes no recibió esa dirección en ninguna consulta registrada."""
    sueltos = set()
    for f in filter(es_ida, flujos):
        inicio = momento(f["inicio"])
        mac = prestamo_de(f["origen"], inicio, prestamos)["mac"]
        if not any(momento(c["hora"]) <= inicio and f["destino"] in c["respuestas"].split()
                   and prestamo_de(c["cliente"], momento(c["hora"]), prestamos)["mac"] == mac for c in consultas):
            sueltos.add(f["id"])
    return sueltos


# --- Leer lo que escribió la persona


def codigo(texto):
    """'f7', 'F07' y 'F007' son el mismo registro."""
    m = re.fullmatch(r"([a-z])0*(\d+)", texto.strip(), re.I)
    return f"{m[1].upper()}{int(m[2]):02d}" if m else None


def leer_respuestas(carpeta):
    dadas = {}
    for linea in (carpeta / "respuestas.txt").read_text(encoding="utf-8-sig").splitlines():
        partes = [p for p in re.split(r"[\s,;|=]+", re.sub(r"->|→", " ", linea.split("#")[0])) if p]
        if not partes:
            continue
        clave = partes[0].rstrip(":").lower()
        clave = codigo(clave) or clave
        resto = [re.sub(r"[:.]+$|:\d+$", "", p) for p in partes[1:]]
        if clave in dadas:
            sys.exit(f"«{partes[0]}» está dos veces en respuestas.txt. Dejá una sola.")
        dadas[clave] = [p for p in resto if p]
    return dadas


def revisar_cruce(clave, dada, consultas, prestamos, flujos):
    """Devuelve lo que hay que mirar de nuevo, o nada si está bien."""
    if not dada:
        return ["falta"]
    consulta = next(c for c in consultas if c["id"] == clave)
    prestamo, direcciones, despues = cruzar(consulta, prestamos, flujos)
    codigos = [codigo(p) for p in dada if codigo(p)]
    ips = [p for p in dada if re.fullmatch(r"\d+(\.\d+){3}", p)]
    palabras = [p.lower() for p in dada if not codigo(p) and p not in ips]
    raras = [p for p in palabras if p not in NADA and p not in VUELTAS]
    if raras or any(c[0] not in "PF" for c in codigos):
        return [f"no entiendo «{' '.join(dada)}». Va como en los ejemplos del archivo"]
    mirar = []
    if [c for c in codigos if c[0] == "P"] != [codigo(prestamo["id"])]:
        mirar.append("el préstamo. ¿De quién era esa dirección a esa hora? Fijate en qué zona horaria está cada archivo")
    if direcciones and not (ips and set(ips) <= set(direcciones)) or not direcciones and ips:
        mirar.append("la dirección. Sale de la columna «respuestas» de esa consulta")
    dados = [c for c in codigos if c[0] == "F"]
    dichas = {VUELTAS[p] for p in palabras if p in VUELTAS}
    if not despues:
        if dados or True in dichas:
            mirar.append("el flujo. ¿Es del mismo equipo, posterior a la consulta y hacia esa dirección?")
        elif not NADA & set(palabras):
            mirar.append("el flujo. Si no hay, escribí «ninguno»")
        return mirar
    buenos = {f["id"]: f for f in despues}
    if len(dados) != 1 or dados[0] not in buenos:
        idas = {v["id"] for v in (vuelta_de(f, flujos) for f in despues) if v}
        mirar.append("el flujo. Ese es la vuelta: va el de ida" if dados and dados[0] in idas else
                     "el flujo. Tiene que ser uno, de ida, del mismo equipo, posterior a la consulta y hacia una dirección que recibió")
        return mirar
    flujo = buenos[dados[0]]
    if ips and set(ips) <= set(direcciones) and flujo["destino"] not in ips:
        mirar.append("la dirección. La respuesta trajo más de una: ¿a cuál fue ese flujo?")
    if dichas != {vuelta_de(flujo, flujos) is not None}:
        mirar.append("la vuelta. ¿Hay un flujo con origen y destino cambiados de lugar? Va «con» o «sin»")
    return mirar


# --- Revisar cada parte


def cerrar(nombre, bien):
    print(f"{nombre}: {'todo coincide' if bien else 'todavía no coincide'}.")
    return bien


def revisar_lista(nombre, claves, registros, dadas):
    bien = True
    for clave in claves:
        for mirar in revisar_cruce(clave, dadas.get(clave), *registros):
            bien = False
            print(f"{clave}: {mirar}." if mirar.startswith(("falta", "no entiendo")) else f"{clave}: revisá {mirar}")
    return cerrar(nombre, bien)


def revisar_cruces(carpeta):
    return revisar_lista("Cruces", PARTE_2, abrir(LAB / "datos"), leer_respuestas(carpeta))


def revisar_ronda(carpeta):
    registros = abrir(carpeta / "ronda")
    numero = int((carpeta / "numero.txt").read_text(encoding="utf-8"))
    return revisar_lista("Ronda", list(ronda(numero)[3]), registros, leer_respuestas(carpeta))


def revisar_sueltos(carpeta):
    registros = abrir(LAB / "datos")
    flujos = {f["id"]: f for f in registros[2]}
    idas = {}
    for f in flujos.values():  # quien anota también la vuelta no se equivoca
        idas[f["id"]] = f["id"] if es_ida(f) else vuelta_de(f, registros[2])["id"]
    dados = [codigo(p) for p in leer_respuestas(carpeta).get("sueltos", [])]
    if not dados or not set(dados) <= set(idas):
        print("Van los números de los flujos, como: sueltos F98 F99")
        return cerrar("Sueltos", False)
    dados, esperados = {idas[d] for d in dados}, sin_consulta(*registros)
    for sobra in sorted(dados - esperados):
        print(f"{sobra}: ese equipo ya había recibido esa dirección en una consulta anterior. Buscala, aunque sea de un rato antes.")
    if esperados - dados:
        print(f"Faltan flujos: hay {len(esperados - dados)} más.")
    return cerrar("Sueltos", dados == esperados)


def revisar_series(carpeta):
    dadas, prestamos, bien = leer_respuestas(carpeta), leer(LAB / "datos" / "prestamos.csv"), True
    for serie in ("rafaga", "largos"):
        primera = leer(LAB / "datos" / f"{serie}.csv")[0]
        esperado = codigo(prestamo_de(primera["cliente"], momento(primera["hora"]), prestamos)["id"])
        if [codigo(p) for p in dadas.get(serie, [])] != [esperado]:
            bien = False
            print(f"{serie}: revisá el préstamo. Las series están en UTC.")
    return cerrar("Series", bien)


# Lo que la línea de tiempo tiene que mostrar, y con qué registros se muestra.
HACE_FALTA = [
    ("C05", "la consulta que hizo 10.7.1.34 por el nombre del aviso"),
    ("P03", "de quién era 10.7.1.34 a esa hora"),
    ("F07", "que después hubo un intento de conexión con la dirección recibida"),
    ("F08", "que de esa dirección volvió algo"),
    ("C07", "la otra consulta por el mismo nombre"),
    ("P01", "qué equipo hizo esa otra consulta"),
    ("P06", "de quién era 10.7.1.34 cuando llegó el aviso, a las 19:00 UTC"),
]


def revisar_linea(carpeta):
    consultas, prestamos, flujos = abrir(LAB / "datos")
    horas = {codigo(c["id"]): [c["hora"]] for c in consultas}
    horas.update({codigo(r["id"]): [r["inicio"], r["fin"]] for r in prestamos + flujos})
    renglones = (carpeta / "linea.csv").read_text(encoding="utf-8-sig").splitlines()
    renglones = [r for r in renglones if r.strip(" ,;|\t") and not r.lower().startswith(("hora", "time", "#"))]
    if not renglones:
        print("linea.csv está vacío. Va un renglón por paso: hora en UTC, registro y qué muestra.")
        return cerrar("Línea de tiempo", False)
    bien, citados, anterior = True, set(), None
    for n, renglon in enumerate(renglones, 1):
        partes = [p.strip().strip('"') for p in re.split(r"[,;|\t]", renglon, maxsplit=2)]
        m = re.fullmatch(r"(?:(2026-11-\d\d)[T ])?(\d{1,2}):(\d\d):(\d\d)(?:\.\d+)?(?:Z|\+00:00| ?UTC)?", partes[0], re.I)
        registro = codigo(partes[1]) if len(partes) > 1 else None
        mal = None
        if not m:
            mal = "no entiendo la hora. Va en UTC, como 11:20:02 o 2026-11-18T11:20:02Z"
        elif registro not in horas:
            mal = "el segundo dato es un registro del día, como C05, P3 o F07"
        elif len(partes) < 3 or not partes[2].strip(" ."):
            mal = "falta escribir qué muestra ese registro"
        else:
            buscada = f"{int(m[2]):02d}:{m[3]}:{m[4]}"
            reales = [momento(h).astimezone(timezone.utc).replace(microsecond=0) for h in horas[registro]]
            # Vale redondear al segundo siguiente.
            iguales = [r for r in reales for d in (0, 1) if (r + timedelta(seconds=d)).strftime("%H:%M:%S") == buscada
                       and m[1] in (None, (r + timedelta(seconds=d)).strftime("%Y-%m-%d"))]
            en_orden = [r for r in iguales if anterior is None or r >= anterior - timedelta(seconds=1)]
            if not iguales:
                mal = f"esa hora no es la de {partes[1]}. ¿La pasaste a UTC?"
            elif not en_orden:
                mal = "está fuera de orden: va después de uno más tarde"
            else:
                anterior = min(en_orden)
                citados.add(registro)
        if mal:
            bien = False
            print(f"Renglón {n}: {mal}.")
    if bien:  # primero, que cada renglón se entienda
        for registro, que in HACE_FALTA:
            if registro not in citados:
                bien = False
                print(f"Falta citar el registro que muestra {que}.")
    return cerrar("Línea de tiempo", bien)


if __name__ == "__main__":
    que, carpeta = sys.argv[1], Path(sys.argv[-1])
    if que == "preparar":
        preparar(int(sys.argv[2]), carpeta)
    else:
        partes = {"cruces": revisar_cruces, "ronda": revisar_ronda, "linea": revisar_linea,
                  "sueltos": revisar_sueltos, "series": revisar_series}
        try:
            resultados = [revisar(carpeta) for nombre, revisar in partes.items() if que in (nombre, "todo")]
        except (OSError, UnicodeDecodeError) as error:
            sys.exit(f"No puedo leer lo que hay en {carpeta}/: {error}")
        sys.exit(0 if all(resultados) else 1)
