# Las notas de la migración

Caso ficticio. Dante hizo la migración de los arreglos como en la práctica: la columna `prioridad` es `NOT NULL`, con `normal` por defecto; la copia lleva la fecha y la hora en el nombre, y la columna y el número van en una transacción. Usa las mismas `app_vieja.py` y `app_nueva.py`. Deja estas notas para quien siga. Están ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas de la migración 1**
>
> 1. Los arreglos que ya estaban quedaron en `normal`, aunque nadie los haya mirado uno por uno para decidirlo.
> 2. No hace falta escribir `PRAGMA user_version = 1`: SQLite sube ese número cuando cambia una tabla.
> 3. La copia se hace antes del `BEGIN`, porque `VACUUM` no corre dentro de una transacción.
> 4. Si el proceso muere antes del `COMMIT`, la columna no queda, y la copia que ya se hizo sí.
> 5. Si una migración termina bien en una base recién creada, sin filas, también termina bien en la nuestra.
> 6. Mientras no esté listo el código nuevo, se puede seguir cargando arreglos con el viejo en la base migrada.
> 7. Si la página nueva muestra mal la prioridad, lo primero es volver a la copia: eso la arregla.
> 8. Que la base y la copia tengan la misma cantidad de arreglos no dice que tengan los mismos datos.
> 9. Correr otra vez la migración, cuando ya terminó bien, no cambia la base ni deja otra copia.

Quien reciba la base va a seguir estas notas al pie de la letra: lo que no corrijas, lo va a hacer.
