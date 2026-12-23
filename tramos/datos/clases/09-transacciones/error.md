# La guía para los programas del taller

Caso ficticio. Delfina va a dejar los programas del taller en manos de otra persona y le escribió esta guía. La base es SQLite, con las opciones que trae por defecto, y los programas de Python se conectan con `isolation_level=None`. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías en el laboratorio y qué esperás que dé. Para las correctas, escribí qué la sostiene.

> **Guía para los programas que cambian la base**
>
> 1. Sin `BEGIN`, cada `UPDATE` queda guardado apenas termina. Si el programa se corta después del primero, ese cambio ya no se deshace solo.
> 2. Con `BEGIN`, si el programa se cierra de golpe antes del `COMMIT`, la base vuelve a lo de antes, aunque ya hubieran corrido los dos `UPDATE`.
> 3. Si una restricción rechaza el segundo `UPDATE` de una transacción, SQLite deshace también el primero, y el programa puede seguir con otra cosa.
> 4. Si una restricción rechaza un `UPDATE` que cambia muchas filas, no queda cambiada ninguna de ellas, ni siquiera las que cumplían la regla.
> 5. Un `UPDATE` que no encuentra ninguna fila da un error, así que alcanza con atender los errores para saber si hay que deshacer.
> 6. Si al escribir `BEGIN` la consola contesta que no puede abrir una transacción dentro de otra, hay una abierta que nadie cerró.
> 7. Un `SELECT` puede mostrar un cambio que todavía no está guardado, si lo hace la misma conexión que lo cambió.
> 8. Si la suma de las sedes da lo mismo antes y después de correr el programa, el traslado se hizo entero.
> 9. Si un programa trabaja con PostgreSQL y una instrucción falla dentro de la transacción, no puede seguir como si nada: tiene que volver atrás.

Quien reciba los programas va a seguir esta guía al pie de la letra: lo que no corrijas, lo va a programar.
