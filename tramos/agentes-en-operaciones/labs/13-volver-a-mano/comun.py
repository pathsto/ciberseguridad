"""Lo que la clase da hecho: arma las semanas y carga tu archivo. No hace falta cambiarlo.

Las decisiones no salen de ningún modelo: las inventa este programa, siempre iguales. Leerlo antes te cuenta qué pasó.
"""
import random
import sys
from datetime import datetime, timedelta

FUENTES = ("correo", "ingresos", "web", "equipos")
PARTES = (0.35, 0.30, 0.20, 0.15)  # qué parte de las alertas trae cada fuente
PRIORIDADES = ("alta", "media", "baja")
MUESTRA = 40
CAMBIO = datetime(2026, 11, 3, 10, 0)  # el filtro de correo da vuelta su escala
ARREGLO = datetime(2026, 11, 16, 0, 0)  # el agente la lee bien
# La semilla está elegida para que las ocho semanas sirvan de ejemplo.
TANDAS = {"ocho": ("A", datetime(2026, 10, 5), 115), "tranquilas": ("T", datetime(2026, 8, 10), 1)}
CAMBIOS = [  # lo que se anotó en el cuaderno de cambios: fecha, en español, en inglés
    (datetime(2026, 10, 21, 9, 0), "web: el servidor pasó a llamarse web-2. Los campos son los mismos.",
     "web: the server is now called web-2. The fields are the same."),
    (datetime(2026, 11, 3, 10, 0), "correo: versión nueva del filtro. La gravedad va de 1 a 5 y ahora 5 es la más grave; antes era 1.",
     "correo: new version of the filter. Severity goes from 1 to 5 and now 5 is the most serious; it used to be 1."),
    (datetime(2026, 11, 5, 15, 0), "equipos: se sumaron dos computadoras del bar. Los campos son los mismos.",
     "equipos: two computers from the bar were added. The fields are the same."),
    (datetime(2026, 11, 16, 0, 0), "agente: Damián corrigió cómo lee la gravedad de correo.",
     "agent: Damián corrected how it reads the severity of correo."),
]

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # en Windows, para que salgan los acentos


def _elegir(azar, opciones, partes):
    tiro = azar.random()
    for opcion, parte in zip(opciones, partes):
        tiro -= parte
        if tiro < 0:
            return opcion
    return opciones[-1]


def armar(tanda):
    """Ocho semanas. Cada una es una lista de decisiones, en orden, y cada decisión es un diccionario."""
    letra, inicio, semilla = TANDAS[tanda]
    azar = random.Random(semilla)
    semanas = []
    for n in range(8):
        lunes = inicio + timedelta(days=7 * n)
        minutos = sorted(int(azar.random() * 7 * 24 * 60) for _ in range(285 + int(azar.random() * 30)))
        semana = [_decision(azar, f"{letra}{n + 1}-{i:03d}", lunes + timedelta(minutes=m)) for i, m in enumerate(minutos, 1)]
        sorteo = sorted((azar.random(), d["id"]) for d in semana)
        elegidas = {i for _, i in sorteo[:MUESTRA]}
        for d in semana:
            d["en_muestra"] = d["id"] in elegidas
        semanas.append(semana)
    return semanas


def _decision(azar, ident, momento):
    fuente = _elegir(azar, FUENTES, PARTES)
    persona = _elegir(azar, PRIORIDADES, (0.2, 0.3, 0.5))
    gravedad = {"alta": 1, "media": 3, "baja": 4}[persona] + int(azar.random() * 2) - (persona == "media") * int(azar.random() * 2)
    agente = persona
    if azar.random() < 0.05:  # se equivoca un poco siempre
        agente = {"alta": "media", "baja": "media", "media": "alta" if azar.random() < 0.5 else "baja"}[persona]
    if fuente == "correo" and momento >= CAMBIO:
        gravedad = 6 - gravedad
        if momento < ARREGLO:
            agente = {"alta": "baja", "media": "media", "baja": "alta"}[persona]
    return {"id": ident, "momento": momento, "fuente": fuente, "gravedad": gravedad, "agente": agente, "persona": persona,
            "resumen_distinto": azar.random() < 0.02, "seguridad": 0.86 + 0.12 * azar.random()}


def distintas(semana):
    """Cuántas de las 40 de la muestra salieron distintas, por tarea."""
    muestra = [d for d in semana if d["en_muestra"]]
    return {"prioridad": sum(d["agente"] != d["persona"] for d in muestra),
            "resumen": sum(d["resumen_distinto"] for d in muestra)}


def cargar_umbrales(en):
    """Tu archivo. Un error de escritura se avisa acá, como una sangría de más."""
    try:
        import umbrales
        return umbrales.UMBRALES, umbrales.siguiente
    except Exception as error:
        sys.exit(f"umbrales.py: {'cannot be loaded' if en else 'no se puede cargar'}: {type(error).__name__}: {error}")


def problemas_de(umbrales, en):
    """Qué le falta a cada tarea para poder usarse. Una lista vacía dice que están completos."""
    falta = []
    for tarea in ("prioridad", "resumen"):
        u = umbrales.get(tarea) if isinstance(umbrales, dict) else None
        claves = ("quitar", "dejar", "volver_hasta", "volver_semanas")
        if not isinstance(u, dict) or any(type(u.get(c)) is not int for c in claves):
            falta.append((tarea, "each threshold has to be a whole number" if en else "cada umbral tiene que ser un número entero"))
        elif not 1 <= u["quitar"] <= u["dejar"] <= MUESTRA:
            falta.append((tarea, "it has to be 1 <= quitar <= dejar <= 40" if en else "tiene que ser 1 <= quitar <= dejar <= 40"))
        elif not 0 <= u["volver_hasta"] < u["quitar"]:
            falta.append((tarea, "volver_hasta has to be lower than quitar, and 0 or more" if en
                          else "volver_hasta tiene que ser menor que quitar, y 0 o más"))
        elif u["volver_semanas"] < 1:
            falta.append((tarea, "volver_semanas has to be 1 or more" if en else "volver_semanas tiene que ser 1 o más"))
    return falta
