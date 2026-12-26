-- Alerta AL-31. Cada consulta empieza con un renglón «-- C1», «-- C2»...
-- Antes de correrla se completa «espero». Los cinco renglones de abajo van solo si da cero filas
-- y la vas a usar para descartar una explicación.

-- C1
-- pregunta: ¿Qué hizo el programa del agente en la hora de la alerta?
-- espero:
SELECT id, hora, en_nombre_de, accion, objeto, original
FROM eventos
WHERE fuente = 'agente' AND accion <> 'señal'
  AND hora >= '2027-01-19T13:30:00Z' AND hora < '2027-01-19T14:30:00Z'
ORDER BY hora;

-- C2
-- pregunta: ¿Alguien concedió un permiso para /socios/ en las 24 horas anteriores?
-- espero:
-- fuente: permisos
-- equipos: agentes
-- desde:
-- hasta:
-- senales:
SELECT id, hora, actor, en_nombre_de, objeto
FROM eventos
WHERE fuente = 'permisos' AND accion = 'conceder'
  AND objeto = ____
  AND hora >= ____ AND hora < ____
ORDER BY hora;

-- C3
-- pregunta:
-- espero:
-- fuente:
-- equipos:
-- desde:
-- hasta:
-- senales:

