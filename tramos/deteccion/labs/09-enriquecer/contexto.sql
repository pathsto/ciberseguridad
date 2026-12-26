-- Una fila por alerta, con lo que se sabe de su equipo, su cuenta, su hora y su dirección.
-- La escribió alguien con apuro. La unión con cuentas está bien: usala de modelo.
SELECT a.id, a.hora, a.regla, a.equipo,

       COALESCE(i.dueno, 'sin dato') AS dueno,
       COALESCE(i.importancia, 'baja') AS importancia,
       COALESCE(i.id, 'inventario') AS inventario_fuente,
       COALESCE(i.anotado, (SELECT al_dia FROM fuentes WHERE fuente = 'inventario')) AS inventario_fecha,

       CASE WHEN a.actor IS NULL THEN 'no trae cuenta'
            ELSE COALESCE(k.identidad || ': ' || k.rol, 'sin dato') END AS cuenta,
       CASE WHEN a.actor IS NULL THEN 'alerta' ELSE COALESCE(k.id, 'cuentas') END AS cuenta_fuente,
       CASE WHEN a.actor IS NULL THEN substr(a.hora, 1, 10)
            ELSE COALESCE(k.anotado, (SELECT al_dia FROM fuentes WHERE fuente = 'cuentas')) END AS cuenta_fecha,

       COALESCE(c.que || ' (' || c.cuenta || ')', 'ninguno anotado') AS cambio,
       COALESCE(c.id, 'cambios') AS cambio_fuente,
       COALESCE(c.anotado, (SELECT al_dia FROM fuentes WHERE fuente = 'cambios')) AS cambio_fecha,

       CASE WHEN a.direccion IS NULL THEN 'no trae dirección'
            WHEN s.id IS NULL THEN 'nada vigente'
            WHEN s.uso = 'compartida' THEN 'señalada, pero compartida'
            ELSE 'señalada' END AS direccion,
       CASE WHEN a.direccion IS NULL THEN 'alerta' ELSE COALESCE(s.id, 'sospechosas') END AS direccion_fuente,
       CASE WHEN a.direccion IS NULL THEN substr(a.hora, 1, 10)
            ELSE COALESCE(s.anotado, (SELECT al_dia FROM fuentes WHERE fuente = 'sospechosas')) END AS direccion_fecha

FROM alertas AS a
LEFT JOIN cuentas AS k
    ON k.cuenta = a.actor
    AND k.desde <= a.hora
    AND (k.hasta IS NULL OR a.hora < k.hasta)
LEFT JOIN inventario AS i
    ON i.equipo = a.equipo
LEFT JOIN cambios AS c
    ON c.desde <= a.hora
    AND a.hora < c.hasta
LEFT JOIN sospechosas AS s
    ON s.direccion = a.direccion
ORDER BY a.id;
