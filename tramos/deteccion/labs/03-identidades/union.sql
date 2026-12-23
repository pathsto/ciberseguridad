-- Una fila por evento: quién actuó, a pedido de quién y en qué grupo queda.
-- «a» es la identidad de quien actuó; «p», la de quien lo pidió.
SELECT
    e.id,
    a.identidad AS quien,
    p.identidad AS a_pedido_de,
    CASE
        WHEN a.identidad IS NULL THEN 'sin identidad'
        WHEN a.identidad LIKE '%(compartida)' THEN 'dudoso'
        ELSE 'una identidad'
    END AS grupo
FROM eventos AS e
LEFT JOIN identidades AS a
    ON a.fuente = e.fuente
    -- Acá faltan el nombre (actor o, si está vacío, origen), «desde» y «hasta».
LEFT JOIN identidades AS p
    ON 1 = 0
    -- Reemplazá 1 = 0 por las condiciones de quien lo pidió.
WHERE e.accion <> 'señal'
ORDER BY e.hora, e.id;
