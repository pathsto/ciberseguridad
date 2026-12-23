-- Regla: alguien cambió la base con la biblioteca cerrada.
-- Abre de 8 a 20, hora local: de 11:00 a 23:00 UTC.
-- Corre cada hora: un registro que llega más de una hora tarde queda afuera.
SELECT id, hora, actor, equipo, objeto
FROM eventos
WHERE fuente = 'base'
  AND accion = 'cambiar'
  AND repite IS NULL
  AND (substr(hora, 12, 2) < '11' OR substr(hora, 12, 2) >= '23')
  AND strftime('%s', hora_llegada) - strftime('%s', hora) <= 3600
ORDER BY hora, id;
