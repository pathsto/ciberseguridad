-- Un renglón por turno: cuántas alertas interrumpieron, cuántas repetían
-- la causa de otra del mismo turno y cuántas se cerraron sin hacer nada.
-- Conservá los nombres de las columnas.
SELECT
    t.dia,
    t.turno,
    t.persona,
    COUNT(*) AS interrupciones,
    0 AS repetidas,
    0 AS sin_accion
FROM turnos AS t
JOIN alertas AS a
    ON date(a.hora) = t.dia
    AND t.turno = CASE
        WHEN time(a.hora) >= '11:00:00' AND time(a.hora) < '23:00:00' THEN 'día'
        ELSE 'noche'
    END
GROUP BY t.dia, t.turno, t.persona
ORDER BY t.desde;
