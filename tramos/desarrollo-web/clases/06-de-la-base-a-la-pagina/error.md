# La guía de la base

Caso ficticio. Iara pasó la aplicación de los arreglos a una base, como en la práctica, con `IF NOT EXISTS` en las tres tablas. Deja esta guía para quien siga. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Guía de la base de los arreglos**
>
> 1. Si las tablas están creadas y no tienen filas, `/arreglos` contesta 200 y muestra el aviso.
> 2. Las claves foráneas se activan en `conexion()`, porque el `PRAGMA` vale solo para la conexión que lo pide.
> 3. Si el nombre del archivo está mal escrito en `DATABASE`, `sqlite3.connect` avisa que no existe.
> 4. Después de reiniciar el servidor, la página muestra lo mismo porque los datos están en `arreglos.db`.
> 5. Si otro programa cambia un arreglo y todavía no confirmó, nuestra página sigue mostrando lo anterior.
> 6. Correr `crear-base` dos veces no borra ningún arreglo.
> 7. Una columna nueva en `esquema.sql` llega a la tabla que ya existe al correr `crear-base`.
> 8. Se puede sacar el `ORDER BY`: SQLite devuelve siempre primero la fila más nueva.
> 9. En el detalle, `fetchone()` no falla si el arreglo no está: el 404 lo tiene que decidir nuestra función.

Quien reciba la aplicación va a seguir esta guía al pie de la letra: lo que no corrijas, lo va a hacer.
