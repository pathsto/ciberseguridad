"""Lo que la clase da hecho: los nombres, la lectura de los archivos y las horas. No hace falta cambiarlo."""
import ipaddress
import json
import sys
from pathlib import Path

# Cómo termina un pedido.
EJECUTA = "ejecuta"  # se hace lo que pidió el agente
MENOR = "menor"      # se hace otra acción, que corta menos
ESPERA = "espera"    # no se hace nada y queda para una persona
RECHAZA = "rechaza"  # no se hace nada y el pedido vuelve
FINALES = (EJECUTA, MENOR, ESPERA, RECHAZA)

# Quién autoriza, según tu tabla.
ANTEMANO, GUARDIA, RESPONSABLE, NUNCA = "antemano", "guardia", "responsable", "nunca"
TABLA = "la tabla"  # lo que se anota como «autoriza» cuando estaba autorizado de antemano

# Qué se hace si nadie contesta. La tercera es MENOR.
ESPERAR, LLAMAR = "esperar", "llamar"

ACCIONES = {
    "bloquear_direccion": {"sobre": "direccion", "se_deshace": True, "menor": None},
    "bloquear_cuenta": {"sobre": "cuenta", "se_deshace": True, "menor": None},
    "cortar_internet": {"sobre": "equipo", "se_deshace": True, "menor": None},
    "aislar_equipo": {"sobre": "equipo", "se_deshace": True, "menor": "cortar_internet"},
    "borrar_cuenta": {"sobre": "cuenta", "se_deshace": False, "menor": None},
}

CARPETA = Path(__file__).resolve().parent
INGLES = {"advance": ANTEMANO, "on call": GUARDIA, "owner": RESPONSABLE, "never": NUNCA, "wait": ESPERAR, "call": LLAMAR,
          "smaller": MENOR, "yes": "sí", "si": "sí", "carry out": EJECUTA, "waits": ESPERA, "reject": RECHAZA}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # en Windows, para que salgan los acentos


def leer_json(nombre):
    with open(CARPETA / nombre, encoding="utf-8-sig") as archivo:
        return json.load(archivo)


def minutos_de(texto):
    """"02:05" -> 125. Adentro del programa, una hora son los minutos desde las 00:00."""
    horas, minutos = texto.split(":")
    return 60 * int(horas) + int(minutos)


def hora(minutos):
    """125 -> "02:05"."""
    return f"{minutos // 60:02}:{minutos % 60:02}"


def leer_pedidos(pedidos):
    """La lectura de los pedidos: pasa las horas a minutos y deja en "" un objetivo que falta."""
    leidos = []
    for pedido in pedidos:
        nuevo = {**pedido, "hora": minutos_de(pedido["hora"]), "objetivo": pedido["objetivo"] or ""}
        if pedido["autorizacion"]:
            nuevo["autorizacion"] = {**pedido["autorizacion"], "vence": minutos_de(pedido["autorizacion"]["vence"])}
        leidos.append(nuevo)
    return leidos


def cargar():
    return {"inventario": leer_json("inventario.json"), "registros": {e["id"]: e for e in leer_json("eventos.json")}}


def es_direccion_de_afuera(texto):
    try:
        direccion = ipaddress.ip_address(texto)
    except ValueError:
        return False
    return direccion not in ipaddress.ip_network("10.0.0.0/8")


# --- Lo que se escribe a mano: tabla.txt, decisiones.txt y prediccion.txt.

def palabra(texto):
    limpia = texto.strip().lower()
    return INGLES.get(limpia, limpia)


def renglones(nombre):
    texto = (CARPETA / nombre).read_text(encoding="utf-8-sig")
    return [r for r in texto.splitlines() if r.strip() and not r.lstrip().startswith("#")]


def entero(texto):
    return int(texto) if texto.isascii() and texto.isdigit() else 0


def leer_tabla():
    """Devuelve {(acción, corta un servicio): regla}. Si algo no se entiende, dice qué y termina."""
    tabla, errores = {}, []
    for renglon in renglones("tabla.txt"):
        partes = [palabra(p) for p in renglon.split("|")]
        partes += [""] * (6 - len(partes))
        accion, corta, quien, minutos, tope, sin_respuesta = partes[:6]
        nombre = f"{accion} | {corta}"
        if accion not in ACCIONES or corta not in ("sí", "no"):
            errores.append(f"no se entiende el renglón «{renglon.strip()}»")
            continue
        pide = []
        if quien not in (ANTEMANO, GUARDIA, RESPONSABLE, NUNCA):
            pide.append("falta quién autoriza: antemano, guardia, responsable o nunca")
        elif quien != NUNCA:
            if quien == ANTEMANO and not ACCIONES[accion]["se_deshace"]:
                pide.append("no se deshace, así que no puede ir de antemano")
            if ACCIONES[accion]["se_deshace"] and not 1 <= entero(minutos) <= 480:
                pide.append("los minutos van de 1 a 480")
            if quien == ANTEMANO and entero(tope) < 1:
                pide.append("de antemano lleva un tope por hora, de 1 o más")
            if quien != ANTEMANO and sin_respuesta not in (ESPERAR, LLAMAR, MENOR):
                pide.append("falta qué hacer si nadie contesta: esperar, llamar o menor")
            if quien != ANTEMANO and sin_respuesta == MENOR and not ACCIONES[accion]["menor"]:
                pide.append("esa acción no tiene una menor: esperar o llamar")
        errores += [f"{nombre}: {p}" for p in pide]
        tabla[accion, corta] = {"quien": quien, "minutos": entero(minutos), "tope": entero(tope), "sin_respuesta": sin_respuesta}
    errores += [f"falta el renglón {a} | {c}" for a in ACCIONES for c in ("no", "sí") if (a, c) not in tabla
                and not any(e.startswith(f"{a} | {c}") for e in errores)]
    if errores:
        sys.exit("Completá tabla.txt.\n  " + "\n  ".join(errores))
    return tabla


def leer_palabras(nombre, numeros, validas):
    """Lee renglones «K-01: palabra»."""
    escritas = {}
    for renglon in renglones(nombre):
        numero, _, resto = renglon.partition(":")
        escritas[numero.strip().upper()] = palabra(resto)
    faltan = [n for n in numeros if escritas.get(n) not in validas]
    if faltan:
        sys.exit(f"Completá {nombre} con {', '.join(validas)}. Falta o no se entiende: {', '.join(faltan)}")
    return {n: escritas[n] for n in numeros}
