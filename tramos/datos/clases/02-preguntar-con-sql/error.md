# Las notas de Bruno

Caso ficticio. Bruno dejó estas notas para quien consulte la base del funicular cuando él no esté. Hablan de la tabla `equipos` de la práctica. Están ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una fila evaluada a mano o una consulta, con lo que esperás que dé. Si hace falta una fila que no está en la tabla, describila; no la cargues. Para las correctas, escribí qué la sostiene.

> **Notas para consultar los equipos**
>
> 1. `actualizado < '2026-01-01'` compara textos, y sirve igual para fechas porque todas están escritas año, mes y día, con dos cifras en el mes y en el día.
> 2. `NOT (lugar = 'taller' OR criticidad = 3)` pide lo mismo que `NOT lugar = 'taller' OR NOT criticidad = 3`.
> 3. `criticidad = 3 AND (lugar = 'base' OR lugar = 'media')` pide lo mismo que `criticidad = 3 AND lugar = 'base' OR criticidad = 3 AND lugar = 'media'`.
> 4. En esta tabla, `NOT expuesto = 'si'` trae las mismas filas que `expuesto = 'no'`, porque en esa columna no hay otros valores.
> 5. Si una condición trae justo las filas esperadas entre los doce equipos, es la condición que se pidió y se puede guardar para usarla de nuevo.
> 6. `NOT criticidad < 2` trae las mismas filas que `criticidad >= 2`.
> 7. `ORDER BY criticidad DESC LIMIT 4` trae hoy a los cuatro equipos de criticidad 3, aunque no promete en qué orden salen entre ellos.
> 8. Con `LIMIT 3` en lugar de 4, esa misma consulta sigue diciendo cuáles salen, porque la criticidad ya las puso en orden antes de cortar.
> 9. Que `lugar = 'cima' AND criticidad = 3` no traiga filas no es señal de un error.

Quien reciba estas notas va a copiar las consultas tal como están.
