-- La demora más larga de cada fuente y equipo, en horas, sin contar las líneas repetidas.
SELECT fuente, equipo,
       ROUND(MAX(julianday(hora_llegada) - julianday(hora)) * 24, 1) AS demora_maxima
FROM eventos
WHERE repite IS NULL
GROUP BY fuente, equipo
ORDER BY demora_maxima DESC, fuente, equipo;
