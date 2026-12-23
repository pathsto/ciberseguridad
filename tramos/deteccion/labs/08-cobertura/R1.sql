-- R1, versión 2: cinco ingresos fallidos y uno correcto de la misma cuenta en diez minutos.
-- Corre sobre la tabla ensayo, que guarda una prueba por cada forma de H01.
SELECT bien.forma, bien.actor, bien.hora
FROM ensayo AS bien
WHERE bien.accion = 'ingreso' AND bien.resultado = 'éxito'
  AND (SELECT COUNT(*)
       FROM ensayo AS mal
       WHERE mal.forma = bien.forma AND mal.actor = bien.actor
         AND mal.accion = 'ingreso' AND mal.resultado = 'fallo'
         AND mal.repite IS NULL
         AND mal.hora <= bien.hora
         AND strftime('%s', bien.hora) - strftime('%s', mal.hora) <= 600) >= 5;
