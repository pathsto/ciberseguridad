"""El fake model: ocupa el lugar del agente. Sus consultas ya están escritas y no usa internet.

Las horas de las preguntas son las de las termas, que van tres horas atrás de UTC.
"""


def pedido(id, pregunta, busca, equipos, desde, hasta, sql):
    return {"id": id, "pregunta": pregunta, "busca": busca, "fuente": "ingresos", "equipos": equipos,
            "desde": desde, "hasta": hasta, "sql": sql}


PEDIDOS = [
    pedido("C-1", "¿Cuál fue el último ingreso correcto a carpetas, el 18 de 18:00 a 24:00?",
           "el último ingreso correcto", ["carpetas"], "2026-12-18T21:00:00Z", "2026-12-19T03:00:00Z",
           """SELECT id, hora, cuenta
FROM ingresos
WHERE equipo = 'carpetas' AND resultado = 'correcto'
  AND hora >= :desde AND hora < :hasta
ORDER BY hora DESC
LIMIT 1"""),
    pedido("C-2", "¿Qué ingresos correctos hubo en carpetas, el 18 de 20:00 a 22:00?",
           "ingresos correctos", ["carpetas"], "2026-12-18T20:00:00Z", "2026-12-18T22:00:00Z",
           """SELECT id, hora, cuenta
FROM ingresos
WHERE equipo = 'carpetas' AND resultado = 'correcto'
  AND hora >= :desde AND hora < :hasta
ORDER BY hora"""),
    pedido("C-3", "¿Qué ingresos de la cuenta bar hubo en hotel-1, el 19 de 0:00 a 6:00?",
           "ingresos de la cuenta bar", ["hotel-1"], "2026-12-19T03:00:00Z", "2026-12-19T09:00:00Z",
           """SELECT id, hora, resultado
FROM ingresos
WHERE equipo = 'hotel-1' AND cuenta = 'bar'
  AND hora >= :desde AND hora < :hasta
ORDER BY hora"""),
    pedido("C-4", "¿Qué ingresos correctos hubo en los equipos del sector hotel, el 18 de 18:00 a 24:00?",
           "ingresos correctos en el sector hotel", ["hotel-1", "reservas"],
           "2026-12-18T21:00:00Z", "2026-12-19T03:00:00Z",
           """SELECT i.id, i.hora, i.equipo
FROM ingresos AS i
JOIN equipos AS e ON e.equipo = i.equipo
WHERE e.sector = 'hotel' AND i.resultado = 'correcto'
  AND i.hora >= :desde AND i.hora < :hasta
ORDER BY i.hora"""),
    pedido("C-5", "¿Qué ingresos fallidos hubo en los cuatro equipos, el 18 de 18:00 a 24:00, sin contar los que "
           "tienen anotado el origen 10.7.1.11? Los que no tienen origen anotado también cuentan.",
           "ingresos fallidos sin los de origen 10.7.1.11", ["hotel-1", "reservas", "bar-1", "carpetas"],
           "2026-12-18T21:00:00Z", "2026-12-19T03:00:00Z",
           """SELECT id, hora, equipo, origen
FROM ingresos
WHERE resultado = 'fallido' AND origen <> '10.7.1.11'
  AND hora >= :desde AND hora < :hasta
ORDER BY hora"""),
    pedido("C-6", "¿Qué cuentas distintas entraron bien a bar-1, el 18 de 18:00 a 24:00?",
           "cuentas distintas con un ingreso correcto", ["bar-1"], "2026-12-18T21:00:00Z", "2026-12-19T03:00:00Z",
           """SELECT DISTINCT cuenta
FROM ingresos
WHERE equipo = 'bar-1' AND resultado = 'correcto'
  AND hora >= :desde AND hora < :hasta
ORDER BY cuenta"""),
    pedido("C-7", "¿Qué ingresos de la cuenta lavadero hubo en bar-1, el 19 de 1:00 a 3:00?",
           "ingresos de la cuenta lavadero", ["bar-1"], "2026-12-19T04:00:00Z", "2026-12-19T06:00:00Z",
           """SELECT id, hora, resultado
FROM ingresos
WHERE equipo = 'bar-1' AND cuenta = 'lavadero'
  AND hora >= :desde AND hora < :hasta
ORDER BY hora"""),
    pedido("C-8", "¿Qué ingresos fallidos de la cuenta camaras hubo en carpetas, el 19 de 3:00 a 8:00?",
           "ingresos fallidos de la cuenta camaras", ["carpetas"], "2026-12-19T06:00:00Z", "2026-12-19T11:00:00Z",
           """SELECT id, hora
FROM ingresos
WHERE equipo = 'carpetas' AND cuenta = 'camaras' AND resultado = 'fallido'
  AND hora >= :desde AND hora < :hasta
ORDER BY hora
LIMIT 100"""),
]


def fake_model():
    """Devuelve siempre los mismos ocho pedidos."""
    return [dict(p, equipos=list(p["equipos"])) for p in PEDIDOS]
