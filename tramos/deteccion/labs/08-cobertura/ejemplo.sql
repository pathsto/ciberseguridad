-- ¿De qué equipos llegó completa la fuente «flujos» en el período?
WITH horas_de_flujos AS (
    SELECT e.equipo, COUNT(DISTINCT substr(e.hora, 1, 13)) AS horas
    FROM eventos AS e, periodo AS p
    WHERE e.fuente = 'flujos' AND e.accion = 'señal'
      AND e.hora >= p.desde AND e.hora < p.hasta
    GROUP BY e.equipo
)
SELECT q.equipo,
    CASE
        WHEN NOT EXISTS (SELECT 1 FROM horas_de_flujos AS r WHERE r.equipo = q.equipo) THEN 'no llegó'
        WHEN EXISTS (SELECT 1 FROM horas_de_flujos AS r WHERE r.equipo = q.equipo AND r.horas < 24) THEN 'con huecos'
        ELSE 'completa'
    END AS flujos
FROM equipos AS q
ORDER BY q.rowid;
