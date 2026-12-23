-- Cuántas señales y cuántos eventos llegaron, por fuente y equipo.
SELECT fuente, equipo,
       COUNT(CASE WHEN accion = 'señal' THEN 1 END) AS senales,
       COUNT(CASE WHEN accion <> 'señal' THEN 1 END) AS eventos,
       COUNT(repite) AS repetidas
FROM eventos
GROUP BY fuente, equipo
ORDER BY fuente, equipo;
