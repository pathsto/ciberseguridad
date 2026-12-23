-- Una fila por cada fuente, equipo y hora que tendría que estar, aunque no haya llegado nada.
-- Completá los tres ____
SELECT e.fuente, e.equipo, h.hora,
       COUNT(CASE WHEN v.accion = 'señal' THEN 1 END) AS senales,
       COUNT(CASE WHEN v.accion <> 'señal' THEN 1 END) AS eventos
FROM esperados AS e
JOIN horas AS h ON h.hora >= ____
LEFT JOIN eventos AS v ON v.fuente = e.fuente AND v.equipo = e.equipo
                      AND substr(v.hora, 1, 13) = ____
                      AND v.repite IS NULL
GROUP BY e.fuente, e.equipo, h.hora
HAVING ____
ORDER BY e.fuente, e.equipo, h.hora;
