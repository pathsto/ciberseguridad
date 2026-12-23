SELECT e.id, e.hora, e.equipo, e.actor
FROM eventos AS e
WHERE e.fuente = 'base'
  AND e.accion = 'exportar'
  AND e.objeto = 'socios'
  AND e.resultado = 'éxito'
  AND e.repite IS NULL
  AND e.actor IS NOT 'copias'
  AND EXISTS (
      SELECT 1
      FROM eventos AS s
      WHERE s.fuente = 'ingresos'
        AND s.accion = 'sudo'
        AND s.resultado = 'éxito'
        AND s.equipo = e.equipo
        AND strftime('%s', e.hora) - strftime('%s', s.hora) BETWEEN 0 AND 599
  )
ORDER BY e.hora;
