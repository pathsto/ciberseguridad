-- Avisa cuando alguien exporta la lista de socios poco después de usar sudo en el mismo equipo.
-- Completá los cuatro huecos y agregá la excepción donde dice.
SELECT e.id, e.hora, e.equipo, e.actor
FROM eventos AS e
WHERE e.fuente = 'base'
  AND e.accion = 'exportar'
  AND e.objeto = ____
  AND e.resultado = 'éxito'
  AND e.repite IS NULL
  -- acá va la excepción del servicio de copias
  AND EXISTS (
      SELECT 1
      FROM eventos AS s
      WHERE s.fuente = 'ingresos'
        AND s.accion = 'sudo'
        AND s.resultado = 'éxito'
        AND s.equipo = ____
        AND strftime('%s', e.hora) - strftime('%s', s.hora) BETWEEN ____ AND ____
  )
ORDER BY e.hora;
