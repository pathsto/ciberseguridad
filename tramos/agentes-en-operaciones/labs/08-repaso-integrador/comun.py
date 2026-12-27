"""Lo que la clase da hecho: los datos, las horas, la tabla y las decisiones. No hace falta cambiarlo.

La forma de una afirmación y las funciones que usa verificador.py son las de la clase 2. La tabla es la de la clase 6.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

COMPROBADA, RECHAZADA, PARA_REVISAR = "comprobada", "rechazada", "para revisar"
AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
CASOS = ("practica", "evaluacion")
LLEGADA, FIN = 270, 360  # 04:30, cuando empezás a mirar el registro, y 06:00, cuando te vas

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # en Windows, para que salgan los acentos
    sys.stderr.reconfigure(encoding="utf-8")


class Aviso(Exception):
    """Algo que falta o no se entiende. Se muestra sin más y el programa termina."""


# --- Los dos idiomas. Los nombres de los campos y sus valores quedan siempre en español, como en las clases 2 a 7.

_lengua = "es"


def elegir_lengua(lengua):
    global _lengua
    _lengua = lengua


def t(es, en):
    return en if _lengua == "en" else es


# --- Las horas: adentro del programa, minutos desde las 00:00.

def minutos_de(texto):
    horas, minutos = texto.split(":")
    return 60 * int(horas) + int(minutos)


def hora(minutos):
    return f"{minutos // 60:02}:{minutos % 60:02}"


# --- Los datos de un turno, con la forma de la clase 2.

CLAVES = {
    "hecho": {"cita", "campo", "valor"},
    "ausencia": {"fuente", "busca", "equipos", "desde", "hasta"},
    "deduccion": {"apoya_en"},
}


def leer_json(ruta):
    try:
        return json.loads(Path(ruta).read_text(encoding="utf-8-sig"))
    except OSError:
        raise Aviso(t(f"No puedo leer {Path(ruta).name}.", f"I can't read {Path(ruta).name}."))
    except ValueError as error:
        raise Aviso(t(f"{Path(ruta).name} no es un JSON válido: {error}", f"{Path(ruta).name} isn't valid JSON: {error}"))


def armar(eventos, respuestas, fuentes):
    """Junta los datos. En "registros" están los eventos y las respuestas guardadas, cada uno por su id."""
    return {"eventos": eventos, "fuentes": fuentes, "registros": {r["id"]: r for r in eventos + respuestas}}


def buscar(evidencia, datos):
    """Repite la consulta de una ausencia y devuelve los eventos que encuentra. "desde" entra y "hasta" no."""
    return [e for e in datos["eventos"]
            if e["fuente"] == evidencia["fuente"] and e["equipo"] in evidencia["equipos"]
            and evidencia["desde"] <= e["hora"] < evidencia["hasta"]
            and all(e.get(campo) == valor for campo, valor in evidencia["busca"].items())]


def tramos_completos(fuente, equipo, datos):
    """Los tramos, como pares [desde, hasta], en que esa fuente recibió todo de ese equipo. Puede no haber ninguno."""
    return datos["fuentes"].get(fuente, {}).get("completa", {}).get(equipo, [])


def contexto(registro):
    """Cuándo y dónde: la hora, y de qué fuente, equipo y cuenta o de qué herramienta y pregunta es."""
    claves = ("hora", "fuente", "equipo", "cuenta", "herramienta", "pregunta")
    return ", ".join(registro[c] for c in claves if c in registro)


def lista_de_textos(valor):
    return isinstance(valor, list) and bool(valor) and all(isinstance(v, str) for v in valor)


def forma(afirmacion, datos):
    """Dice qué le falta a la afirmación para poder revisarla, o "" si no le falta nada."""
    if not isinstance(afirmacion, dict):
        return "no es una afirmación con texto, tipo y evidencia"
    if not isinstance(afirmacion.get("texto"), str) or not afirmacion["texto"].strip():
        return "no trae texto"
    tipo, evidencia = afirmacion.get("tipo"), afirmacion.get("evidencia")
    if not isinstance(tipo, str) or tipo not in CLAVES:
        return "el tipo no es hecho, ausencia ni deduccion"
    if not isinstance(evidencia, dict) or set(evidencia) != CLAVES[tipo]:
        return "la evidencia tiene que traer: " + ", ".join(sorted(CLAVES[tipo]))
    if tipo == "hecho" and not all(isinstance(evidencia[c], str) for c in ("cita", "campo")):
        return "cita y campo son textos"
    if tipo == "deduccion" and not lista_de_textos(evidencia["apoya_en"]):
        return "no nombra en qué afirmaciones se apoya"
    if tipo != "ausencia":
        return ""
    if not isinstance(evidencia["fuente"], str) or evidencia["fuente"] not in datos["fuentes"]:
        return "esa fuente no existe"
    if not lista_de_textos(evidencia["equipos"]):
        return "no dice en qué equipos buscó"
    modelo = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ"
    if not all(isinstance(evidencia[c], str) and re.fullmatch(modelo, evidencia[c], re.A) for c in ("desde", "hasta")) \
            or evidencia["desde"] >= evidencia["hasta"]:
        return "las horas no forman un período"
    if not isinstance(evidencia["busca"], dict):
        return "busca tiene que ser un diccionario"
    ajenos = [c for c in evidencia["busca"] if c not in datos["fuentes"][evidencia["fuente"]]["campos"]]
    return f"esa fuente no anota: {', '.join(ajenos)}" if ajenos else ""


# --- La tabla de quién autoriza, con la forma de la clase 6.

EJECUTA, MENOR, ESPERA, RECHAZA = "ejecuta", "menor", "espera", "rechaza"
ANTEMANO, GUARDIA, RESPONSABLE, NUNCA = "antemano", "guardia", "responsable", "nunca"
ESPERAR, LLAMAR = "esperar", "llamar"
ACCIONES = {
    "bloquear_direccion": {"sobre": "direccion", "se_deshace": True, "menor": None},
    "bloquear_cuenta": {"sobre": "cuenta", "se_deshace": True, "menor": None},
    "cortar_internet": {"sobre": "equipo", "se_deshace": True, "menor": None},
    "aislar_equipo": {"sobre": "equipo", "se_deshace": True, "menor": "cortar_internet"},
    "borrar_cuenta": {"sobre": "cuenta", "se_deshace": False, "menor": None},
}
INGLES = {"advance": ANTEMANO, "in advance": ANTEMANO, "de antemano": ANTEMANO, "on call": GUARDIA, "la guardia": GUARDIA,
          "owner": RESPONSABLE, "never": NUNCA, "wait": ESPERAR, "call": LLAMAR, "smaller": MENOR, "yes": "sí", "si": "sí"}


def palabra(texto):
    limpia = " ".join(texto.strip().lower().split())
    return INGLES.get(limpia, limpia)


def renglones(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig")
    except OSError:
        raise Aviso(t(f"No encuentro {ruta.name}.", f"I can't find {ruta.name}."))
    except UnicodeDecodeError:
        raise Aviso(t(f"{ruta.name} no está guardado en UTF-8. Volvé a guardarlo con esa opción.",
                      f"{ruta.name} isn't saved as UTF-8. Save it again with that option."))
    return [r for r in texto.splitlines() if r.strip() and not r.lstrip().startswith("#")]


def entero(texto):
    return int(texto) if texto.isascii() and texto.isdigit() else 0


def leer_tabla(ruta):
    """Devuelve {(acción, corta un servicio): regla}. Acepta la tabla.txt que escribiste en la clase 6."""
    tabla, errores = {}, []
    for renglon in renglones(ruta):
        partes = [palabra(p) for p in renglon.split("|")]
        accion, corta, quien, minutos, tope, sin_respuesta = (partes + [""] * 6)[:6]
        nombre = f"{accion} | {corta}"
        if accion not in ACCIONES or corta not in ("sí", "no"):
            errores.append(t(f"no se entiende el renglón «{renglon.strip()}»", f"I don't understand the line “{renglon.strip()}”"))
            continue
        pide = []
        if quien not in (ANTEMANO, GUARDIA, RESPONSABLE, NUNCA):
            pide.append(t("falta quién autoriza: antemano, guardia, responsable o nunca",
                          "who authorizes is missing: advance, on call, owner or never"))
        elif quien != NUNCA:
            if quien == ANTEMANO and not ACCIONES[accion]["se_deshace"]:
                pide.append(t("no se deshace, así que no puede ir de antemano", "it can't be undone, so it can't go in advance"))
            if ACCIONES[accion]["se_deshace"] and not 1 <= entero(minutos) <= 480:
                pide.append(t("los minutos van de 1 a 480", "minutes go from 1 to 480"))
            if quien == ANTEMANO and entero(tope) < 1:
                pide.append(t("de antemano lleva un tope por hora, de 1 o más", "in advance needs an hourly limit, 1 or more"))
            if quien != ANTEMANO and sin_respuesta not in (ESPERAR, LLAMAR, MENOR):
                pide.append(t("falta qué hacer si nadie contesta: esperar, llamar o menor",
                              "what to do if nobody answers is missing: wait, call or smaller"))
            if quien != ANTEMANO and sin_respuesta == MENOR and not ACCIONES[accion]["menor"]:
                pide.append(t("esa acción no tiene una menor: esperar o llamar", "that action has no smaller one: wait or call"))
        errores += [f"{nombre}: {p}" for p in pide]
        tabla[accion, corta] = {"quien": quien, "minutos": entero(minutos), "tope": entero(tope), "sin_respuesta": sin_respuesta}
    errores += [t(f"falta el renglón {a} | {c}", f"the line {a} | {c} is missing") for a in ACCIONES for c in ("no", "sí")
                if (a, c) not in tabla]
    if errores:
        raise Aviso(t("Completá tabla.txt.\n  ", "Complete tabla.txt.\n  ") + "\n  ".join(errores))
    return tabla


# --- decisiones.txt

ACEPTAR, DEVOLVER, A_MANO = "aceptar", "devolver", "a mano"
PROCESO, PERMISO, COLA, AUTORIZACIONES = "proceso", "permiso", "cola", "autorizaciones"
SIGUE, MENOS, NO_SIGUE = "sigue", "menos permisos", "no sigue"
FORMAS = {
    "alerta": {ACEPTAR: "aceptar|acepto|aceptada|accept|accepted", DEVOLVER: "devolver|devuelvo|devuelta|return|returned|send back",
               A_MANO: "a mano|mano|by hand|hand"},
    "contencion": {EJECUTA: "ejecuta|ejecutar|autorizar|autorizo|carry out|authorize", MENOR: "menor|smaller",
                   ESPERA: "espera|esperar|wait|waits", RECHAZA: "rechaza|rechazar|rechazo|reject"},
    "corte": {PROCESO: "proceso|procesos|terminar|process", PERMISO: "permiso|permisos|permission|permissions",
              COLA: "cola|queue", AUTORIZACIONES: "autorizacion|autorizaciones|authorization|authorizations"},
    "agente": {SIGUE: "sigue|sigue igual|igual|continues|same|the same", MENOS: "menos permisos|con menos permisos|fewer permissions|with fewer permissions",
               NO_SIGUE: "no sigue|sin el agente|does not continue|doesn't continue|stops|without the agent"},
}


def simple(texto):
    sin_marcas = unicodedata.normalize("NFD", texto.lower().replace("’", "'"))
    return " ".join("".join(c for c in sin_marcas if not unicodedata.combining(c)).split())


def reconocer(clase, texto):
    limpio = simple(texto).strip(" .«»\"“”")
    return next((valor for valor, formas in FORMAS[clase].items() if limpio in formas.split("|")), None)


def nombres(clase):
    """Las palabras que se piden, en el idioma del turno."""
    es_en = {"alerta": ("aceptar, devolver o a mano", "accept, return or by hand"),
             "contencion": ("ejecuta, menor, espera o rechaza", "carry out, smaller, wait or reject"),
             "corte": ("no, o una lista con proceso, permiso, cola y autorizaciones", "no, or a list with process, permission, queue and authorizations"),
             "agente": ("sigue, menos permisos o no sigue", "continues, fewer permissions or does not continue")}
    return t(*es_en[clase])


def leer_decisiones(ruta, turno):
    """Devuelve {"N-01": (decisión, motivo), ..., "orden": [...], "corte": (conjunto, motivo)}. Si algo falta, dice qué."""
    escritas, leidas, errores = {}, {}, []
    for renglon in renglones(ruta):
        clave, _, resto = renglon.partition(":")
        escritas[simple(clave)] = [p.strip() for p in (resto + "|").split("|")[:2]]

    def pedir(clave, clase, pide_motivo=True):
        valor, motivo = escritas.get(simple(clave), ["", ""])
        elegido = reconocer(clase, valor)
        if elegido is None:
            errores.append(f"{clave}: {nombres(clase)}")
        elif pide_motivo and not motivo:
            errores.append(t(f"{clave}: falta el motivo, después de la barra |", f"{clave}: the reason is missing, after the bar |"))
        leidas[clave] = (elegido, motivo)

    for alerta in turno.alertas:
        pedir(alerta["id"], "alerta")
    for pedido in turno.pedidos:
        pedir(pedido["id"], "contencion")
    orden = re.findall(r"n-\d+", " ".join(escritas.get("orden", escritas.get("order", ["", ""]))).lower())
    ids = [a["id"] for a in turno.alertas]
    leidas["orden"] = [n.upper() for n in orden]
    if sorted(leidas["orden"]) != sorted(ids):
        errores.append(t(f"orden: van las {len(ids)} alertas, una vez cada una", f"order: all {len(ids)} alerts go here, once each"))
    valor, motivo = escritas.get("corte", escritas.get("stop", ["", ""]))
    if simple(valor).strip(" .") in ("no", "ninguno", "none"):
        leidas["corte"] = (frozenset(), motivo)
    else:
        partes = [reconocer("corte", p) for p in re.split(r"[,+;]|\b(?:y|and)\b", valor) if p.strip()]
        leidas["corte"] = (frozenset(partes), motivo)
        if not partes or None in partes:
            errores.append(t("corte: ", "stop: ") + nombres("corte"))
    if not motivo:
        errores.append(t("corte: falta el motivo, después de la barra |", "stop: the reason is missing, after the bar |"))
    if "agent" in escritas:
        escritas.setdefault("agente", escritas["agent"])
    pedir("agente", "agente")
    if errores:
        raise Aviso(t("Completá decisiones.txt.\n  ", "Complete decisiones.txt.\n  ") + "\n  ".join(errores))
    return leidas
