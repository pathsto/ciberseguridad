# Solución: el estado de los registros

Las equivocadas son la **2**, la **6** y la **8**.

## Las tres equivocadas

**2. Cero eventos sin señal no es «no entró nadie».** **Evidencia:** en esas cinco horas `archivos` tiene 0 eventos y también 0 señales. **Prueba mínima:** contar las señales de `ingresos` en `archivos`, del jueves de 02:00 a 07:00. Si hubiera 5, la frase se podría corregir a «no hubo ingresos registrados». Da 0, así que no hay datos. **Qué hacía falta:** no mirar solo la columna de eventos. La 1 y la 2 tienen el mismo cero y distinta señal.

**6. Una llegada tardía no prueba que el reloj ande mal.** **Evidencia:** todas esas líneas llegaron juntas, el sábado a las 09:30, y la demora no es siempre la misma: 19 horas y media para las de las 14:00 y 16 y media para las de las 17:00. Un reloj atrasado correría todas las horas en una cantidad parecida. Eso es lo que deja un lote que esperó y se mandó junto. **Prueba mínima:** mirar la demora de `puesto-2` justo antes y justo después. A las 13:00 y a las 18:00 del viernes es de segundos: el reloj no tenía un corrimiento de horas. **Qué hacía falta:** separar cuándo se anotó una línea de cuándo llegó.

**8. El registro no cubre todo el período de la frase.** **Evidencia:** `base` empieza a mandar el miércoles 11. Del lunes y el martes no hay ni señales ni eventos. Lo que se sostiene es que hubo dos cambios registrados entre el miércoles y el jueves. **Prueba mínima:** buscar la primera `hora` de la fuente `base`. Es del 11 a las 00:00. **Qué hacía falta:** comparar el período de la pregunta con el del registro. La consulta da dos cambios y no avisa que le faltan dos días.

## Las que se sostienen y se les parecen

- **1** usa la palabra «registró», y hay 5 señales que la respaldan.
- **3** es correcta: `GROUP BY` no puede mostrar un equipo que no tiene filas. Se nota al comparar con `esperados`.
- **4** y **5** hablan del mismo lote, y las dos están bien. Hay una señal repetida y 9 líneas con ese destino, 2 de ellas repetidas.
- **7** se parece a la 6: las dos hablan de `puesto-2`. Las líneas del viernes llegaron tarde, pero llegaron. Con las 168 señales no queda ninguna hora sin señal.
- **9** dice qué muestra la fuente y qué no puede mostrar. Es la forma de contestar «en parte».
