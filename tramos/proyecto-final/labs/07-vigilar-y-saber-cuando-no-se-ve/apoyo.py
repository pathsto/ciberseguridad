"""Lo que usan los programas de la etapa: la tabla común, la señal por hora y los avisos.

Tu entrega trae leer.py, con un lector por fuente, y reglas.py, con tus reglas.
"""
import csv
import importlib.util
import json
import sys
from collections import Counter
from dataclasses import dataclass, fields
from datetime import datetime, timedelta
from pathlib import Path

LAB = Path(__file__).resolve().parent
sys.path.insert(0, str(LAB))        # para que tus archivos puedan hacer «from apoyo import aviso»

ARCHIVOS = {"ingresos": "ingresos.txt", "web": "web.jsonl", "agente": "agente.jsonl",
            "base": "base.csv", "red": "red.csv"}
CON_ENCABEZADO = ("base", "red")
AVISA, NO_SE_SABE = "avisa", "no se sabe"
FORMA = "%Y-%m-%dT%H:%M:%SZ"
UNA_HORA = timedelta(hours=1)


class Problema(Exception):
    """Algo de la entrega o de los registros impide seguir. El texto dice qué."""


@dataclass
class Evento:
    """Una fila de la tabla común. Todo es texto, salvo el momento y el número de renglón."""
    momento: datetime
    fuente: str
    actor: str
    en_nombre_de: str
    accion: str
    objeto: str
    resultado: str
    origen: str
    traza: str
    renglon: int = 0


COLUMNAS = [c.name for c in fields(Evento)]
DEL_LECTOR = [c for c in COLUMNAS if c not in ("fuente", "renglon")]


def a_momento(texto):
    """AAAA-MM-DDTHH:MM:SSZ, en UTC. Una fecha que no existe da ValueError."""
    return datetime.strptime(texto, FORMA)


def a_texto(momento):
    return momento.strftime(FORMA)


def aviso(estado, eventos, motivo):
    """Lo que devuelve una regla. estado: "avisa" o "no se sabe". eventos: los que lo muestran."""
    eventos = sorted(eventos, key=lambda e: e.momento)
    if estado not in (AVISA, NO_SE_SABE):
        raise Problema(f"el estado de un aviso es «{AVISA}» o «{NO_SE_SABE}», no «{estado}»")
    if not eventos:
        raise Problema("un aviso lleva al menos un evento, para que se pueda ir a mirar")
    return {"estado": estado, "momento": eventos[-1].momento, "motivo": motivo,
            "trazas": list(dict.fromkeys(e.traza for e in eventos if e.traza != "-"))}


def redondear(momento):
    return momento.replace(minute=0, second=0, microsecond=0)


class Vista:
    """Qué se pudo ver: las horas con señal de cada fuente y los renglones rechazados."""

    def __init__(self, eventos, rechazados, sin_senal=None, desde=None, hasta=None):
        momentos = [e.momento for e in eventos]
        self.desde = desde or (min(momentos) if momentos else None)
        self.hasta = hasta or (max(momentos) if momentos else None)
        self.rechazados = rechazados
        if sin_senal is None:
            con_senal = {f: set() for f in ARCHIVOS}
            for e in eventos:
                if e.accion == "senal":
                    con_senal[e.fuente].add(redondear(e.momento))
            sin_senal = {f: {h for h in self.horas() if h not in con_senal[f]} for f in ARCHIVOS}
        self.sin_senal = sin_senal

    def horas(self, desde=None, hasta=None):
        if self.desde is None:
            return []
        hora, fin = redondear(desde or self.desde), hasta or self.hasta
        horas = []
        while hora <= fin:
            horas.append(hora)
            hora += UNA_HORA
        return horas

    def horas_sin_senal(self, fuente, desde=None, hasta=None):
        """Las horas sin señal de esa fuente entre dos momentos, con las dos puntas adentro."""
        faltan = self.sin_senal.get(fuente, ())
        return [h for h in self.horas(desde, hasta) if h in faltan]

    def rechazado_con(self, texto):
        """¿Algún renglón rechazado contiene ese texto? Sirve para buscar una traza."""
        return any(texto in r["texto"] for r in self.rechazados)


# --- Tus archivos ---

def cargar(archivo):
    archivo = Path(archivo)
    if not archivo.is_file():
        raise Problema(f"no está {archivo}")
    ficha = importlib.util.spec_from_file_location(archivo.stem, archivo)
    modulo = importlib.util.module_from_spec(ficha)
    try:
        ficha.loader.exec_module(modulo)
    except Exception as error:
        raise Problema(f"{archivo.name} no se puede cargar: {type(error).__name__}: "
                       f"{error}") from None
    return modulo


def lectores(entrega):
    funciones = getattr(cargar(Path(entrega) / "leer.py"), "LECTORES", None)
    if not isinstance(funciones, dict) or set(funciones) != set(ARCHIVOS):
        raise Problema("leer.py: LECTORES lleva las cinco fuentes: " + ", ".join(ARCHIVOS))
    return funciones


def reglas(entrega):
    lista = getattr(cargar(Path(entrega) / "reglas.py"), "REGLAS", None)
    if not isinstance(lista, list):
        raise Problema("reglas.py: falta la lista REGLAS")
    for regla in lista:
        if not isinstance(regla, dict) or not {"id", "tipo", "fuentes", "funcion"} <= set(regla):
            raise Problema("reglas.py: cada regla lleva id, tipo, fuentes y funcion")
        if not callable(regla["funcion"]):
            raise Problema(f"reglas.py: la funcion de {regla['id']} va sin comillas ni paréntesis")
        if regla["tipo"] not in ("A", "B", "C", "-"):
            raise Problema(f"reglas.py: el tipo de {regla['id']} es A, B, C o -")
        if not isinstance(regla["fuentes"], (list, tuple)) or not regla["fuentes"] \
                or set(regla["fuentes"]) - set(ARCHIVOS):
            raise Problema(f"reglas.py: las fuentes de {regla['id']} salen de: "
                           + ", ".join(ARCHIVOS))
    if len({r["id"] for r in lista}) != len(lista):
        raise Problema("reglas.py: hay dos reglas con el mismo id")
    return lista


# --- De los registros a la tabla ---

def renglones(carpeta, fuente):
    """(número, texto) de cada renglón. El encabezado de un CSV no se cuenta."""
    archivo = Path(carpeta) / "registros" / ARCHIVOS[fuente]
    if not archivo.is_file():
        raise Problema(f"no está {archivo}")
    todos = archivo.read_text("utf-8").split("\n")
    if todos and not todos[-1]:
        todos.pop()
    return [(n, r) for n, r in enumerate(todos, 1) if n > 1 or fuente not in CON_ENCABEZADO]


def leer_renglon(lector, fuente, numero, texto):
    """El evento que sale de un renglón. Si no se puede, ValueError con el motivo."""
    try:
        datos = lector(texto)
    except Exception as error:
        raise ValueError(str(error) or type(error).__name__) from None
    if not isinstance(datos, dict):
        raise ValueError("el lector no devolvió un diccionario")
    faltan = [c for c in DEL_LECTOR if datos.get(c) in (None, "")]
    if faltan:
        raise ValueError("falta " + ", ".join(faltan))
    datos = {c: datos[c] if isinstance(datos[c], str) else str(datos[c]) for c in DEL_LECTOR}
    try:
        datos["momento"] = a_momento(datos["momento"])
    except ValueError:
        raise ValueError("el momento no es una fecha válida") from None
    return Evento(fuente=fuente, renglon=numero, **datos)


@dataclass
class Lectura:
    eventos: list
    rechazados: list
    totales: dict

    def vista(self):
        return Vista(self.eventos, self.rechazados)


def leer(carpeta, funciones):
    eventos, rechazados, totales = [], [], {}
    for fuente in ARCHIVOS:
        propios = renglones(carpeta, fuente)
        totales[fuente] = len(propios)
        for numero, texto in propios:
            try:
                eventos.append(leer_renglon(funciones[fuente], fuente, numero, texto))
            except ValueError as error:
                rechazados.append({"fuente": fuente, "renglon": numero, "motivo": str(error),
                                   "texto": texto})
    eventos.sort(key=lambda e: e.momento)
    return Lectura(eventos, rechazados, totales)


def correr_regla(regla, eventos, vista):
    """Los avisos de una regla, en orden. No ve los renglones de señal: esos van en la vista."""
    sin_senal = [e for e in eventos if e.accion != "senal"]
    try:
        avisos = list(regla["funcion"](sin_senal, vista) or [])
    except Problema:
        raise
    except Exception as error:
        raise Problema(f"{regla['id']} se cortó: {type(error).__name__}: {error}") from None
    if any(not isinstance(a, dict) or "estado" not in a for a in avisos):
        raise Problema(f"{regla['id']}: cada aviso se arma con aviso(estado, eventos, motivo)")
    return sorted(avisos, key=lambda a: a["momento"])


def por_dia(avisos):
    """Cuántos «avisa» hay por día."""
    return Counter(a_texto(a["momento"])[:10] for a in avisos if a["estado"] == AVISA)


def tope(entrega):
    archivo = Path(entrega) / "tope.json"
    try:
        datos = json.loads(archivo.read_text("utf-8"))
        numero = datos["avisos_por_dia"]
    except OSError:
        raise Problema(f"no está {archivo}") from None
    except (ValueError, KeyError, TypeError):
        raise Problema("tope.json lleva avisos_por_dia y por_que") from None
    if isinstance(numero, bool) or not isinstance(numero, (int, float)) or numero <= 0:
        raise Problema("tope.json: en avisos_por_dia va un número mayor que 0, sin comillas")
    return numero


def rangos(horas):
    """Horas seguidas en un solo texto: «2026-11-10T14 a 2026-11-10T18 (5)»."""
    grupos = []
    for hora in sorted(horas):
        if grupos and hora - grupos[-1][-1] == UNA_HORA:
            grupos[-1].append(hora)
        else:
            grupos.append([hora])
    return [f"{g[0]:%Y-%m-%dT%H}" + (f" a {g[-1]:%Y-%m-%dT%H}" if len(g) > 1 else "")
            + f" ({len(g)})" for g in grupos]


def escribir_tabla(archivo, columnas, filas):
    with open(archivo, "w", encoding="utf-8", newline="") as salida:
        tabla = csv.writer(salida, lineterminator="\n")
        tabla.writerow(columnas)
        tabla.writerows(filas)
