"""Lo que la clase da hecho: leer los datos, repetir una consulta y revisar la forma. No hace falta cambiarlo."""
import json
import sys
from pathlib import Path

COMPROBADA = "comprobada"
RECHAZADA = "rechazada"
PARA_REVISAR = "para revisar"

CARPETA = Path(__file__).resolve().parent
CLAVES = {
    "hecho": {"cita", "campo", "valor"},
    "ausencia": {"fuente", "busca", "equipos", "desde", "hasta"},
    "deduccion": {"apoya_en"},
}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # en Windows, para que salgan los acentos


def leer_json(ruta):
    with open(ruta, encoding="utf-8") as archivo:
        return json.load(archivo)


def armar(eventos, respuestas, fuentes):
    """Junta los datos. En "registros" están los eventos y las respuestas guardadas, cada uno por su id."""
    return {"eventos": eventos, "fuentes": fuentes, "registros": {r["id"]: r for r in eventos + respuestas}}


def cargar():
    return armar(*(leer_json(CARPETA / f"{nombre}.json") for nombre in ("eventos", "respuestas", "fuentes")))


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
    if tipo == "ausencia":
        return forma_ausencia(evidencia, datos)
    return ""


def lista_de_textos(valor):
    return isinstance(valor, list) and bool(valor) and all(isinstance(v, str) for v in valor)


def forma_ausencia(evidencia, datos):
    if not isinstance(evidencia["fuente"], str) or evidencia["fuente"] not in datos["fuentes"]:
        return "esa fuente no existe"
    if not lista_de_textos(evidencia["equipos"]):
        return "no dice en qué equipos buscó"
    if not all(es_hora(evidencia[c]) for c in ("desde", "hasta")) or evidencia["desde"] >= evidencia["hasta"]:
        return "las horas no forman un período"
    if not isinstance(evidencia["busca"], dict):
        return "busca tiene que ser un diccionario"
    # Si la fuente no anota un campo, buscar por él da siempre cero.
    ajenos = [c for c in evidencia["busca"] if c not in datos["fuentes"][evidencia["fuente"]]["campos"]]
    return f"esa fuente no anota: {', '.join(ajenos)}" if ajenos else ""


def es_hora(texto):
    """Año-mes-díaThora:minuto:segundoZ, con todas las cifras: así, comparar los textos es comparar las horas."""
    modelo = "0000-00-00T00:00:00Z"
    return (isinstance(texto, str) and len(texto) == len(modelo)
            and all((t in "0123456789") if m == "0" else t == m for t, m in zip(texto, modelo)))
