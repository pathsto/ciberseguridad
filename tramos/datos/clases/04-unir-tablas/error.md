# Las notas de la agrupación

Caso ficticio. Quien armó las consultas de la agrupación de astronomía le dejó estas notas a la próxima persona. Las tablas son las chicas de las lecturas 1 y 2: tres socios (11 Nadia, 12 Bruno y 13 Inés) y cinco préstamos (1 y 3 de Nadia, 2 de Bruno, 4 con el socio en `NULL` y 5 con el socio 19). `numero` es la clave de `socios`. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una consulta, sobre qué base, qué esperás que dé y qué dio. Las tablas de las lecturas están en `trabajo/ejemplo.db` y las de la práctica, en `trabajo/agrupacion.db`. Para las correctas, escribí qué la sostiene.

> **Notas para usar las tablas**
>
> 1. Escribir `JOIN` o `INNER JOIN` da el mismo resultado.
> 2. Empezando por préstamos, el LEFT JOIN por número da cinco filas, y cada préstamo sale una sola vez.
> 3. En ese mismo resultado, las filas con `NULL` son los socios que todavía no pidieron nada.
> 4. El préstamo 4 no encontraría pareja aunque la lista de socios tuviera una fila con el número en `NULL`.
> 5. En el INNER JOIN por número, Nadia sale dos veces: la lista de socios la tiene repetida.
> 6. Sin importar por qué columna se una, si un INNER JOIN da tantas filas como préstamos hay, están todos.
> 7. Si se agregan diez socios nuevos y ningún préstamo, y ninguno de los nuevos lleva el número 19, el INNER JOIN por número sigue dando tres filas.
> 8. Si un LEFT JOIN que empieza por préstamos da más filas que préstamos hay, alguno encontró más de un socio.
> 9. Que la cuenta de control cierre no prueba que cada préstamo haya quedado con la persona correcta.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
