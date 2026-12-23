# Las notas de quien partió la planilla

Caso ficticio. Quien partió la planilla del club de observación de aves de la práctica dejó estas notas. Las tablas son `socios(socio, nombre, telefono)`, `sitios(sitio, contacto)`, `recorridas(recorrida, fecha, sitio)`, `tareas(recorrida, socio, tarea)` y `traen(recorrida, socio, trae)`. Los datos y las reglas son los de la parte 2. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una consulta, una fila o una corrida de `check.sh`, qué esperás que dé y, si la corriste, qué dio. Para las correctas, escribí qué la sostiene.

> **Notas para quien siga**
>
> 1. `contacto` no va en `recorridas`, aunque cada recorrida tenga un solo contacto: depende del sitio, y Loma está en dos recorridas.
> 2. Al volver a unir salieron las mismas 12 filas: con eso queda comprobado que cada columna está en la tabla que le toca.
> 3. `tareas` tiene una clave de dos columnas y no hay que partirla más: ninguna de las dos, sola, dice la tarea.
> 4. Para agregar la tarea a cada fila de `traen` alcanza con unir por `socio`, que está en las dos tablas.
> 5. `nombre` no sirve como clave de `socios`, y las filas de la planilla ya lo muestran.
> 6. Si se suspende la R4 y se borran sus filas de `recorridas`, `tareas` y `traen`, se sigue sabiendo quién es el contacto de la Cantera.
> 7. Si las dos consultas con `EXCEPT` no devuelven nada, igual hay que comparar las cuentas: una fila repetida no aparece ahí.
> 8. `traen` tiene a la socia 12 en tres filas: todavía guarda un dato en más de un lugar y hay que partirla otra vez.
> 9. Que hoy cada fecha tenga una sola recorrida no alcanza para usar `fecha` como clave de `recorridas`: la regla 1 permite dos.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
