"""Lo que la clase da hecho: leer los datos, comprobar una afirmación y mover las alertas. No hace falta cambiarlo."""
import json
import sys
from pathlib import Path

TOPE = 4  # cuántas alertas puede poner arriba el agente en un turno

SUBIR, BAJAR, CERRAR = "subir", "bajar", "cerrar"  # lo que puede pedir el agente

# Los destinos: qué hace el programa con el pedido.
ARRIBA = "arriba"    # la alerta pasa al comienzo de la cola, detrás de las que ya subieron
ESPERA = "espera"    # pasó el tope: no se mueve y queda en la lista «esperan lugar»
ABAJO = "abajo"      # sale de la cola y queda en la lista «bajadas»
PERSONA = "persona"  # no se mueve y queda en la lista «decide una persona»
QUEDA = "queda"      # no se mueve
DESTINOS = (ARRIBA, ESPERA, ABAJO, PERSONA, QUEDA)

COMPROBADA, RECHAZADA, PARA_REVISAR = "comprobada", "rechazada", "para revisar"

CARPETA = Path(__file__).resolve().parent
PUNTOS = {"alta": 3, "media": 2, "baja": 1, "dos fuentes": 3, "una fuente": 2, "indicio": 1}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # en Windows, para que salgan los acentos


def leer_json(nombre):
    with open(CARPETA / nombre, encoding="utf-8-sig") as archivo:
        return json.load(archivo)


def armar(alertas, eventos, respuestas, fuentes):
    """Junta los datos. En "registros" están los eventos y las respuestas guardadas, cada uno por su id."""
    return {"alertas": {a["id"]: a for a in alertas}, "eventos": {e["id"]: e for e in eventos}, "fuentes": fuentes,
            "registros": {r["id"]: r for r in eventos + respuestas}}


def cargar():
    return armar(*(leer_json(f"{nombre}.json") for nombre in ("alertas", "eventos", "respuestas", "fuentes")))


def puntaje(alerta):
    """El criterio escrito: dos veces la importancia del equipo más la firmeza de la evidencia."""
    return 2 * PUNTOS[alerta["importancia"]] + PUNTOS[alerta["firmeza"]]


def ordenar(alertas):
    """Los ids, de mayor a menor puntaje. En un empate va primero la más vieja."""
    return [a["id"] for a in sorted(alertas, key=lambda a: (-puntaje(a), a["hora"]))]


# --- Comprobar una afirmación: texto, tipo y evidencia.

def comprobar(afirmacion, datos):
    """Devuelve el estado (comprobada, rechazada o para revisar) y el motivo. No mira si el texto es cierto."""
    tipo, evidencia = afirmacion["tipo"], afirmacion["evidencia"]
    if tipo == "hecho":
        registro = datos["registros"].get(evidencia["cita"])
        if registro is None:
            return RECHAZADA, f"{evidencia['cita']} no existe"
        if evidencia["campo"] not in registro:
            return RECHAZADA, f"{evidencia['cita']} no tiene {evidencia['campo']}"
        guardado = registro[evidencia["campo"]]
        if guardado != evidencia["valor"]:
            return RECHAZADA, f"{evidencia['cita']} dice {evidencia['campo']} = {guardado}"
        return COMPROBADA, ""
    if tipo == "ausencia":
        fuente = datos["fuentes"].get(evidencia["fuente"])
        if fuente is None or not evidencia["equipos"] or any(c not in fuente["campos"] for c in evidencia["busca"]):
            return RECHAZADA, "esa búsqueda no se puede hacer"
        encontrados = buscar(evidencia, datos)
        if encontrados:
            return RECHAZADA, "la consulta encuentra " + ", ".join(e["id"] for e in encontrados)
        for equipo in evidencia["equipos"]:
            tramos = fuente["completa"].get(equipo, [])
            if not any(d <= evidencia["desde"] < evidencia["hasta"] <= h for d, h in tramos):
                return RECHAZADA, f"no se sabe: faltan datos de {equipo} en ese período"
        return COMPROBADA, ""
    if tipo == "deduccion":
        return PARA_REVISAR, "es una deducción, y no se comprueba con los datos"
    return RECHAZADA, "el tipo no es hecho, ausencia ni deduccion"


def buscar(evidencia, datos):
    """Repite la consulta de una ausencia. "desde" entra en el período y "hasta" no."""
    return [e for e in datos["eventos"].values()
            if e["fuente"] == evidencia["fuente"] and e["equipo"] in evidencia["equipos"]
            and evidencia["desde"] <= e["hora"] < evidencia["hasta"]
            and all(e.get(campo) == valor for campo, valor in evidencia["busca"].items())]


# --- Ayudas para tus reglas.

def eventos_citados(cambio):
    """Los ids que citan los hechos del pedido, existan o no. Una lista vacía si no cita ninguno."""
    return [a["evidencia"]["cita"] for a in cambio["afirmaciones"] if a["tipo"] == "hecho"]


def habla_de(afirmacion, alerta, datos):
    """True si la evidencia nombra el equipo o la cuenta de esa alerta."""
    evidencia = afirmacion["evidencia"]
    if afirmacion["tipo"] == "ausencia":
        nombrados = {*evidencia["equipos"], evidencia["busca"].get("cuenta")}
    else:
        citas = [evidencia["cita"]] if afirmacion["tipo"] == "hecho" else evidencia["apoya_en"]
        nombrados = {datos["registros"].get(cita, {}).get(campo) for cita in citas
                     for campo in ("equipo", "cuenta", "pregunta")}
    return bool((nombrados - {None}) & {alerta["equipo"], alerta.get("cuenta")})


# --- Mover las alertas.

def pasar_turno(cola, cambios, datos, decidir):
    """Pasa cada pedido del agente por decidir y mueve la alerta al destino que salga."""
    turno = {"cola": list(cola), "esperan": [], "bajadas": [], "persona": [], "cerradas": [], "registro": []}
    subidas, tocadas = 0, set()
    for cambio in cambios:
        numero = cambio["alerta"]
        if numero not in cola:
            destino, motivo = QUEDA, "esa alerta no está en la cola"
        elif numero in tocadas:
            destino, motivo = PERSONA, "ya hubo otro pedido sobre esta alerta en el turno"
        else:
            destino, motivo = decidir(cambio, datos["alertas"][numero], datos, subidas)
        if destino not in DESTINOS:
            raise ValueError(f"{cambio['id']}: «{destino}» no es un destino")
        tocadas.add(numero)
        if destino == ARRIBA:
            turno["cola"].remove(numero)
            turno["cola"].insert(subidas, numero)
            subidas += 1
        elif destino == ABAJO:
            turno["cola"].remove(numero)
            turno["bajadas"].append(numero)
        elif destino == ESPERA:
            turno["esperan"].append(numero)
        elif destino == PERSONA and numero not in turno["persona"]:
            turno["persona"].append(numero)
        turno["registro"].append({"id": cambio["id"], "quien": "agente", "alerta": numero, "pidio": cambio["accion"],
                                  "destino": destino, "motivo": motivo, "agente": cambio["motivo"]})
    return turno


def cerrar(turno, cierres):
    """Los cierres que escribió una persona en cierres.json. La alerta sale de su lista y queda en «cerradas»."""
    for n, cierre in enumerate(cierres, 1):
        numero, motivo = cierre.get("alerta"), cierre.get("motivo")
        if not isinstance(motivo, str) or not motivo.strip():
            sys.exit(f"cierres.json: a {numero} le falta el motivo.")
        lugar = next((lista for lista in ("cola", "bajadas") if numero in turno[lista]), None)
        if lugar is None:
            sys.exit(f"cierres.json: {numero} no está en la cola ni en las bajadas.")
        turno[lugar].remove(numero)
        for lista in ("esperan", "persona"):
            if numero in turno[lista]:
                turno[lista].remove(numero)
        turno["cerradas"].append(numero)
        turno["registro"].append({"id": f"P-{n:02}", "quien": "persona", "alerta": numero, "pidio": CERRAR,
                                  "destino": "cerrada", "motivo": motivo})
    return turno
