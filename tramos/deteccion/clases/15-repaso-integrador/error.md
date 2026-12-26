# El informe del jueves

Caso ficticio. Alguien escribió este informe sobre la semana número 15, con los mismos registros que usaste. Está ordenado y suena seguro. **Tres de las nueve afirmaciones no se sostienen:** los datos de la semana las contradicen, o no alcanzan para afirmarlas. No hace falta decir cuál de las dos cosas pasa.

Para cada una que marques, escribí **la evidencia** (un evento, una fila o lo que falta) y **la prueba mínima** que lo muestra: qué consulta correrías y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Semana del 23 al 29 de agosto de 2027**
>
> 1. A los flujos de `puesto-1` les faltan cinco horas del jueves, aunque esa fuente tiene 168 filas de señal, como las demás.
> 2. A los flujos de `agentes` les falta la mañana del jueves: esos registros llegaron después de las 16.
> 3. De los 362 eventos que no son señales, uno queda sin identidad, y tiene que seguir en la tabla.
> 4. `P-48` nombra a Tomás, la lista de socios, `encuestas.example` y el horario del caso, y no cubre la exportación `base.csv:113`.
> 5. La exportación `base.csv:113` la hizo Tomás: la cuenta `tluna` es suya y no la comparte.
> 6. `ingresos.log:627` figura nueve segundos después de `flujos.csv:493`, y no se puede asegurar cuál de los dos pasó primero.
> 7. La conexión `flujos.csv:493` llevó 3.411.750 bytes, y eso no muestra que ahí viajara la lista de socios.
> 8. R3 no avisó por `flujos.csv:493` porque ese día faltaban registros de red de `puesto-1`.
> 9. Con R3 corregida, la semana tiene una sola alerta más que antes.

Con este informe alguien va a decidir con quién se habla primero.
