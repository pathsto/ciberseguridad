-- Pares de períodos del mismo nombre que se pisan. Si la tabla está bien, no da ninguna fila.
SELECT x.fuente, x.nombre, x.identidad AS una, y.identidad AS otra
FROM identidades AS x
JOIN identidades AS y
    ON y.fuente = x.fuente
    AND y.nombre = x.nombre
    AND y.rowid > x.rowid
    AND (y.hasta IS NULL OR x.desde < y.hasta)
    AND (x.hasta IS NULL OR y.desde < x.hasta);
