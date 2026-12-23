-- Cuántas filas de señal llegaron de cada fuente de cada equipo en el período, y de cuántas horas distintas.
SELECT e.fuente, e.equipo, COUNT(*) AS filas, COUNT(DISTINCT substr(e.hora, 1, 13)) AS horas
FROM eventos AS e, periodo AS p
WHERE e.accion = 'señal' AND e.hora >= p.desde AND e.hora < p.hasta
GROUP BY e.fuente, e.equipo
ORDER BY e.fuente, e.equipo;
