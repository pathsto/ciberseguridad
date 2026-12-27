"""Lee los datos, tu criterio y tu reparto. No hace falta cambiarlo."""
import csv
import json
import re
import sys
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
TIPOS = ["ingreso", "correo", "programa", "descarga"]
FORMAS = {"cerrar_todo": "cerrar todo", "regla": "regla fija", "sola": "Elsa sola", "con_agente": "Elsa con el agente"}
OTROS_NOMBRES = {"ingresos": "ingreso", "correos": "correo", "programas": "programa", "descargas": "descarga",
                 "sign-in": "ingreso", "sign-ins": "ingreso", "email": "correo", "emails": "correo",
                 "program": "programa", "programs": "programa", "download": "descarga", "downloads": "descarga"}
CON_AGENTE = {"agente", "con agente", "con el agente", "elsa con el agente", "agent", "with the agent",
              "elsa with the agent"}
SOLA = {"persona", "persona sola", "sola", "elsa", "elsa sola", "person", "person alone", "elsa alone",
        "más casos", "mas casos", "juntar más casos", "juntar mas casos", "more cases", "gather more cases"}


def leer_tanda(numero):
    with open(CARPETA / f"tanda-{numero}.csv", encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))


def leer_costos():
    return json.loads((CARPETA / "costos.json").read_text(encoding="utf-8"))


def leer_renglones(nombre):
    """Los renglones «clave: valor» de un archivo de texto, sin los que empiezan con #."""
    leidos = {}
    for renglon in (CARPETA / nombre).read_text(encoding="utf-8-sig").splitlines():
        if ":" in renglon and not renglon.lstrip().startswith("#"):
            clave, _, valor = renglon.partition(":")
            leidos[" ".join(clave.lower().split())] = " ".join(valor.lower().split()).rstrip(".")
    return leidos


def entero(texto):
    """El único número entero de «5», «hasta 5» o «cero». None si no hay uno solo."""
    if texto in ("cero", "ninguno", "zero", "none"):
        return 0
    numeros = re.findall(r"\d+", texto)
    return int(numeros[0]) if len(numeros) == 1 and not re.search(r"[-%.,]", texto) else None


def leer_criterio():
    leido = leer_renglones("criterio.txt")
    perdidos = entero(leido.get("perdidos", ""))
    de_mas = entero(leido.get("de más", leido.get("de mas", "")))
    nombres = [n for n in re.split(r"\s*(?:[,;]|\by\b|\be\b|\band\b)\s*", leido.get("ninguno de", "")) if n]
    tipos = [OTROS_NOMBRES.get(n, n) for n in nombres]
    if tipos in (["todos"], ["all"]):
        tipos = TIPOS
    faltan = []
    if perdidos is None:
        faltan.append("«perdidos» lleva un número entero")
    if not tipos or any(t not in TIPOS for t in tipos):
        faltan.append("«ninguno de» lleva uno o más de estos tipos: " + ", ".join(TIPOS))
    if de_mas is None:
        faltan.append("«de más» lleva un número entero")
    if faltan:
        sys.exit("Antes de contar, completá criterio.txt: " + "; ".join(faltan) + ".")
    return {"perdidos": perdidos, "ninguno": [t for t in TIPOS if t in tipos], "de_mas": de_mas}


def texto_criterio(criterio):
    return (f"hasta {criterio['perdidos']} perdidos, ninguno de {', '.join(criterio['ninguno'])}, "
            f"hasta {criterio['de_mas']} de más")


def recordar_criterio(criterio):
    """Guarda el criterio de la primera cuenta y avisa si después cambió."""
    archivo, texto = CARPETA / "criterio-usado.txt", texto_criterio(criterio)
    if not archivo.exists():
        archivo.write_text(texto + "\n", encoding="utf-8")
    primero = archivo.read_text(encoding="utf-8").strip()
    return "" if primero == texto else f"Cambió después de la primera cuenta. Antes decía: {primero}"


def leer_reparto():
    leido = leer_renglones("reparto.txt")
    faltan = [t for t in TIPOS if leido.get(t) not in CON_AGENTE | SOLA]
    if faltan:
        sys.exit("Antes de seguir, completá reparto.txt con agente, persona o más casos.\n"
                 "Faltan o no se entienden: " + ", ".join(faltan))
    return {t: "con_agente" if leido[t] in CON_AGENTE else "sola" for t in TIPOS}


def sumar_reparto(alertas, costos, reparto):
    """Agrega la forma «reparto»: en cada tipo de alerta, lo que decidió la forma que elegiste."""
    for alerta in alertas:
        alerta["reparto"] = alerta[reparto[alerta["tipo"]]]
    for tabla in ("minutos", "modelo"):
        costos[tabla]["reparto"] = {t: costos[tabla][forma][t] for t, forma in reparto.items()}


def motivos(perdidos, de_mas, perdidos_por_tipo, criterio):
    """Qué partes del criterio no se cumplen. Lista vacía si se cumple todo."""
    lista = []
    if perdidos > criterio["perdidos"]:
        lista.append(f"pierde {perdidos}")
    lista += [f"pierde {perdidos_por_tipo[t]} de {t}" for t in criterio["ninguno"] if perdidos_por_tipo[t]]
    if de_mas > criterio["de_mas"]:
        lista.append(f"escala {de_mas} de más")
    return lista
