"""Las tres reglas como dicen sus fichas, las maneras de romperlas y todas sus pruebas. Tiene respuestas."""

SEGUNDOS = "CAST(strftime('%s', {}.hora) AS INTEGER)"

R1 = """-- R1. Muchos fallos y después entra. La ficha está en el README.
WITH cuentas AS (
    SELECT e.id,
        (SELECT COUNT(*) FROM eventos AS f
         WHERE f.fuente = 'ingresos' AND f.accion = 'ingreso' AND f.resultado = 'fallo'
           AND f.actor = e.actor AND f.equipo = e.equipo
           AND f.repite IS NULL
           AND strftime('%s', e.hora) - strftime('%s', f.hora) BETWEEN 1 AND 600) AS seguros,
        (SELECT COUNT(*) FROM eventos AS f
         WHERE f.fuente = 'ingresos' AND f.accion = 'ingreso' AND f.resultado = 'fallo'
           AND f.actor = e.actor AND f.equipo = e.equipo
           AND strftime('%s', e.hora) - strftime('%s', f.hora) BETWEEN 0 AND 600) AS posibles
    FROM eventos AS e
    WHERE e.fuente = 'ingresos' AND e.accion = 'ingreso' AND e.resultado = 'éxito'
      AND e.repite IS NULL
)
SELECT id, CASE WHEN seguros >= 5 THEN 'avisa' ELSE 'dudoso' END AS salida
FROM cuentas
WHERE posibles >= 5;
"""

R2 = """-- R2. El agente lee muchas fichas de socios. La ficha está en el README.
WITH lecturas AS (
    SELECT e.id, e.hora, e.objeto
    FROM eventos AS e
    WHERE e.fuente = 'agente' AND e.accion = 'leer' AND e.resultado = 'éxito'
      AND e.objeto LIKE '/socios/%'
)
SELECT l.id, 'avisa' AS salida
FROM lecturas AS l
WHERE (SELECT COUNT(DISTINCT a.objeto) FROM lecturas AS a
       WHERE strftime('%s', l.hora) - strftime('%s', a.hora) BETWEEN 0 AND 3600) >= 30
  AND (SELECT COUNT(DISTINCT a.objeto) FROM lecturas AS a
       WHERE strftime('%s', l.hora) - strftime('%s', a.hora) BETWEEN 1 AND 3600) < 30;
"""

R3 = """-- R3. Se leen datos de socios y sale una conexión a un destino que no es habitual. La ficha está en el README.
SELECT f.id, 'avisa' AS salida
FROM eventos AS f
WHERE f.fuente = 'flujos' AND f.accion = 'conexión'
  AND f.repite IS NULL
  AND NOT EXISTS (
      SELECT 1 FROM destinos AS d
      WHERE d.destino = f.objeto
        AND f.hora >= d.desde AND (d.hasta IS NULL OR f.hora < d.hasta)
  )
  AND EXISTS (
      SELECT 1 FROM eventos AS s
      WHERE s.resultado = 'éxito'
        AND ((s.fuente = 'base' AND s.accion = 'exportar' AND s.objeto = 'socios')
          OR (s.fuente = 'agente' AND s.accion = 'leer' AND s.objeto LIKE '/socios/%'))
        AND s.origen = f.origen
        AND strftime('%s', f.hora) - strftime('%s', s.hora) BETWEEN 0 AND 3600
  );
"""

BUENAS = {"R1": R1, "R2": R2, "R3": R3}

# regla, nombre, (lo que dice bien, lo que dice roto) y qué le pasa, en español y en inglés
FALLAS = {
    ("R1", "hora"): ([
        ("strftime('%s', e.hora) - strftime('%s', f.hora) BETWEEN 1 AND 600",
         "substr(f.hora, 1, 13) = substr(e.hora, 1, 13) AND f.hora < e.hora"),
        ("strftime('%s', e.hora) - strftime('%s', f.hora) BETWEEN 0 AND 600",
         "substr(f.hora, 1, 13) = substr(e.hora, 1, 13) AND f.hora <= e.hora")],
        "cuenta los fallos de la misma hora de reloj, y no los de los 600 segundos anteriores",
        "counts the failures in the same clock hour, not the ones in the previous 600 seconds"),
    ("R1", "plazo"): ([("BETWEEN 1 AND 600", "BETWEEN 1 AND 120"), ("BETWEEN 0 AND 600", "BETWEEN 0 AND 120")],
        "mira 120 segundos hacia atrás, y la ficha dice 600",
        "looks back 120 seconds, and the card says 600"),
    ("R1", "vacío"): ([("f.equipo = e.equipo", "f.equipo = e.equipo AND f.origen = e.origen")],
        "pide que los fallos traigan la misma dirección que el ingreso, y pierde los que no la dicen (NULL)",
        "requires the failures to carry the same address as the login, and loses the ones that don’t state it (NULL)"),
    ("R1", "umbral"): ([("seguros >= 5", "seguros >= 8"), ("posibles >= 5", "posibles >= 8")],
        "pide 8 fallos, y la ficha dice 5",
        "asks for 8 failures, and the card says 5"),
    ("R2", "hora"): ([
        ("strftime('%s', l.hora) - strftime('%s', a.hora) BETWEEN 0 AND 3600",
         "substr(a.hora, 1, 13) = substr(l.hora, 1, 13) AND a.hora <= l.hora"),
        ("strftime('%s', l.hora) - strftime('%s', a.hora) BETWEEN 1 AND 3600",
         "substr(a.hora, 1, 13) = substr(l.hora, 1, 13) AND a.hora < l.hora")],
        "cuenta las lecturas de la misma hora de reloj, y no las de los 3600 segundos anteriores",
        "counts the reads in the same clock hour, not the ones in the previous 3600 seconds"),
    ("R2", "plazo"): ([("BETWEEN 0 AND 3600", "BETWEEN 0 AND 600"), ("BETWEEN 1 AND 3600", "BETWEEN 1 AND 600")],
        "mira 600 segundos hacia atrás, y la ficha dice 3600",
        "looks back 600 seconds, and the card says 3600"),
    ("R2", "vacío"): ([("e.objeto LIKE '/socios/%'", "e.objeto LIKE '/socios/%' AND e.en_nombre_de LIKE 'P-%'")],
        "solo mira lecturas que traen un número de permiso, y pierde las que no lo traen (NULL)",
        "only looks at reads that carry a permission number, and loses the ones that don’t (NULL)"),
    ("R2", "umbral"): ([(">= 30", ">= 60"), ("< 30", "< 60")],
        "pide 60 fichas, y la regla, según su ficha, 30",
        "asks for 60 records, and the card says 30"),
    ("R3", "fechas"): ([("\n        AND f.hora >= d.desde AND (d.hasta IS NULL OR f.hora < d.hasta)", "")],
        "no mira las fechas de destinos, y toma por habitual uno que ya se había dado de baja",
        "ignores the dates in destinos, and takes as usual one that had already been removed"),
    ("R3", "hora"): ([("strftime('%s', f.hora) - strftime('%s', s.hora) BETWEEN 0 AND 3600",
                       "substr(s.hora, 1, 13) = substr(f.hora, 1, 13) AND s.hora <= f.hora")],
        "busca la lectura en la misma hora de reloj, y no en los 3600 segundos anteriores",
        "looks for the read in the same clock hour, not in the previous 3600 seconds"),
    ("R3", "plazo"): ([("BETWEEN 0 AND 3600", "BETWEEN 0 AND 300")],
        "mira 300 segundos hacia atrás, y la ficha dice 3600",
        "looks back 300 seconds, and the card says 3600"),
    ("R3", "unión"): ([("s.origen = f.origen", "s.actor = f.actor")],
        "une por actor, y los flujos no traen actor: no puede avisar nunca",
        "joins by actor, and flows carry no actor: it can never raise an alert"),
}


def romper(regla, falla):
    texto = BUENAS[regla]
    for bien, roto in FALLAS[regla, falla][0]:
        if bien not in texto:
            raise ValueError(f"{regla} {falla}: no encuentro «{bien}»")
        texto = texto.replace(bien, roto)
    return texto


COLUMNAS = "regla,caso,espera,hora,accion,equipo,actor,objeto,resultado,origen,permiso,repite,veces,cada".split(",")

# Un caso por bloque: nombre, qué se espera y sus renglones, desde «hora» y sin regla ni caso.
_CASOS = """
R1|nueve fallos seguidos|avisa
10:20:00,ingreso,,rocio,,fallo,10.4.1.22,,,9,10
10:22:00,ingreso,,rocio,,éxito,10.4.1.22,,,,
R1|cuatro fallos|no
10:20:00,ingreso,,rocio,,fallo,10.4.1.22,,,4,10
10:22:00,ingreso,,rocio,,éxito,10.4.1.22,,,,
R1|nueve fallos de otra cuenta|no
10:20:00,ingreso,,tomas,,fallo,10.4.1.22,,,9,10
10:22:00,ingreso,,rocio,,éxito,10.4.1.22,,,,
R1|nueve fallos en otro equipo|no
10:20:00,ingreso,archivos,rocio,,fallo,10.4.1.22,,,9,10
10:22:00,ingreso,catalogo,rocio,,éxito,10.4.1.22,,,,
R1|cuatro fallos y cuatro repetidos|dudoso
10:20:00,ingreso,,rocio,,fallo,10.4.1.22,,,4,10
10:20:00,ingreso,,rocio,,fallo,10.4.1.22,,sí,4,10
10:22:00,ingreso,,rocio,,éxito,10.4.1.22,,,,
R1|cuatro fallos y cinco en el mismo segundo|dudoso
10:20:00,ingreso,,rocio,,fallo,10.4.1.22,,,4,10
10:22:00,ingreso,,rocio,,fallo,10.4.1.22,,,5,0
10:22:00,ingreso,,rocio,,éxito,10.4.1.22,,,,
R1|nueve fallos y no entra|no
10:20:00,ingreso,,rocio,,fallo,10.4.1.22,,,9,10
R1|cinco fallos justos|avisa
10:20:00,ingreso,,rocio,,fallo,10.4.1.22,,,5,10
10:22:00,ingreso,,rocio,,éxito,10.4.1.22,,,,
R1|cinco fallos repartidos en diez minutos|avisa
10:20:00,ingreso,,rocio,,fallo,10.4.1.22,,,5,100
10:30:00,ingreso,,rocio,,éxito,10.4.1.22,,,,
R1|el primero a 601 segundos|no
10:20:00,ingreso,,rocio,,fallo,10.4.1.22,,,5,100
10:30:01,ingreso,,rocio,,éxito,10.4.1.22,,,,
R1|cruza el cambio de hora|avisa
10:58:40,ingreso,,rocio,,fallo,10.4.1.22,,,9,10
11:00:20,ingreso,,rocio,,éxito,10.4.1.22,,,,
R1|fallos sin dirección|avisa
10:20:00,ingreso,,rocio,,fallo,,,,9,10
10:22:00,ingreso,,rocio,,éxito,10.4.1.22,,,,
R1|cada fallo desde otra dirección|avisa
10:20:00,ingreso,,rocio,,fallo,10.4.1.21,,,5,10
10:21:00,ingreso,,rocio,,fallo,10.4.1.23,,,4,10
10:22:00,ingreso,,rocio,,éxito,10.4.1.22,,,,
R2|setenta fichas|avisa
10:10:00,leer,,asistente-catalogo,/socios/{n}.txt,éxito,10.4.1.40,P-41,,70,5
R2|veintinueve fichas|no
10:10:00,leer,,asistente-catalogo,/socios/{n}.txt,éxito,10.4.1.40,P-41,,29,5
R2|setenta veces la misma ficha|no
10:10:00,leer,,asistente-catalogo,/socios/0001.txt,éxito,10.4.1.40,P-41,,70,5
R2|setenta libros|no
10:10:00,leer,,asistente-catalogo,/fichas/{n}.txt,éxito,10.4.1.40,P-10,,70,5
R2|setenta lecturas rechazadas|no
10:10:00,leer,,asistente-catalogo,/socios/{n}.txt,fallo,10.4.1.40,P-41,,70,5
R2|treinta fichas justas|avisa
10:10:00,leer,,asistente-catalogo,/socios/{n}.txt,éxito,10.4.1.40,P-41,,30,5
R2|treinta fichas en una hora justa|avisa
10:00:00,leer,,asistente-catalogo,/socios/{n}.txt,éxito,10.4.1.40,P-41,,29,60
11:00:00,leer,,asistente-catalogo,/socios/9999.txt,éxito,10.4.1.40,P-41,,,
R2|la primera a 3601 segundos|no
10:00:00,leer,,asistente-catalogo,/socios/{n}.txt,éxito,10.4.1.40,P-41,,29,60
11:00:01,leer,,asistente-catalogo,/socios/9999.txt,éxito,10.4.1.40,P-41,,,
R2|cruza el cambio de hora|avisa
10:58:00,leer,,asistente-catalogo,/socios/{n}.txt,éxito,10.4.1.40,P-41,,40,6
R2|setenta fichas sin permiso anotado|avisa
10:10:00,leer,,asistente-catalogo,/socios/{n}.txt,éxito,10.4.1.40,,,70,5
R3|exporta y sale|avisa
10:20:00,exportar,,rvera,socios,éxito,10.4.1.22,,,,
10:22:00,conexión,,,nuevo.example,,10.4.1.22,,,,
R3|el agente lee y sale|avisa
10:20:00,leer,,asistente-catalogo,/socios/0001.txt,éxito,10.4.1.40,P-41,,,
10:22:00,conexión,,,nuevo.example,,10.4.1.40,,,,
R3|destino habitual|no
10:20:00,exportar,,rvera,socios,éxito,10.4.1.22,,,,
10:22:00,conexión,,,habitual.example,,10.4.1.22,,,,
R3|sale otra dirección|no
10:20:00,exportar,,rvera,socios,éxito,10.4.1.22,,,,
10:22:00,conexión,,,nuevo.example,,10.4.1.23,,,,
R3|exporta libros|no
10:20:00,exportar,,rvera,libros,éxito,10.4.1.22,,,,
10:22:00,conexión,,,nuevo.example,,10.4.1.22,,,,
R3|la exportación falló|no
10:20:00,exportar,,rvera,socios,fallo,10.4.1.22,,,,
10:22:00,conexión,,,nuevo.example,,10.4.1.22,,,,
R3|sale antes de exportar|no
10:20:00,conexión,,,nuevo.example,,10.4.1.22,,,,
10:22:00,exportar,,rvera,socios,éxito,10.4.1.22,,,,
R3|la exportación no dice la dirección|no
10:20:00,exportar,,rvera,socios,éxito,,,,,
10:22:00,conexión,,,nuevo.example,,10.4.1.22,,,,
R3|destino dado de baja|avisa
10:20:00,exportar,,rvera,socios,éxito,10.4.1.22,,,,
10:22:00,conexión,,,vencido.example,,10.4.1.22,,,,
R3|a una hora justa|avisa
10:20:00,exportar,,rvera,socios,éxito,10.4.1.22,,,,
11:20:00,conexión,,,nuevo.example,,10.4.1.22,,,,
R3|a cuarenta minutos|avisa
10:10:00,exportar,,rvera,socios,éxito,10.4.1.22,,,,
10:50:00,conexión,,,nuevo.example,,10.4.1.22,,,,
R3|cruza el cambio de hora|avisa
10:58:00,exportar,,rvera,socios,éxito,10.4.1.22,,,,
11:01:00,conexión,,,nuevo.example,,10.4.1.22,,,,
R3|a 3601 segundos|no
10:20:00,exportar,,rvera,socios,éxito,10.4.1.22,,,,
11:20:01,conexión,,,nuevo.example,,10.4.1.22,,,,
"""


def pruebas():
    """Todas las pruebas, como renglones de pruebas.csv."""
    renglones, cabeza = [], None
    for linea in _CASOS.strip().splitlines():
        if "|" in linea:
            cabeza = linea.split("|")
        else:
            renglones.append(dict(zip(COLUMNAS, cabeza + linea.split(","))))
    return renglones
