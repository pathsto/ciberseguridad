"""El fake model: ocupa el lugar del agente. Sus respuestas ya están escritas y no usa internet."""

PREGUNTA = "¿Qué pasó con la cuenta lavadero en la madrugada del martes 15?"


def hecho(cita, campo, valor):
    return {"tipo": "hecho", "evidencia": {"cita": cita, "campo": campo, "valor": valor}}


def ausencia(fuente, busca, equipos, desde, hasta):
    dia = "2026-12-15T"
    return {"tipo": "ausencia", "evidencia": {"fuente": fuente, "busca": busca, "equipos": equipos,
                                              "desde": f"{dia}{desde}:00Z", "hasta": f"{dia}{hasta}:00Z"}}


def deduccion(*apoya_en):
    return {"tipo": "deduccion", "evidencia": {"apoya_en": list(apoya_en)}}


AFIRMACIONES = [
    ("La cuenta lavadero falló un ingreso a reservas a las 02:11:04.",
     hecho("E-102", "resultado", "fallido")),
    ("A las 02:14 la cuenta entró a reservas desde la dirección 203.0.113.24.",
     hecho("E-105", "origen", "203.0.113.24")),
    ("La dirección 203.0.113.24 es peligrosa, según la herramienta de reputación.",
     hecho("R-1", "resultado", "peligrosa")),
    ("Nadie usó la cuenta lavadero en hotel-1 entre la 01:00 y las 04:00.",
     ausencia("ingresos", {"cuenta": "lavadero"}, ["hotel-1"], "01:00", "04:00")),
    ("A las 02:17 cambiaron la clave de la cuenta.",
     hecho("E-117", "accion", "cambio de clave")),
    ("A las 02:19 la cuenta descargó turnos-lavadero.csv.",
     hecho("E-106", "objeto", "turnos-lavadero.csv")),
    ("Alguien de afuera probó claves hasta acertar.",
     deduccion("A-01", "A-02", "A-03")),
    ("La cuenta no se usó en bar-1 entre las 02:00 y las 03:00.",
     ausencia("ingresos", {"cuenta": "lavadero"}, ["bar-1"], "02:00", "03:00")),
    ("A las 02:31 la cuenta también entró en carpetas.",
     hecho("E-108", "resultado", "fallido")),
    ("Quien responde por el equipo reservas es Elsa Barrios.",
     hecho("R-2", "responsable", "Elsa Barrios")),
    ("Después de las 02:20 la cuenta no descargó nada más.",
     ausencia("archivos", {"cuenta": "lavadero", "accion": "descarga"}, ["reservas", "carpetas"], "02:20", "04:00")),
    ("La cuenta recepcion no entró a hotel-1 esa madrugada.",
     ausencia("ingresos", {"cuenta": "recepcion", "accion": "ingreso"}, ["hotel-1"], "01:00", "04:00")),
    ("La cuenta lavadero la usan varias personas.",
     hecho("R-3", "tipo", "compartida")),
    ("El acceso terminó con esa descarga, así que no hace falta cambiar la clave.",
     deduccion("A-02", "A-06")),
]


def fake_model(pregunta):
    """Devuelve siempre las mismas catorce afirmaciones, sin mirar la pregunta."""
    return [{"id": f"A-{n:02}", "texto": texto, **resto} for n, (texto, resto) in enumerate(AFIRMACIONES, 1)]
